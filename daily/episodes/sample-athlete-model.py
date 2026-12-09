"""SAMPLE (not scheduled): realistic, stylized MPFB athlete body test (v3: muscular build, baggy jersey with shoulder straps, numbers, side panels/stripes, sneakers; separate clothing meshes, cel-shaded + outlines, athlete defender) — owner request Dec 9, 2026.

Same content as the first scenes of 2026-12-09-how-to-build-thompson-twins.py, but every 3D scene uses the new
`chart.model: "athlete"` body (3d/models/athlete.glb, made by 3d/tools/make_body.py from MakeHuman/MPFB, CC0)
in each team's uniform, fitted to the twins' combine height and wingspan. Head = licensed photo badge as always.
"""
import copy
import importlib.util
from pathlib import Path

_p = Path(__file__).with_name("2026-12-09-how-to-build-thompson-twins.py")
_spec = importlib.util.spec_from_file_location("twins", _p)
T = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T)

SKIN = "#4a2c1e"
SRC = T.SRC
FORMAT, PLAYERS, THRU = T.FORMAT, T.PLAYERS, T.THRU
MAX_SECONDS = 60
SCRIPT = copy.deepcopy(T.SCRIPT)
keep = [0, 1, 4, 5]                  # hook dunk, step 1 (wingspan, with the defender), Amen reveal, Ausar reveal
SCRIPT["scenes"] = [SCRIPT["scenes"][i] for i in keep]
NUMBERS = {T.AMEN: 1, T.AUSAR: 9}   # verified Dec 9, 2026: StatMuse + ESPN (Amen #1 Rockets, Ausar #9 Pistons)
for sc in SCRIPT["scenes"]:
    ch = sc["visual"]["chart"]
    ch["model"], ch["skin"] = "athlete", SKIN
    if ch.get("player") in NUMBERS:
        ch["number"] = NUMBERS[ch["player"]]
SCRIPT["scenes"][-1]["narration"] += " So which twin are you building around? Amen... or Ausar?"
SCRIPT["title"] = "Thompson twins: realistic body test"
META = {**T.META, "title": "SAMPLE — Thompson twins, realistic body"}
