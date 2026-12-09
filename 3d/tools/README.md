# 3d/tools — realistic athlete body

`make_body.py` builds `3d/models/athlete.glb`: a generic athletic male body from MakeHuman/MPFB (assets CC0),
rigged to Mixamo's skeleton, with a painted-on uniform (jersey, trim, shorts, socks, shoes) that the renderer
colours per team. No real person's likeness: the head is always replaced by the licensed photo badge.

Setup (once per machine):
    pip install --break-system-packages bpy            # Blender as a Python module (~430 MB)
    git clone --depth 1 https://github.com/makehumancommunity/mpfb2 /tmp/mpfb2
    D=$(python3 -c "import bpy;print(bpy.utils.user_resource('EXTENSIONS'))" | tail -1)
    mkdir -p "$D/user_default" && cp -r /tmp/mpfb2/src/mpfb "$D/user_default/mpfb"
Build:
    python3 3d/tools/make_body.py 3d/models/athlete.glb [--muscle 1.0 --weight 0.55 --preview prev.png]

Use in an episode: stickman chart `"model": "athlete", "skin": "#4a2c1e"` (+ `"body"` combine numbers to fit
height/wingspan). Without `model` the classic Mixamo Y Bot mannequin is used.
