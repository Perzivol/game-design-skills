#!/usr/bin/env python3
"""layout_tool.py - lint, draw and export a level layout spec.

A layout spec is a small JSON file describing a level as rooms (axis-aligned
boxes on a grid) joined by links. This tool answers the questions a paper
layout can answer before anyone builds geometry:

  lint    structural checks: dead ends, loops, route diversity, chokepoints,
          travel times, zone balance, access ladder, randomization count
  svg     top-down drawing, one panel per floor, coloured by zone
  unreal  a Python script for the Unreal editor that builds a greybox
          (floor slabs + walls with door gaps) from the same spec

Usage:
  python layout_tool.py lint   layout.json [--profile generic|sandbox|heist]
  python layout_tool.py svg    layout.json out.svg
  python layout_tool.py unreal layout.json out_blockout.py

The schema is documented in references/layout-tool.md. Only the standard
library is used. A paper layout cannot tell you whether a level is fun; this
only catches structural mistakes that are cheap to fix on paper.
"""
import argparse
import heapq
import json
import math
import sys
from collections import defaultdict, deque

EPS = 1e-6
DOOR_TYPES = {"door", "opening"}
# hostility: 0 = the player may simply be there, higher = more trouble if seen
ZONES = {
    "safe":           (0, "#dfe7f2"),
    "public":         (0, "#cfe8cf"),
    "public_purpose": (0, "#b9dfc9"),
    "public_rule":    (0, "#e3e7b4"),
    "private":        (1, "#f6d9a8"),
    "professional":   (2, "#f1b98a"),
    "secure":         (3, "#e79a8f"),
    "personal":       (3, "#d98aa6"),
    "unzoned":        (0, "#dddddd"),
}


