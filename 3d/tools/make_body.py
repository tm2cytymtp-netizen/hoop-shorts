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
ap.add_argument("--muscle", type=float, default=0.8)
ap.add_argument("--weight", type=float, default=0.42)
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

# =====================================================================================================
# v2 (owner request 2026-12-09): clothing as SEPARATE skinned meshes (jersey, shorts, shoes) layered over
# the body, hidden body skin under them deleted (no poke-through, no nipples), smooth garment edges,
# loose NBA-style shorts, V-neck jersey with trim. Build tuned from licensed photos of the twins
# (lean, long-limbed, broad shoulders): body TYPE only, never the face.
# =====================================================================================================
import bmesh
from collections import Counter
from mathutils.bvhtree import BVHTree

arm = root
mesh = bm.data
mw = bm.matrix_world
bz = {b.name.replace("mixamorig:", ""): (arm.matrix_world @ b.head_local) for b in arm.data.bones}
bone_ids = {g.index: g.name.replace("mixamorig:", "") for g in bm.vertex_groups if g.name.startswith("mixamorig:")}


def neighbours(me):
    nb = [[] for _ in me.vertices]
    for e in me.edges:
        i, j = e.vertices; nb[i].append(j); nb[j].append(i)
    return nb


nb = neighbours(mesh)
# ---- weights: fill unweighted vertices from neighbours ----
W = {v.index: {e.group: e.weight for e in v.groups if e.group in bone_ids and e.weight > 0} for v in mesh.vertices}
todo = [i for i, d in W.items() if not d]
print("unweighted vertices:", len(todo))
for _ in range(50):
    if not todo:
        break
    left = []
    for i in todo:
        src = [W[j] for j in nb[i] if W[j]]
        if not src:
            left.append(i); continue
        acc = Counter()
        for d in src:
            for g, wt in d.items():
                acc[g] += wt / len(src)
        W[i] = dict(acc)
        for g, wt in acc.items():
            bm.vertex_groups[g].add([i], wt, "REPLACE")
    todo = left

# ---- remove nipples: relax the nipple vertex groups (+2 rings) flat into the chest ----
nip_g = {bm.vertex_groups[n].index for n in ("nipple", "nippleTip") if n in bm.vertex_groups}
nip = {v.index for v in mesh.vertices if any(e.group in nip_g and e.weight > 0.01 for e in v.groups)}
gen_g = {bm.vertex_groups[n].index for n in ("genitals",) if n in bm.vertex_groups}
gen = {v.index for v in mesh.vertices if any(e.group in gen_g and e.weight > 0.01 for e in v.groups)}
for _ in range(1):
    nip |= {j for i in list(nip) for j in nb[i]}
CUT = nip | gen          # modelled details we cut out of garments (and the collision surface) and patch flat
print("detail vertices cut:", len(nip), len(gen))

zs = [(mw @ v.co).z for v in mesh.vertices]
z0, H = min(zs), max(zs) - min(zs)
u = H / 1.97                                   # model units per real metre
dom = []
for v in mesh.vertices:
    d = W[v.index]
    dom.append(bone_ids[max(d, key=d.get)] if d else "")
P = [mw @ v.co for v in mesh.vertices]
neck, arms = bz["Neck"], [bz["LeftArm"], bz["RightArm"]]
cx = neck.x
arm_x = abs(bz["LeftArm"].x - cx)
waist = bz["Spine"].z + 0.03 * u
knee = bz["LeftLeg"].z
hem = knee + 0.02 * u                          # NBA shorts end around the knee
ankle = bz["LeftFoot"].z
holes = [Vector((a_.x - (a_.x - cx) * 0.06, a_.y, a_.z - 0.085 * u)) for a_ in arms]
ARMS = ("Arm", "ForeArm", "Hand")


