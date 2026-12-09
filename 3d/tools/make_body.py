"""Generate a realistic basketball-player body (MakeHuman/MPFB, CC0) rigged to Mixamo's skeleton, for the 3D renderer.

Run with the `bpy` module + MPFB installed as a Blender extension (see 3d/tools/README.md):
    python3 3d/tools/make_body.py out.glb --muscle 0.9 --weight 0.45 --height 1.0 --skin african
The body is generic (no real person's likeness; the head is replaced by the licensed photo badge at render time).
Proportions are fitted to each player's combine numbers at render time (scene5.js fitBody).
A vertex attribute `COLOR_0` (R channel = cloth class / 8) marks the uniform:
    0 skin, 1 jersey, 2 shorts, 3 shoes, 4 socks, 5 jersey trim
so the renderer can colour it in each team's colours.
"""
import argparse, sys
import bpy, addon_utils
from mathutils import Vector

ap = argparse.ArgumentParser()
ap.add_argument("out")
ap.add_argument("--muscle", type=float, default=1.0)
ap.add_argument("--weight", type=float, default=0.55)
ap.add_argument("--height", type=float, default=1.0)
ap.add_argument("--proportions", type=float, default=1.0)
ap.add_argument("--skin", default="african", choices=["african", "asian", "caucasian", "mixed"])
ap.add_argument("--preview", default="")
a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:])

addon_utils.enable("bl_ext.user_default.mpfb", default_set=True)
M = lambda p, k: getattr(sys.modules["bl_ext.user_default.mpfb." + p], k)
HS = M("services.humanservice", "HumanService")
HOP = M("entities.objectproperties", "HumanObjectProperties")
TS = M("services.targetservice", "TargetService")
ES = M("services.exportservice", "ExportService")
OS = M("services.objectservice", "ObjectService")

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
h = HS.create_human()
eth = {"african": (1, 0, 0), "asian": (0, 1, 0), "caucasian": (0, 0, 1), "mixed": (0.34, 0.33, 0.33)}[a.skin]
vals = dict(gender=1.0, age=0.5, muscle=a.muscle, weight=a.weight, height=a.height, proportions=a.proportions,
            african=eth[0], asian=eth[1], caucasian=eth[2])
for k, v in vals.items():
    HOP.set_value(k, v, entity_reference=h)
TS.reapply_macro_details(h)
HS.add_builtin_rig(h, "mixamo")
root = ES.create_character_copy(h, name_suffix="_export")
bm = OS.find_object_of_type_amongst_nearest_relatives(root, "Basemesh")
ES.bake_modifiers_remove_helpers(bm, bake_masks=True, bake_subdiv=False, remove_helpers=True, also_proxy=False)
if bm.data.shape_keys:                       # bake the body shape into the mesh
    bpy.context.view_layer.objects.active = bm
    bm.shape_key_add(name="baked", from_mix=True)
    keys = bm.data.shape_keys.key_blocks
    for kb in list(keys)[:-1]:
        bm.shape_key_remove(kb)
    bm.shape_key_remove(bm.data.shape_keys.key_blocks[0])
for o in list(bpy.data.objects):             # keep only the export copy
    if o not in (root, bm) and o.parent not in (root,) and o is not root:
        if o.name.endswith("_export") or o.parent is root:
            continue
        bpy.data.objects.remove(o)

# ---- give unweighted vertices (nipples, navel...) their neighbours' bone weights, or they float when animated ----
_mesh = bm.data
_bone_ids = {g.index for g in bm.vertex_groups if g.name.startswith("mixamorig:")}
_nb = [[] for _ in _mesh.vertices]
for e in _mesh.edges:
    i, j = e.vertices; _nb[i].append(j); _nb[j].append(i)
_w = {v.index: {e.group: e.weight for e in v.groups if e.group in _bone_ids} for v in _mesh.vertices}
_todo = [i for i, d in _w.items() if not d]
print("unweighted vertices:", len(_todo))
while _todo:
    nxt = []
    for i in _todo:
        src = [_w[j] for j in _nb[i] if _w[j]]
        if not src:
            nxt.append(i); continue
        acc = {}
        for d in src:
            for g, wt in d.items():
                acc[g] = acc.get(g, 0) + wt / len(src)
        _w[i] = acc
        for g, wt in acc.items():
            bm.vertex_groups[g].add([i], wt, "REPLACE")
    if len(nxt) == len(_todo):
        break
    _todo = nxt