class Spec:
    def __init__(self, raw):
        self.raw = raw
        self.name = raw.get("name", "untitled")
        self.speed = float(raw.get("player_speed", 4.5))          # m/s
        self.carry = float(raw.get("carry_speed_factor", 0.6))    # heist loot carry
        self.floor_height = float(raw.get("floor_height", 4.0))   # m
        self.errors = []
        self.rooms = {}
        for r in raw.get("rooms", []):
            missing = [k for k in ("id", "x", "y", "w", "h") if k not in r]
            if missing:
                self.errors.append(f"room {r.get('id', '?')} is missing {missing}")
                continue
            if r["id"] in self.rooms:
                self.errors.append(f"duplicate room id '{r['id']}'")
            r.setdefault("floor", 0)
            r.setdefault("zone", "unzoned")
            r.setdefault("tier", 0)
            r.setdefault("tags", [])
            if r["zone"] not in ZONES:
                self.errors.append(f"room '{r['id']}' has unknown zone '{r['zone']}'")
                r["zone"] = "unzoned"
            if r["w"] <= 0 or r["h"] <= 0:
                self.errors.append(f"room '{r['id']}' has non-positive size")
            self.rooms[r["id"]] = r
        self.links = []
        for l in raw.get("links", []):
            if l.get("a") not in self.rooms or l.get("b") not in self.rooms:
                self.errors.append(f"link {l.get('a')} - {l.get('b')} names an unknown room")
                continue
            l.setdefault("type", "door")
            l.setdefault("hidden", False)
            l.setdefault("tier", 0)
            self.links.append(l)

        def tagged(tag, key):
            ids = list(raw.get(key, []))
            ids += [i for i, r in self.rooms.items() if tag in r["tags"] and i not in ids]
            for i in ids:
                if i not in self.rooms:
                    self.errors.append(f"{key} names unknown room '{i}'")
            return [i for i in ids if i in self.rooms]

        self.spawns = tagged("spawn", "spawns")
        self.objectives = tagged("objective", "objectives")
        self.exits = tagged("exit", "exits")
        self.random = raw.get("random", [])

    # ---- geometry -------------------------------------------------------
    def center(self, rid):
        r = self.rooms[rid]
        return (r["x"] + r["w"] / 2.0, r["y"] + r["h"] / 2.0, r["floor"])

    def dist(self, a, b):
        ax, ay, af = self.center(a)
        bx, by, bf = self.center(b)
        return math.hypot(ax - bx, ay - by) + 2.0 * self.floor_height * abs(af - bf)

    def area(self, rid):
        r = self.rooms[rid]
        return r["w"] * r["h"]

    def shared_edge(self, a, b):
        """Return (orientation, coord, lo, hi) of the wall two rooms share, or None."""
        ra, rb = self.rooms[a], self.rooms[b]
        if ra["floor"] != rb["floor"]:
            return None
        for p, q in ((ra, rb), (rb, ra)):
            if abs(p["x"] + p["w"] - q["x"]) < EPS:
                lo, hi = max(p["y"], q["y"]), min(p["y"] + p["h"], q["y"] + q["h"])
                if hi - lo > EPS:
                    return ("v", q["x"], lo, hi)
            if abs(p["y"] + p["h"] - q["y"]) < EPS:
                lo, hi = max(p["x"], q["x"]), min(p["x"] + p["w"], q["x"] + q["w"])
                if hi - lo > EPS:
                    return ("h", q["y"], lo, hi)
        return None

    def overlaps(self, a, b):
        ra, rb = self.rooms[a], self.rooms[b]
        if ra["floor"] != rb["floor"]:
            return False
        return (ra["x"] < rb["x"] + rb["w"] - EPS and rb["x"] < ra["x"] + ra["w"] - EPS and
                ra["y"] < rb["y"] + rb["h"] - EPS and rb["y"] < ra["y"] + ra["h"] - EPS)

    # ---- graph ----------------------------------------------------------
    def adjacency(self, hidden=True, skip=None):
        adj = defaultdict(list)
        for l in self.links:
            if l["hidden"] and not hidden:
                continue
            a, b = l["a"], l["b"]
            if skip and (a in skip or b in skip):
                continue
            w = self.dist(a, b)
            adj[a].append((b, w, l))
            if not l.get("oneway"):
                adj[b].append((a, w, l))
        return adj

    def shortest(self, src, dst, hidden=True, skip=None):
        adj = self.adjacency(hidden, skip)
        best = {src: 0.0}
        prev = {}
        heap = [(0.0, src)]
        while heap:
            d, u = heapq.heappop(heap)
            if u == dst:
                path = [u]
                while path[-1] in prev:
                    path.append(prev[path[-1]])
                return d, path[::-1]
            if d > best.get(u, math.inf):
                continue
            for v, w, _ in adj[u]:
                nd = d + w
                if nd < best.get(v, math.inf):
                    best[v], prev[v] = nd, u
                    heapq.heappush(heap, (nd, v))
        return None, []

    def reachable(self, src, hidden=True, skip=None):
        adj = self.adjacency(hidden, skip)
        seen, todo = {src}, deque([src])
        while todo:
            u = todo.popleft()
            for v, _, _ in adj[u]:
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
        return seen

    def disjoint_routes(self, src, dst, hidden=True):
        """Number of routes from src to dst that share no link (unit max-flow)."""
        if src == dst:
            return 0
        cap = defaultdict(int)
        nbrs = defaultdict(set)
        for l in self.links:
            if l["hidden"] and not hidden:
                continue
            a, b = l["a"], l["b"]
            cap[(a, b)] += 1
            if not l.get("oneway"):
                cap[(b, a)] += 1
            nbrs[a].add(b)
            nbrs[b].add(a)
        flow = 0
        while True:
            prev, todo = {src: None}, deque([src])
            while todo and dst not in prev:
                u = todo.popleft()
                for v in nbrs[u]:
                    if v not in prev and cap[(u, v)] > 0:
                        prev[v] = u
                        todo.append(v)
            if dst not in prev:
                return flow
            v = dst
            while prev[v] is not None:
                u = prev[v]
                cap[(u, v)] -= 1
                cap[(v, u)] += 1
                v = u
            flow += 1

    def trespass_cost(self, src, dst, access):
        """Fewest rooms above `access` clearance that a path src->dst must pass through."""
        adj = self.adjacency()
        over = lambda rid: 1 if self.rooms[rid]["tier"] > access else 0
        best = {src: over(src)}
        todo = deque([src])
        while todo:
            u = todo.popleft()
            for v, _, _ in adj[u]:
                c = best[u] + over(v)
                if c < best.get(v, math.inf):
                    best[v] = c
                    (todo.appendleft if over(v) == 0 else todo.append)(v)
        return best.get(dst)


