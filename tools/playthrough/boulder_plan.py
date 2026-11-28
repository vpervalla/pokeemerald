#!/usr/bin/env python3
"""boulder_plan.py MAP PX PY [GX GY] : plan Strength pushes on one map (a small Sokoban search).
With REACH="X,Y" the goal is the player standing on (X,Y) instead (pushing boulders out of the way as needed).
BOULDERS="X,Y ..." gives the boulders' current tiles. GONE="X,Y ..." lists objects that are no longer where the map puts them (a trainer who walked over).
The state is the player's tile and every boulder's tile; a move walks one tile, and walking into a boulder pushes it if the
tile beyond is open (no collision, no object, not a warp). Without a goal, the goal is any boulder resting on one of the
map's floor switches (its trigger coord_events). Prints the moves as walk tokens (U/D/L/R) and the pushes."""
import json, os, re, sys
from collections import deque
import numpy as np
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
name, px, py = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
mj = json.load(open(f"{R}/data/maps/{name}/map.json"))
L = {l["id"]: l for l in json.load(open(R + "/data/layouts/layouts.json"))["layouts"] if l}[mj["layout"]]
w, h = L["width"], L["height"]
b = np.frombuffer(open(R + "/" + L["blockdata_filepath"], "rb").read(), dtype="<u2").reshape(h, w)
wall = ((b >> 10) & 3) != 0
elev = (b >> 12) & 0xF
boulders = tuple(sorted((o["x"], o["y"]) for o in mj["object_events"] if "BOULDER" in o["graphics_id"]
                        and not os.environ.get("SKIP_" + str(o["x"]) + "_" + str(o["y"]))))
if os.environ.get("BOULDERS"):      # where the boulders are now, if they were pushed earlier
    boulders = tuple(sorted(tuple(map(int, s.split(","))) for s in os.environ["BOULDERS"].split()))
others = {(o["x"], o["y"]) for o in mj["object_events"] if "BOULDER" not in o["graphics_id"]}
others -= {tuple(map(int, s.split(","))) for s in os.environ.get("GONE", "").split()}
warps = {(wp["x"], wp["y"]) for wp in mj["warp_events"]}
if len(sys.argv) > 5:
    goals = {(int(sys.argv[4]), int(sys.argv[5]))}
else:
    goals = {(c["x"], c["y"]) for c in mj.get("coord_events", []) if "Switch" in c.get("script", "")}
REACH = tuple(map(int, os.environ["REACH"].split(","))) if os.environ.get("REACH") else None
def free(x, y):
    return 0 <= x < w and 0 <= y < h and not wall[y, x] and (x, y) not in others
def step_ok(x, y, nx, ny):
    """a step between elevations: same level, or either tile at 0 (any) or 15 (bridge), like the game's elevation check"""
    a, c = int(elev[y, x]), int(elev[ny, nx])
    return a == c or a in (0, 15) or c in (0, 15)
D = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}
start = ((px, py), boulders)
prev = {start: None}
q = deque([start])
while q:
    s = q.popleft()
    (x, y), bs = s
    if (REACH and (x, y) == REACH) or (not REACH and any(bb in goals for bb in bs)):
        out = []
        while prev[s]:
            p, m = prev[s]; out.append(m); s = p
        out.reverse()
        # compress into runs, marking pushes
        toks = []
        for m, push in out:
            tag = m + ("*" if push else "")
            if toks and toks[-1][0] == tag: toks[-1][1] += 1
            else: toks.append([tag, 1])
        print(" ".join(f"{t}{n}" for t, n in toks))
        sys.exit()
    for m, (dx, dy) in D.items():
        nx, ny = x + dx, y + dy
        if not free(nx, ny) or not step_ok(x, y, nx, ny):
            continue
        if (nx, ny) in bs:
            bx, by = nx + dx, ny + dy
            if not free(bx, by) or not step_ok(nx, ny, bx, by) or (bx, by) in bs or (bx, by) in warps:
                continue
            n = ((nx, ny), tuple(sorted([bb for bb in bs if bb != (nx, ny)] + [(bx, by)])))
            push = True
        else:
            n = ((nx, ny), bs); push = False
        if n not in prev:
            prev[n] = (s, (m, push)); q.append(n)
print("no plan")