def jersey_v(i):
    p, b = P[i], dom[i]
    if any(b.endswith(t) or t + "Index" in b for t in ("ForeArm", "Hand")) or "Leg" in b or "Head" in b:
        return False
    if not (waist - 0.06 * u <= p.z <= neck.z + 0.02 * u) or abs(p.x - cx) > arm_x * 1.02:
        return False
    if min((p - h_).length for h_ in holes) < 0.115 * u:                       # big armholes
        return False
    vb = neck.z - 0.17 * u                                                       # V-neck bottom (front)
    if p.y < neck.y and p.z > vb and abs(p.x - cx) < 0.03 * u + 0.55 * (p.z - vb):
        return False
    if p.y >= neck.y and p.z > neck.z - 0.04 * u and abs(p.x - cx) < 0.085 * u:  # back neckline
        return False
    if b.endswith("Arm") and abs(p.x - cx) > arm_x * 0.8:
        return False
    return True


def shorts_v(i):
    p, b = P[i], dom[i]
    if any(t in b for t in ARMS) or not (hem <= p.z <= waist + 0.02 * u):
        return False
    return b in ("Hips", "Spine") or "UpLeg" in b or ("Leg" in b and p.z > hem)


def shoe_v(i):
    p, b = P[i], dom[i]
    return ("Foot" in b or "Toe" in b) or ("Leg" in b and "Up" not in b and p.z < ankle + 0.02 * u)


body_tree = BVHTree.FromPolygons([tuple(P_.to_tuple()) for P_ in P], [tuple(f.vertices) for f in mesh.polygons if not (set(f.vertices) & CUT)])


def garment(name, test, cls_main, process):
    """Copy the body faces whose vertices all pass `test` into a separate skinned object, then shape it."""
    me = mesh.copy(); me.name = name
    ob = bm.copy(); ob.data = me; ob.name = name
    bpy.context.scene.collection.objects.link(ob)
    b2 = bmesh.new(); b2.from_mesh(me); b2.verts.ensure_lookup_table()
    keep = {f.index for f in mesh.polygons if all(test(v) for v in f.vertices)}
    cutf = [f for f in b2.faces if f.index in keep and any(v.index in CUT for v in f.verts)]
    ring = {v for f in cutf for v in f.verts if v.index not in CUT}
    bmesh.ops.delete(b2, geom=[f for f in b2.faces if f.index not in keep] + cutf, context="FACES_ONLY")
    bmesh.ops.delete(b2, geom=[v for v in b2.verts if not v.link_faces], context="VERTS")
    hole_edges = [e for e in b2.edges if e.is_boundary and e.verts[0] in ring and e.verts[1] in ring]
    if hole_edges:                                  # patch the cut-outs flat
        r = bmesh.ops.holes_fill(b2, edges=hole_edges, sides=200)
        nf = r.get("faces", [])
        if nf:
            bmesh.ops.triangulate(b2, faces=nf)
        print(name, "patched holes:", len(nf))
    # drop tiny islands (stray faces)
    b2.verts.ensure_lookup_table(); seen = set(); isl = []
    for v in b2.verts:
        if v in seen: continue
        st, comp = [v], []
        seen.add(v)
        while st:
            x = st.pop(); comp.append(x)
            for e in x.link_edges:
                y = e.other_vert(x)
                if y not in seen: seen.add(y); st.append(y)
        isl.append(comp)
    for comp in isl:
        if len(comp) < 40:
            bmesh.ops.delete(b2, geom=comp, context="VERTS")
    b2.to_mesh(me); b2.free()
    for poly in me.polygons: poly.use_smooth = True
    gnb = neighbours(me)
    bnd = set()
    for e in me.edges:
        pass
    ecount = Counter()
    for poly in me.polygons:
        for k in poly.edge_keys: ecount[k] += 1
    bedges = [k for k, c in ecount.items() if c == 1]
    bnb = {}
    for i, j in bedges:
        bnd.add(i); bnd.add(j); bnb.setdefault(i, []).append(j); bnb.setdefault(j, []).append(i)
    cls = [cls_main] * len(me.vertices)
    process(ob, me, gnb, bnd, bnb, cls)
    col = me.color_attributes.new(name="Col", type="FLOAT_COLOR", domain="POINT")
    for i, c in enumerate(cls):
        col.data[i].color = (c / 8.0, 0, 0, 1)
    me.color_attributes.active_color = col
    print(name, "verts", len(me.vertices), "trim", cls.count(5))
    return ob, keep