# ---- lint -----------------------------------------------------------------
def lint(spec, profile):
    out = []
    add = lambda level, msg: out.append((level, msg))
    for e in spec.errors:
        add("ERROR", e)
    if not spec.rooms:
        add("ERROR", "no rooms")
        return out
    ids = list(spec.rooms)
    secs = lambda d: f"{d:.0f} m / {d / spec.speed:.0f} s"

    # geometry sanity
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            if spec.overlaps(a, b):
                add("WARN", f"rooms '{a}' and '{b}' overlap on floor {spec.rooms[a]['floor']}")
    for l in spec.links:
        same_floor = spec.rooms[l["a"]]["floor"] == spec.rooms[l["b"]]["floor"]
        if l["type"] in DOOR_TYPES and not spec.shared_edge(l["a"], l["b"]):
            add("WARN", f"link {l['a']} - {l['b']} is a {l['type']} but the rooms do not share a wall; "
                        f"add a corridor room or use type stairs / vent / ladder / path")
        if l["type"] in DOOR_TYPES and not same_floor:
            add("WARN", f"link {l['a']} - {l['b']} is a {l['type']} between different floors")

    # connectivity
    if not spec.spawns:
        add("WARN", "no spawn room (tag a room 'spawn' or list it under spawns)")
    if not spec.objectives:
        add("WARN", "no objective room (tag a room 'objective' or list it under objectives)")
    start = spec.spawns[0] if spec.spawns else ids[0]
    seen = spec.reachable(start)
    for rid in ids:
        if rid not in seen:
            add("ERROR", f"room '{rid}' cannot be reached from '{start}'")

    # dead ends and loops
    degree = defaultdict(int)
    for l in spec.links:
        degree[l["a"]] += 1
        degree[l["b"]] += 1
    dead = [r for r in ids if degree[r] <= 1 and "dead_end_ok" not in spec.rooms[r]["tags"]
            and r not in spec.spawns and r not in spec.exits]
    for r in dead:
        add("WARN", f"'{r}' is a dead end (one way in and out); add a second exit or tag it dead_end_ok")
    components = 0
    left = set(ids)
    while left:
        left -= spec.reachable(next(iter(left)))
        components += 1
    loops = len(spec.links) - len(ids) + components
    add("WARN" if loops == 0 else "INFO",
        f"{loops} independent loop(s) in the layout" + (" - the level is a tree, every route is a backtrack" if loops == 0 else ""))

    # routes spawn -> objective
    for s in spec.spawns:
        for o in spec.objectives:
            d_all, p_all = spec.shortest(s, o, hidden=True)
            d_main, _ = spec.shortest(s, o, hidden=False)
            if d_all is None:
                add("ERROR", f"no route from spawn '{s}' to objective '{o}'")
                continue
            add("INFO", f"{s} -> {o}: shortest route {secs(d_all)} via {' > '.join(p_all)}")
            if d_main is None:
                add("WARN", f"{s} -> {o}: only reachable through hidden links; first-time players need an obvious route")
            elif d_main - d_all > EPS:
                add("INFO", f"{s} -> {o}: obvious route {secs(d_main)}, shortcuts save {100 * (1 - d_all / d_main):.0f}%")
            elif profile == "sandbox":
                add("WARN", f"{s} -> {o}: no hidden link shortens the obvious route - nothing for a returning player to master")
            n = spec.disjoint_routes(s, o)
            level = "WARN" if n < 2 and profile in ("sandbox", "heist") else "INFO"
            add(level, f"{s} -> {o}: {n} route(s) that share no link" + (" - one blocked door stalls the level" if n < 2 else ""))
            chokes = [r for r in ids if r not in (s, o) and o not in spec.reachable(s, skip={r})]
            if chokes:
                add("WARN" if profile in ("sandbox", "heist") else "INFO",
                    f"{s} -> {o}: every route passes through {', '.join(chokes)}")

    # zones
    total = sum(spec.area(r) for r in ids)
    by_zone = defaultdict(float)
    for r in ids:
        by_zone[spec.rooms[r]["zone"]] += spec.area(r)
    share = ", ".join(f"{z} {100 * a / total:.0f}%" for z, a in sorted(by_zone.items(), key=lambda kv: -kv[1]))
    add("INFO", f"floor area by zone: {share}")
    open_share = sum(a for z, a in by_zone.items() if ZONES[z][0] == 0 and z != "unzoned") / total
    if by_zone.get("unzoned", 0) == total:
        if profile != "generic":
            add("WARN", "no room has a zone; zone the level before judging stealth balance")
    elif profile == "sandbox" and open_share < 0.3:
        add("WARN", f"only {100 * open_share:.0f}% of the floor is free to walk - the player has nowhere to observe and plan from")
    hot = [f"{l['a']} - {l['b']}" for l in spec.links
           if min(ZONES[spec.rooms[l["a"]]["zone"]][0], ZONES[spec.rooms[l["b"]]["zone"]][0]) >= 2]
    if hot and profile != "generic":
        add("INFO", f"{len(hot)} link(s) join two high-security rooms directly; check each has a hiding place or a calmer "
                    f"room nearby to recover in: {', '.join(hot)}")

    # access ladder (disguises, keycards, clearances)
    tiers = sorted({spec.rooms[r]["tier"] for r in ids} | {l["tier"] for l in spec.links})
    grants = defaultdict(list)
    for r in ids:
        g = spec.rooms[r].get("grants")
        for t in (g if isinstance(g, list) else [g] if g is not None else []):
            grants[t].append(r)
    if len(tiers) > 1 and spec.spawns:
        for t in tiers:
            if t == 0:
                continue
            if not grants[t]:
                add("WARN", f"tier {t} rooms exist but no room grants tier {t} access (set \"grants\": {t} where the disguise or key is found)")
                continue
            for g in grants[t]:
                costs = [c for c in (spec.trespass_cost(s, g, t - 1) for s in spec.spawns) if c is not None]
                if costs:
                    add("INFO", f"tier {t} access is found in '{g}': {min(costs)} room(s) of trespassing beyond tier {t - 1}")
        top = tiers[-1]
        for g in grants[top]:
            for s in spec.spawns:
                _, p = spec.shortest(s, g)
                if p and len(p) <= 3 and spec.trespass_cost(s, g, 0) == 0 and len(tiers) > 2:
                    add("WARN", f"top tier {top} access sits in '{g}', {len(p) - 1} room(s) from spawn with no trespassing - the lower tiers will go unused")

    # exits and loot routes
    if profile == "heist":
        if len(spec.exits) < 2:
            add("WARN", f"{len(spec.exits)} exit(s); a second escape (one picked per run) changes how the whole level is routed")
        for o in spec.objectives:
            for e in spec.exits:
                d, p = spec.shortest(o, e)
                if d is None:
                    add("ERROR", f"no route from objective '{o}' to exit '{e}'")
                else:
                    add("INFO", f"loot run {o} -> {e}: {d:.0f} m, {d / (spec.speed * spec.carry):.0f} s per bag at carry speed")

    # randomization
    combos = 1
    for g in spec.random:
        name = g.get("name", "?")
        if "variants" in g:
            n = int(g["variants"])
        else:
            slots, pick = g.get("slots", []), int(g.get("pick", 1))
            for sl in slots:
                if sl not in spec.rooms:
                    add("ERROR", f"random group '{name}' names unknown room '{sl}'")
            if pick > len(slots):
                add("ERROR", f"random group '{name}' picks {pick} of {len(slots)} slots")
                continue
            n = math.comb(len(slots), pick)
            if len(set(slots)) < 2:
                add("WARN", f"random group '{name}' has one location - it is not random")
            elif len(set(slots)) == 2:
                add("INFO", f"random group '{name}' has only two locations; fine for an escape, thin for a search objective")
            known = [sl for sl in slots if sl in spec.rooms]
            if len(known) > 1:
                spread = max(spec.dist(a, b) for a in known for b in known)
                add("INFO", f"random group '{name}': {n} outcome(s), slots up to {spread:.0f} m apart")
        combos *= max(n, 1)
    if spec.random:
        add("INFO", f"{combos:,} distinct configurations from {len(spec.random)} random group(s)")
    elif profile == "heist":
        add("WARN", "no random groups; a heist that plays the same every time is solved after one run")
    return out