# ---- smooth bone weights over the torso so the chest deforms as one surface (no popping nipples/navel) ----
_mw = bm.matrix_world
_zs = [(_mw @ v.co).z for v in _mesh.vertices]
_H = max(_zs) - min(_zs); _z0 = min(_zs)
_arm = bm.parent if bm.parent and bm.parent.type == "ARMATURE" else [o for o in bpy.data.objects if o.type == "ARMATURE"][0]
_bz = {b.name.replace("mixamorig:", ""): (_arm.matrix_world @ b.head_local) for b in _arm.data.bones}
_ax = abs(_bz["LeftArm"].x - _bz["Neck"].x)
_reg = [v.index for v in _mesh.vertices if _bz["Hips"].z - 0.02 * _H < (_mw @ v.co).z < _bz["Neck"].z and abs((_mw @ v.co).x - _bz["Neck"].x) < 0.8 * _ax]
for _ in range(10):
    nw = {}
    for i in _reg:
        acc = dict((g, wt * 0.5) for g, wt in _w[i].items())
        for j in _nb[i]:
            for g, wt in _w[j].items():
                acc[g] = acc.get(g, 0) + 0.5 * wt / len(_nb[i])
        tot = sum(acc.values()) or 1
        nw[i] = {g: wt / tot for g, wt in acc.items() if wt / tot > 0.01}
    _w.update(nw)
for i in _reg:
    for g in _bone_ids:
        bm.vertex_groups[g].remove([i])
    for g, wt in _w[i].items():
        bm.vertex_groups[g].add([i], wt, "REPLACE")
print("weight-smoothed torso vertices:", len(_reg))
# ---- uniform classes from skin weights + height ----
arm = root
bone_z = {b.name.replace("mixamorig:", ""): (arm.matrix_world @ b.head_local) for b in arm.data.bones}
mesh = bm.data
mw = bm.matrix_world
zs = [(mw @ v.co).z for v in mesh.vertices]
H = max(zs) - min(zs); z0 = min(zs)
gname = {g.index: g.name.replace("mixamorig:", "") for g in bm.vertex_groups if g.name.startswith("mixamorig:")}
u = H / 1.97                                   # model units per real metre (MPFB bodies are oversized)
waist = bone_z["Spine"].z + 0.02 * u
knee = bone_z["LeftLeg"].z
hem = knee + 0.05 * u
neck = bone_z["Neck"]
arms = [bone_z["LeftArm"], bone_z["RightArm"]]
arm_x = abs(bone_z["LeftArm"].x - bone_z["Neck"].x)
# armhole centres: below and slightly inside the shoulder joint; scoop neck centre: front of the neck base
holes = [Vector((ah.x * 0.92, ah.y, ah.z - 0.075 * u)) for ah in arms]
scoop = Vector((neck.x, neck.y - 0.06 * u, neck.z - 0.035 * u))
TORSO = ("Spine", "Spine1", "Spine2", "LeftShoulder", "RightShoulder", "Neck")
cls = [-1] * len(mesh.vertices)
for v in mesh.vertices:
    vg = [e for e in v.groups if e.group in gname]
    if not vg:
        continue                                   # unweighted (e.g. nipples): inherit from neighbours below
    b = gname[max(vg, key=lambda e: e.weight).group]
    p = mw @ v.co
    z = p.z
    if any(t in b for t in ("Foot", "Toe")) or z < z0 + 0.075 * H:
        c = 3
    elif ("Leg" in b and "Up" not in b) and z < z0 + 0.16 * H:
        c = 4
    elif (b in ("Hips", "Spine") or "UpLeg" in b) and hem < z < waist + 0.03 * u:
        c = 2
    elif waist - 0.01 * u <= z < neck.z + 0.01 * u and abs(p.x - neck.x) < arm_x * 0.98 and "Hand" not in b:
        in_hole = min((p - hc).length for hc in holes) < 0.105 * u
        in_neck = (p - scoop).length < 0.085 * u or (z > neck.z - 0.025 * u and abs(p.x - neck.x) < 0.075 * u)
        c = 0 if (in_hole or in_neck) else 1
    else:
        c = 0
    cls[v.index] = c
nbr = [[] for _ in mesh.vertices]
for e in mesh.edges:
    i, j = e.vertices; nbr[i].append(j); nbr[j].append(i)
from collections import Counter as _C
while -1 in cls:                                   # unweighted vertices take their neighbours' class
    changed = False
    for i, c in enumerate(cls):
        if c == -1:
            known = [cls[j] for j in nbr[i] if cls[j] != -1]
            if known:
                cls[i] = _C(known).most_common(1)[0][0]; changed = True
    if not changed:
        cls = [0 if c == -1 else c for c in cls]
for _ in range(2):                                 # close pinholes / stray islands
    new = cls[:]
    for i, c in enumerate(cls):
        if nbr[i]:
            from collections import Counter as _C
            top, cnt = _C(cls[j] for j in nbr[i]).most_common(1)[0]
            if cnt >= len(nbr[i]) - 1 and top != c:
                new[i] = top
    cls = new
trim = [i for i, c in enumerate(cls) if c == 1 and any(cls[j] == 0 for j in nbr[i]) and (mw @ mesh.vertices[i].co).z > waist + 0.1 * u]
for i in trim:
    cls[i] = 5
