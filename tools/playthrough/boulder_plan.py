#!/usr/bin/env python3
"""boulder_plan.py MAP PX PY [GX GY] : plan Strength pushes on one map (a small Sokoban search).
With HOLE=1 the goal is a boulder dropped into a hole.
With REACH="X,Y" the goal is the player standing on (X,Y) instead (pushing boulders out of the way as needed).
Rock barriers from the map's SetRockBarrier scripts are walls (OPEN="X,Y ..." for the opened ones).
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
wall = wall.copy()
elev = (b >> 12) & 0xF
# rock barriers the map's on-load script puts up until its switch is pressed (setmetatile X, Y, ..., 1); OPEN="X,Y ..." = gone
_scr = open(f"{R}/data/maps/{name}/scripts.inc").read()
_open = {tuple(map(int, s.split(","))) for s in os.environ.get("OPEN", "").split()}
for blk in re.findall(r"SetRockBarrier\w*::(.*?)return", _scr, re.S):
    for bx_, by_ in re.findall(r"setmetatile (\d+), (\d+), \w+, 1", blk):
        if (int(bx_), int(by_)) not in _open:
            wall[int(by_), int(bx_)] = True
boulders = tuple(sorted((o["x"], o["y"]) for o in mj["object_events"] if "BOULDER" in o["graphics_id"]
                        and not os.environ.get("SKIP_" + str(o["x"]) + "_" + str(o["y"]))))
if os.environ.get("BOULDERS"):      # where the boulders are now, if they were pushed earlier
    boulders = tuple(sorted(tuple(map(int, s.split(","))) for s in os.environ["BOULDERS"].split()))
others = {(o["x"], o["y"]) for o in mj["object_events"] if "BOULDER" not in o["graphics_id"]}
others -= {tuple(map(int, s.split(","))) for s in os.environ.get("GONE", "").split()}
warps = {(wp["x"], wp["y"]) for wp in mj["warp_events"]}
# holes (MB_CRACKED_FLOOR_HOLE): a boulder pushed in falls to the floor below (HandleBoulderFallThroughHole)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import tileset_dir
_BEH = [m.group(1) for m in re.finditer(r"^\s*(MB_\w+)", open(R + "/include/constants/metatile_behaviors.h").read(), re.M)]
_pa, _sa = [np.frombuffer(open(tileset_dir(ts) + "/metatile_attributes.bin", "rb").read(), dtype="<u2")
            for ts in (L["primary_tileset"], L["secondary_tileset"])]
_NM = 640 if "Kanto" in L["primary_tileset"] else 512
def _beh(x, y):
    m = int(b[y, x]) & 0x3FF
    return _BEH[int(_pa[m]) & 0xFF] if m < _NM else _BEH[int(_sa[m - _NM]) & 0xFF]
holes = {wp for wp in warps if _beh(*wp) == "MB_CRACKED_FLOOR_HOLE"}
HOLE = os.environ.get("HOLE")      # goal: a boulder dropped into a hole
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
    if (REACH and (x, y) == REACH) or (HOLE and len(bs) < len(boulders)) or (not REACH and not HOLE and any(bb in goals for bb in bs)):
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
            if (bx, by) in holes:
                n = ((nx, ny), tuple(sorted(bb for bb in bs if bb != (nx, ny))))   # it falls through
                if n not in prev:
                    prev[n] = (s, (m, True)); q.append(n)
                continue
            if not free(bx, by) or not step_ok(nx, ny, bx, by) or (bx, by) in bs or (bx, by) in warps:
                continue
            n = ((nx, ny), tuple(sorted([bb for bb in bs if bb != (nx, ny)] + [(bx, by)])))
            push = True
        else:
            n = ((nx, ny), bs); push = False
        if n not in prev:
            prev[n] = (s, (m, push)); q.append(n)
print("no plan")