# ---- svg ------------------------------------------------------------------
def render_svg(spec, scale=14.0):
    floors = sorted({r["floor"] for r in spec.rooms.values()})
    pad, gap, top = 30, 50, 60
    panels, x_off = {}, pad
    height = 0
    for f in floors:
        rs = [r for r in spec.rooms.values() if r["floor"] == f]
        minx, miny = min(r["x"] for r in rs), min(r["y"] for r in rs)
        maxx, maxy = max(r["x"] + r["w"] for r in rs), max(r["y"] + r["h"] for r in rs)
        panels[f] = (x_off - minx * scale, top - miny * scale)
        x_off += (maxx - minx) * scale + gap
        height = max(height, (maxy - miny) * scale)
    zones_used = sorted({r["zone"] for r in spec.rooms.values()})
    width = max(x_off - gap + pad, 520)
    total_h = top + height + 40 + 18 * (1 + len(zones_used) // 4)
    esc = lambda s: str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    px = lambda rid: (panels[spec.rooms[rid]["floor"]][0] + spec.center(rid)[0] * scale,
                      panels[spec.rooms[rid]["floor"]][1] + spec.center(rid)[1] * scale)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.0f}" height="{total_h:.0f}" '
         f'viewBox="0 0 {width:.0f} {total_h:.0f}" font-family="Helvetica, Arial, sans-serif">',
         f'<rect width="100%" height="100%" fill="#ffffff"/>',
         f'<text x="{pad}" y="24" font-size="16" font-weight="bold" fill="#222">{esc(spec.name)}</text>']
    for f in floors:
        ox, oy = panels[f]
        rs = [r for r in spec.rooms.values() if r["floor"] == f]
        o.append(f'<text x="{ox + min(r["x"] for r in rs) * scale:.0f}" y="{top - 10}" font-size="12" fill="#555">floor {f}</text>')
        for r in rs:
            x, y, w, h = ox + r["x"] * scale, oy + r["y"] * scale, r["w"] * scale, r["h"] * scale
            o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
                     f'fill="{ZONES[r["zone"]][1]}" stroke="#333" stroke-width="1.5"/>')
    stubs = defaultdict(int)
    for l in spec.links:
        (x1, y1), (x2, y2) = px(l["a"]), px(l["b"])
        colour = {"stairs": "#1f5fbf", "ladder": "#1f5fbf", "vent": "#7a3fb0"}.get(l["type"], "#222")
        dash = ' stroke-dasharray="5 4"' if l["hidden"] else ""
        fa, fb = spec.rooms[l["a"]]["floor"], spec.rooms[l["b"]]["floor"]
        if fa != fb:
            # a line across two floor panels reads as noise: label each end instead
            for here, there, (hx, hy) in ((l["a"], l["b"], (x1, y1)), (l["b"], l["a"], (x2, y2))):
                up = spec.rooms[there]["floor"] > spec.rooms[here]["floor"]
                n = stubs[here]
                stubs[here] += 1
                ty = hy + 26 + 11 * n
                word = ("up" if up else "down") + (" (hidden)" if l["hidden"] else "")
                o.append(f'<text x="{hx:.1f}" y="{ty:.1f}" font-size="8" text-anchor="middle" fill="{colour}">'
                         f'{l["type"]} {word}: {esc(spec.rooms[there].get("label", there))}</text>')
            continue
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{colour}" '
                 f'stroke-width="1.4"{dash} opacity="0.55"/>')
        se = spec.shared_edge(l["a"], l["b"]) if l["type"] in DOOR_TYPES else None
        if se:
            orient, coord, lo, hi = se
            width = min(float(l.get("width", 1.2 if l["type"] == "door" else max(hi - lo - 0.6, 1.2))), hi - lo)
            mid = float(l.get("at", (lo + hi) / 2.0))
            ox, oy = panels[fa]
            if orient == "v":
                gx1 = gx2 = ox + coord * scale
                gy1, gy2 = oy + (mid - width / 2) * scale, oy + (mid + width / 2) * scale
            else:
                gy1 = gy2 = oy + coord * scale
                gx1, gx2 = ox + (mid - width / 2) * scale, ox + (mid + width / 2) * scale
            o.append(f'<line x1="{gx1:.1f}" y1="{gy1:.1f}" x2="{gx2:.1f}" y2="{gy2:.1f}" '
                     f'stroke="{"#c0392b" if l["hidden"] else "#ffffff"}" stroke-width="4"/>')
    for rid, r in spec.rooms.items():
        cx, cy = px(rid)
        marks = ("S " if rid in spec.spawns else "") + ("* " if rid in spec.objectives else "") + ("E " if rid in spec.exits else "")
        label = esc(marks + r.get("label", rid))
        sub = f't{r["tier"]}' + (f' +t{r["grants"]}' if r.get("grants") is not None else "")
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.5" fill="#222"/>')
        o.append(f'<text x="{cx:.1f}" y="{cy - 6:.1f}" font-size="10" text-anchor="middle" fill="#111">{label}</text>')
        o.append(f'<text x="{cx:.1f}" y="{cy + 14:.1f}" font-size="8" text-anchor="middle" fill="#444">{esc(sub)}</text>')
    ly = top + height + 28
    o.append(f'<text x="{pad}" y="{ly}" font-size="10" fill="#333" xml:space="preserve">S spawn  |  * objective  |  E exit  |  '
             f'white gap = door  |  red gap / dashed = hidden shortcut  |  t = access tier  |  +t = access found here</text>')
    for i, z in enumerate(zones_used):
        lx, lyy = pad + (i % 4) * 130, ly + 14 + 18 * (i // 4)
        o.append(f'<rect x="{lx}" y="{lyy}" width="12" height="12" fill="{ZONES[z][1]}" stroke="#333"/>')
        o.append(f'<text x="{lx + 17}" y="{lyy + 10}" font-size="10" fill="#333">{z}</text>')
    o.append("</svg>")
    return "\n".join(o)


# ---- unreal ---------------------------------------------------------------
def _subtract(intervals, holes):
    out = []
    for lo, hi in intervals:
        cuts = sorted((max(lo, a), min(hi, b)) for a, b in holes if b > lo + EPS and a < hi - EPS)
        cur = lo
        for a, b in cuts:
            if a - cur > EPS:
                out.append((cur, a))
            cur = max(cur, b)
        if hi - cur > EPS:
            out.append((cur, hi))
    return out


def _union(intervals):
    out = []
    for lo, hi in sorted(intervals):
        if out and lo <= out[-1][1] + EPS:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out


def wall_segments(spec):
    """Walls as (floor, orientation, coord, lo, hi) with door and opening gaps removed."""
    edges, holes = defaultdict(list), defaultdict(list)
    for r in spec.rooms.values():
        f = r["floor"]
        edges[(f, "v", round(r["x"], 4))].append((r["y"], r["y"] + r["h"]))
        edges[(f, "v", round(r["x"] + r["w"], 4))].append((r["y"], r["y"] + r["h"]))
        edges[(f, "h", round(r["y"], 4))].append((r["x"], r["x"] + r["w"]))
        edges[(f, "h", round(r["y"] + r["h"], 4))].append((r["x"], r["x"] + r["w"]))
    for l in spec.links:
        if l["type"] not in DOOR_TYPES:
            continue
        se = spec.shared_edge(l["a"], l["b"])
        if not se:
            continue
        orient, coord, lo, hi = se
        span = hi - lo
        width = float(l.get("width", 1.2 if l["type"] == "door" else max(span - 0.6, 1.2)))
        width = min(width, span)
        mid = float(l.get("at", (lo + hi) / 2.0))
        holes[(spec.rooms[l["a"]]["floor"], orient, round(coord, 4))].append((mid - width / 2, mid + width / 2))
    segs = []
    for key, ivs in edges.items():
        for lo, hi in _subtract(_union(ivs), holes.get(key, [])):
            segs.append((key[0], key[1], key[2], lo, hi))
    return segs


def render_unreal(spec, wall_height=3.0, wall_thick=0.2, slab=0.2):
    cm = 100.0
    boxes = []   # label, folder, cx, cy, cz, sx, sy, sz  (all cm)
    for rid, r in spec.rooms.items():
        z = r["floor"] * spec.floor_height
        boxes.append((f"Floor_{rid}", f"Blockout/{spec.name}/Floors/{r['zone']}",
                      (r["x"] + r["w"] / 2) * cm, (r["y"] + r["h"] / 2) * cm, (z - slab / 2) * cm,
                      r["w"] * cm, r["h"] * cm, slab * cm))
    for i, (f, orient, coord, lo, hi) in enumerate(wall_segments(spec)):
        z = f * spec.floor_height + wall_height / 2
        length, mid = (hi - lo), (lo + hi) / 2
        if orient == "v":
            boxes.append((f"Wall_{i:03d}", f"Blockout/{spec.name}/Walls", coord * cm, mid * cm, z * cm,
                          wall_thick * cm, length * cm, wall_height * cm))
        else:
            boxes.append((f"Wall_{i:03d}", f"Blockout/{spec.name}/Walls", mid * cm, coord * cm, z * cm,
                          length * cm, wall_thick * cm, wall_height * cm))
    for l in spec.links:
        if l["type"] in DOOR_TYPES:
            continue
        (ax, ay, af), (bx, by, bf) = spec.center(l["a"]), spec.center(l["b"])
        boxes.append((f"Link_{l['type']}_{l['a']}_{l['b']}", f"Blockout/{spec.name}/Links",
                      (ax + bx) / 2 * cm, (ay + by) / 2 * cm, ((af + bf) / 2 * spec.floor_height + 0.5) * cm,
                      50, 50, 100))
    lines = [
        '"""Greybox blockout generated by layout_tool.py. Run in the Unreal editor:',
        '   Tools > Execute Python Script, or paste into the Python console.',
        'Builds floor slabs, walls with door gaps and a marker for each stairs/vent/ladder link.',
        'Everything is placed in the Blockout outliner folder inside one undo transaction."""',
        "import unreal",
        "",
        "_actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)",
        "_cube = unreal.load_asset('/Engine/BasicShapes/Cube')  # 100 cm cube, pivot at centre",
        "",
        "def _box(label, folder, cx, cy, cz, sx, sy, sz):",
        "    actor = _actors.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(cx, cy, cz), unreal.Rotator(0, 0, 0))",
        "    actor.static_mesh_component.set_static_mesh(_cube)",
        "    actor.set_actor_scale3d(unreal.Vector(sx / 100.0, sy / 100.0, sz / 100.0))",
        "    actor.set_actor_label(label)",
        "    actor.set_folder_path(folder)",
        "    return actor",
        "",
        "BOXES = [",
    ]
    for b in boxes:
        lines.append(f"    ({b[0]!r}, {b[1]!r}, {b[2]:.1f}, {b[3]:.1f}, {b[4]:.1f}, {b[5]:.1f}, {b[6]:.1f}, {b[7]:.1f}),")
    lines += [
        "]",
        "",
        f"with unreal.ScopedEditorTransaction('Blockout: {spec.name}'):",
        "    for _b in BOXES:",
        "        _box(*_b)",
        f"unreal.log('Blockout {spec.name}: placed %d boxes' % len(BOXES))",
        "",
    ]
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("lint")
    p.add_argument("spec")
    p.add_argument("--profile", choices=("generic", "sandbox", "heist"), default="generic")
    p = sub.add_parser("svg")
    p.add_argument("spec")
    p.add_argument("out")
    p = sub.add_parser("unreal")
    p.add_argument("spec")
    p.add_argument("out")
    args = ap.parse_args(argv)
    with open(args.spec, encoding="utf-8") as fh:
        spec = Spec(json.load(fh))
    if args.cmd == "lint":
        results = lint(spec, args.profile)
        order = {"ERROR": 0, "WARN": 1, "INFO": 2}
        for level, msg in sorted(results, key=lambda r: order[r[0]]):
            print(f"{level:5} {msg}")
        counts = {k: sum(1 for l, _ in results if l == k) for k in order}
        print(f"\n{spec.name}: {len(spec.rooms)} rooms, {len(spec.links)} links - "
              f"{counts['ERROR']} error(s), {counts['WARN']} warning(s)")
        print("Distances are room-centre to room-centre at full run speed: treat them as lower bounds.")
        return 1 if counts["ERROR"] else 0
    if spec.errors:
        for e in spec.errors:
            print("ERROR", e, file=sys.stderr)
        return 1
    text = render_svg(spec) if args.cmd == "svg" else render_unreal(spec)
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