def relax(me, idx, nbrs, iters, f=0.5):
    for _ in range(iters):
        new = {i: sum((me.vertices[j].co for j in nbrs[i]), Vector()) / len(nbrs[i]) for i in idx if nbrs.get(i) if isinstance(nbrs, dict)} \
            if isinstance(nbrs, dict) else {i: sum((me.vertices[j].co for j in nbrs[i]), Vector()) / len(nbrs[i]) for i in idx if nbrs[i]}
        for i, q in new.items():
            me.vertices[i].co = me.vertices[i].co.lerp(q, f)


def push_out(me, gap):
    """Keep the garment at least `gap` outside the body surface (no skin poking through)."""
    me.update()
    for v in me.vertices:
        loc, nrm, _, _ = body_tree.find_nearest(v.co)
        if loc is None: continue
        d = (v.co - loc).dot(nrm)
        if d < gap:
            v.co += nrm * (gap - d)


def ring_from(bnd, gnb, n):
    r = set(bnd)
    for _ in range(n):
        r |= {j for i in list(r) for j in gnb[i]}
    return r


def proc_jersey(ob, me, gnb, bnd, bnb, cls):
    inner = [i for i in range(len(me.vertices)) if i not in bnd]
    relax(me, list(bnd), bnb, 25)                  # smooth the neckline/armhole/hem curves
    relax(me, inner, gnb, 60)                      # fabric hangs flat (no chest/ab detail)
    for v in me.vertices: v.co += v.normal * 0.01 * u
    push_out(me, 0.011 * u)
    hemz = waist - 0.02 * u
    for i in {b for b in bnd if me.vertices[b].co.z > hemz + 0.05 * u}:
        cls[i] = 5                                 # contrasting trim on neckline + armholes


def proc_shorts(ob, me, gnb, bnd, bnb, cls):
    legs = {"Left": (bz["LeftUpLeg"], bz["LeftLeg"]), "Right": (bz["RightUpLeg"], bz["RightLeg"])}
    for i, v in enumerate(me.vertices):
        p = v.co
        side = "Left" if (p.x - cx) * (bz["LeftUpLeg"].x - cx) > 0 else "Right"
        a_, b_ = legs[side]
        ab = b_ - a_; t = max(0.0, min(1.0, (p - a_).dot(ab) / ab.length_squared))
        c = a_ + ab * t
        rv = p - c; rv.z = 0
        loose = 0.035 * u + 0.05 * u * max(0.0, (waist - p.z) / max(0.01, waist - hem))   # flare to the hem
        if rv.length > 1e-6 and p.z < bz["Hips"].z:
            v.co = p + rv.normalized() * loose
        else:
            v.co = p + v.normal * 0.016 * u
    relax(me, list(bnd), bnb, 20)                  # smooth waistband + hem curves
    relax(me, list(range(len(me.vertices))), gnb, 6)
    push_out(me, 0.02 * u)
    lo = min(v.co.z for v in me.vertices)
    for i in ring_from({b for b in bnd if me.vertices[b].co.z < lo + 0.06 * u}, gnb, 1):
        cls[i] = 5                                 # hem stripe


def proc_shoes(ob, me, gnb, bnd, bnb, cls):
    allv = list(range(len(me.vertices)))
    relax(me, allv, gnb, 25)
    for side in (1, -1):
        ids = [i for i in allv if (me.vertices[i].co.x - cx) * side > 0]
        if not ids: continue
        c = sum((me.vertices[i].co for i in ids), Vector()) / len(ids)
        for i in ids:
            v = me.vertices[i]
            d = v.co - c
            v.co = c + Vector((d.x * 1.18, d.y * 1.12, d.z * 1.05))
            if v.co.z < z0 + 0.012 * u:
                v.co.z = z0                         # flat sole
    push_out(me, 0.012 * u)
    for i in allv:
        if me.vertices[i].co.z < z0 + 0.02 * u:
            cls[i] = 5                             # sole in trim colour


jer, jk = garment("Jersey", jersey_v, 1, proc_jersey)
sho, sk = garment("Shorts", shorts_v, 2, proc_shorts)
shoes, fk = garment("Shoes", shoe_v, 3, proc_shoes)

# ---- delete body skin hidden under the garments (shrunk by one ring so edges stay covered) ----
def interior(faces):
    vs = Counter()
    fv = {f: mesh.polygons[f].vertices for f in faces}
    covered = set(v for f in faces for v in fv[f])
    edge = set()
    for f in mesh.polygons:
        if f.index not in faces:
            edge |= set(f.vertices) & covered
    return {f for f in faces if not (set(fv[f]) & edge)}