# shoes: smooth away the toes, then bulk up; shorts flare; jersey drape
shoe = [i for i, c in enumerate(cls) if c == 3]
def taubin(idx, iters, lam=0.5, mu=-0.53):
    """Smooth a region without shrinking it (Taubin lambda/mu)."""
    co = {i: mesh.vertices[i].co.copy() for i in idx}
    for k in range(iters * 2):
        f = lam if k % 2 == 0 else mu
        nxt = {}
        for i in idx:
            if nbr[i]:
                avg = sum(((co[j] if j in co else mesh.vertices[j].co) for j in nbr[i]), Vector()) / len(nbr[i])
                nxt[i] = co[i] + (avg - co[i]) * f
        co.update(nxt)
    for i, c in co.items():
        mesh.vertices[i].co = c


jer = [i for i, c in enumerate(cls) if c in (1, 5)]
for _ in range(120):                                # jersey hangs flat off the chest (no nipples/abs showing)
    pos = {i: sum((mesh.vertices[j].co for j in nbr[i]), Vector()) / len(nbr[i]) for i in jer if nbr[i]}
    for i, q in pos.items():
        mesh.vertices[i].co = mesh.vertices[i].co.lerp(q, 0.5)
shoe = [i for i, c in enumerate(cls) if c == 3]
for _ in range(14):                                 # shoes: lose the toes
    pos = {i: sum((mesh.vertices[j].co for j in nbr[i]), Vector()) / len(nbr[i]) for i in shoe if nbr[i]}
    for i, q in pos.items():
        mesh.vertices[i].co = mesh.vertices[i].co.lerp(q, 0.5)
mesh.update()
for v in mesh.vertices:
    c = cls[v.index]; n = v.normal
    if c in (1, 5):
        v.co += n * 0.009 * u
    elif c == 2:
        t = min(1.0, max(0.0, ((mw @ v.co).z - hem) / max(0.01, waist - hem)))
        v.co += n * (0.02 + 0.045 * (1 - t) ** 1.5) * u
    elif c == 3:
        v.co += n * 0.028 * u
    elif c == 4:
        v.co += n * 0.004 * u
bpy.context.view_layer.objects.active = bm
bm.select_set(True)
try:                                               # MPFB ships custom normals: drop them so shading follows the new shape
    bpy.ops.mesh.customdata_custom_splitnormals_clear()
except Exception as e:
    print("normals clear:", e)
print("custom normals:", mesh.has_custom_normals)
col = mesh.color_attributes.new(name="Col", type="FLOAT_COLOR", domain="POINT")
for i, c in enumerate(cls):
    col.data[i].color = (c / 8.0, 0.0, 0.0, 1.0)
mesh.color_attributes.active_color = col
from collections import Counter
print("classes", Counter(cls), "height", round(H, 3), "verts", len(mesh.vertices), "bones", len(arm.data.bones))

if a.preview:          # quick Blender preview render of the uniform
    pal = {0: (0.075, 0.035, 0.02), 1: (0.8, 0.07, 0.12), 2: (0.8, 0.07, 0.12), 3: (0.95, 0.95, 0.95), 4: (0.95, 0.95, 0.95), 5: (1, 1, 1)}
    pc = mesh.color_attributes.new(name="Prev", type="FLOAT_COLOR", domain="POINT")
    for i, c in enumerate(cls):
        pc.data[i].color = (*pal[c], 1)
    mat = bpy.data.materials.new("prev"); mat.use_nodes = True
    nt = mat.node_tree; bsdf = nt.nodes["Principled BSDF"]; at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_name = "Prev"
    nt.links.new(at.outputs["Color"], bsdf.inputs["Base Color"]); bsdf.inputs["Roughness"].default_value = 0.55
    bm.data.materials.clear(); bm.data.materials.append(mat)
    for poly in mesh.polygons: poly.use_smooth = True
    sc = bpy.context.scene; sc.render.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "CYCLES"
    sc.render.resolution_x, sc.render.resolution_y = 600, 900
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
    cam.location = (1.6, -4.2, z0 + 0.55 * H); cam.rotation_euler = (1.5, 0, 0.36); cam.data.lens = 45
    for loc, en in [((3, -3, 4), 900), ((-3, -2, 3), 400), ((0, 3, 3), 500)]:
        L = bpy.data.objects.new("L", bpy.data.lights.new("L", "AREA")); L.data.energy = en; L.data.size = 3
        L.location = loc; L.rotation_euler = (Vector((0, 0, z0 + H / 2)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(L)
    sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.4
    sc.render.filepath = a.preview; bpy.ops.render.render(write_still=True)
    bm.data.materials.clear(); mesh.color_attributes.remove(mesh.color_attributes["Prev"])
    mesh.color_attributes.active_color = mesh.color_attributes["Col"]

for poly in mesh.polygons:
    poly.use_smooth = True
bpy.ops.object.select_all(action="DESELECT")
root.select_set(True); bm.select_set(True)
bpy.context.view_layer.objects.active = root
bpy.ops.export_scene.gltf(filepath=a.out, use_selection=True, export_format="GLB", export_animations=False,
                          export_skins=True, export_morph=False, export_vertex_color="ACTIVE", export_yup=True)
print("wrote", a.out)