hide = interior(jk) | interior(sk) | interior(fk)
b3 = bmesh.new(); b3.from_mesh(mesh); b3.faces.ensure_lookup_table()
bmesh.ops.delete(b3, geom=[b3.faces[i] for i in hide], context="FACES")
b3.to_mesh(mesh); b3.free()
print("hidden body faces removed:", len(hide))
# body colour classes: skin 0, socks 4
P = [mw @ v.co for v in mesh.vertices]
col = mesh.color_attributes.new(name="Col", type="FLOAT_COLOR", domain="POINT")
for v in mesh.vertices:
    gs = [e for e in v.groups if e.group in bone_ids and e.weight > 0]
    b = bone_ids[max(gs, key=lambda e: e.weight).group] if gs else ""
    sock = ("Leg" in b and "Up" not in b) and P[v.index].z < z0 + 0.15 * H
    col.data[v.index].color = ((4 if sock else 0) / 8.0, 0, 0, 1)
mesh.color_attributes.active_color = col
for poly in mesh.polygons: poly.use_smooth = True
bpy.context.view_layer.objects.active = bm
try:
    bpy.ops.object.select_all(action="DESELECT"); bm.select_set(True)
    bpy.ops.mesh.customdata_custom_splitnormals_clear()
except Exception as e:
    print("normals:", e)

objs = [bm, jer, sho, shoes]
if a.preview:
    pal = {0: (0.075, 0.035, 0.02), 1: (0.8, 0.02, 0.04), 2: (0.8, 0.02, 0.04), 3: (0.9, 0.9, 0.9), 4: (0.9, 0.9, 0.9), 5: (0.02, 0.02, 0.02)}
    mat = bpy.data.materials.new("prev"); mat.use_nodes = True
    nt = mat.node_tree; bsdf = nt.nodes["Principled BSDF"]; at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_name = "Prev"
    nt.links.new(at.outputs["Color"], bsdf.inputs["Base Color"]); bsdf.inputs["Roughness"].default_value = 0.6
    for o in objs:
        me = o.data; src = me.color_attributes["Col"]
        pc = me.color_attributes.new(name="Prev", type="FLOAT_COLOR", domain="POINT")
        for i, d in enumerate(src.data):
            pc.data[i].color = (*pal[int(round(d.color[0] * 8))], 1)
        me.materials.clear(); me.materials.append(mat)
    sc = bpy.context.scene; sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x, sc.render.resolution_y = 900, 900
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
    for loc, en in [((3, -3, 4), 900), ((-3, -2, 3), 400), ((0, 3, 3), 500)]:
        L = bpy.data.objects.new("L", bpy.data.lights.new("L", "AREA")); L.data.energy = en; L.data.size = 3
        L.location = loc; L.rotation_euler = (Vector((0, 0, z0 + H / 2)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(L)
    sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.4
    shots = [((0.0, -4.6, z0 + 0.5 * H), (1.5708, 0, 0), 40), ((3.8, 2.6, z0 + 0.55 * H), (1.5708, 0, 2.17), 40),
             ((0.0, -1.7, z0 + 0.74 * H), (1.5708, 0, 0), 50)]
    for k, (loc, rot, lens) in enumerate(shots):
        cam.location, cam.rotation_euler, cam.data.lens = loc, rot, lens
        sc.render.filepath = a.preview.replace(".png", f"_{k}.png"); bpy.ops.render.render(write_still=True)
    for o in objs:
        o.data.materials.clear(); o.data.color_attributes.remove(o.data.color_attributes["Prev"])
        o.data.color_attributes.active_color = o.data.color_attributes["Col"]

bpy.ops.object.select_all(action="DESELECT")
for o in [root] + objs:
    o.select_set(True)
bpy.context.view_layer.objects.active = root
bpy.ops.export_scene.gltf(filepath=a.out, use_selection=True, export_format="GLB", export_animations=False,
                          export_skins=True, export_morph=False, export_vertex_color="ACTIVE", export_yup=True)
print("wrote", a.out)
