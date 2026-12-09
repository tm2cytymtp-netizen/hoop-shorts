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
ap.add_argument("--weight", type=float, default=0.5)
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
# more masculine + muscular athletic build (owner request 2026-12-09): V-taper, chest, lats, shoulders, arms, legs
import os as _os
_tdir = _os.path.join(_os.path.dirname(sys.modules["bl_ext.user_default.mpfb"].__file__), "data", "targets")
MUSCLE_TARGETS = {
    "torso/torso-vshape-incr": 0.8, "torso/torso-muscle-dorsi-incr": 0.7, "torso/torso-muscle-pectoral-incr": 0.55,
    "torso/torso-scale-horiz-incr": 0.15,
    **{f"arms/{sd}-upperarm-muscle-incr": 0.75 for sd in "lr"}, **{f"arms/{sd}-upperarm-shoulder-muscle-incr": 0.85 for sd in "lr"},
    **{f"arms/{sd}-lowerarm-muscle-incr": 0.6 for sd in "lr"},
    **{f"legs/{sd}-upperleg-muscle-incr": 0.55 for sd in "lr"}, **{f"legs/{sd}-lowerleg-muscle-incr": 0.5 for sd in "lr"},
}
for t, w in MUSCLE_TARGETS.items():
    fp = _os.path.join(_tdir, t + ".target.gz")
    if _os.path.exists(fp):
        TS.load_target(h, fp, weight=w)
    else:
        print("missing target", t)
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
import bmesh, math, json
JER_TREE = None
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
for _ in range(3):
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
holes = [Vector((a_.x + (a_.x - cx) * 0.05, a_.y, a_.z - 0.115 * u)) for a_ in arms]   # lower + outward: straps cover the shoulder
ARMS = ("Arm", "ForeArm", "Hand")


def jersey_v(i):
    p, b = P[i], dom[i]
    if any(b.endswith(t) or t + "Index" in b for t in ("ForeArm", "Hand")) or "Leg" in b or "Head" in b:
        return False
    if not (waist - 0.06 * u <= p.z <= neck.z + 0.02 * u) or abs(p.x - cx) > arm_x * 1.02:
        return False
    if min((p - h_).length for h_ in holes) < 0.105 * u:                       # armholes
        return False
    vb = neck.z - 0.14 * u                                                       # V-neck bottom (front)
    if p.y < neck.y and p.z > vb and abs(p.x - cx) < 0.025 * u + 0.45 * (p.z - vb):
        return False
    if p.y >= neck.y and p.z > neck.z - 0.04 * u and abs(p.x - cx) < 0.085 * u:  # back neckline
        return False
    if b.endswith("Arm") and abs(p.x - cx) > arm_x * 0.97:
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
    # baggy: below the chest the jersey hangs straight down instead of following the waist in
    chest_z = bz["Spine2"].z
    cy = sum(v.co.y for v in me.vertices) / len(me.vertices)
    NB = 48; rmax = [0.0] * NB
    def _bin(v):
        return int((math.atan2(v.co.y - cy, v.co.x - cx) + math.pi) / (2 * math.pi) * NB) % NB
    for v in me.vertices:
        if abs(v.co.z - chest_z) < 0.05 * u:
            k = _bin(v); rmax[k] = max(rmax[k], math.hypot(v.co.x - cx, v.co.y - cy))
    for k in range(NB):                            # fill empty bins from neighbours
        if rmax[k] == 0: rmax[k] = max(rmax[(k - 1) % NB], rmax[(k + 1) % NB])
    for v in me.vertices:
        if v.co.z < chest_z:
            k = _bin(v); r = math.hypot(v.co.x - cx, v.co.y - cy)
            tgt = (rmax[k] * 0.5 + rmax[(k - 1) % NB] * 0.25 + rmax[(k + 1) % NB] * 0.25) * 0.99
            t = min(1.0, (chest_z - v.co.z) / (0.12 * u))
            if r > 1e-6 and r < tgt:
                f = (r + (tgt - r) * t) / r
                v.co.x = cx + (v.co.x - cx) * f; v.co.y = cy + (v.co.y - cy) * f
    relax(me, inner, gnb, 20)
    me.update()
    for v in me.vertices: v.co += v.normal * 0.016 * u
    push_out(me, 0.016 * u)
    global JER_TREE
    JER_TREE = BVHTree.FromPolygons([v.co.to_tuple() for v in me.vertices], [tuple(f.vertices) for f in me.polygons])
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
    if JER_TREE:                                   # waistband sits over the tucked jersey hem
        me.update()
        for v in me.vertices:
            if v.co.z > bz["Hips"].z - 0.06 * u:
                loc, nrm, _, _ = JER_TREE.find_nearest(v.co)
                if loc is not None:
                    d = (v.co - loc).dot(nrm)
                    if d < 0.01 * u: v.co += nrm * (0.01 * u - d)
        relax(me, list(bnd), bnb, 12)              # re-smooth the waistband after pushing it out
        relax(me, list(range(len(me.vertices))), gnb, 3)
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
def make_sneaker(S):
    """Anatomical basketball sneaker, lofted from the foot's own outline (narrow heel, arch, wide forefoot,
    rounded toe box), with a cupsole, toe spring and a padded collar above the ankle. A separate RIGID piece:
    skinned 100% to the Foot bone so it moves with the foot without bending or warping."""
    foot, toe = bz[S + "Foot"], bz[S + "ToeBase"]
    fwd = Vector((toe.x - foot.x, toe.y - foot.y, 0)).normalized()
    lat = Vector((-fwd.y, fwd.x, 0))
    O = Vector((foot.x, foot.y, z0))
    ids = [i for i in range(len(P)) if dom[i].startswith(S) and ("Foot" in dom[i] or "Toe" in dom[i] or
           ("Leg" in dom[i] and "Up" not in dom[i] and P[i].z < foot.z + 0.02 * u))]
    A = [(P[i] - O).dot(fwd) for i in ids]; Lt = [(P[i] - O).dot(lat) for i in ids]; Z = [P[i].z for i in ids]
    heel, tip = min(A) - 0.012 * u, max(A) + 0.02 * u
    N, M = 30, 24
    sole_t, wall = 0.03 * u, 0.011 * u
    ankle_a = 0.0                                  # ankle joint sits over a = 0
    collar = foot.z + 0.105 * u                    # mid-top basketball collar above the ankle bone
    rows = []
    for k in range(N + 1):
        a = heel + (tip - heel) * k / N
        win = [(Lt[n], Z[n]) for n in range(len(ids)) if abs(A[n] - a) < (tip - heel) / N * 1.5]
        rows.append((a, win))
    lo, hi, top = [], [], []
    for k, (a, win) in enumerate(rows):
        if win:
            lo.append(min(w[0] for w in win) - wall); hi.append(max(w[0] for w in win) + wall)
            top.append(max(w[1] for w in win if w[1] < collar) + 0.014 * u if any(w[1] < collar for w in win) else collar)
        else:
            lo.append(None); hi.append(None); top.append(None)
    def fill(arr):
        last = next(x for x in arr if x is not None)
        out = []
        for x in arr:
            last = x if x is not None else last; out.append(last)
        return out
    lo, hi, top = fill(lo), fill(hi), fill(top)
    def smooth(arr, it=4):
        for _ in range(it):
            arr = [arr[0]] + [(arr[i - 1] + 2 * arr[i] + arr[i + 1]) / 4 for i in range(1, len(arr) - 1)] + [arr[-1]]
        return arr
    lo, hi, top = smooth(lo), smooth(hi), smooth(top)
    for k, (a, _) in enumerate(rows):
        t = k / N
        if a < ankle_a + 0.11 * u:                 # heel counter + collar, then the tongue sloping down the instep
            top[k] = max(top[k], collar - 0.45 * max(0.0, a - (ankle_a + 0.01 * u)))
        top[k] = max(top[k], z0 + 0.065 * u)       # toe box height
        if t > 0.9:                                # round the toe tip
            f = math.sqrt(max(0.0, 1 - ((t - 0.9) / 0.1) ** 2))
            c_ = (lo[k] + hi[k]) / 2; hw = (hi[k] - lo[k]) / 2 * (0.35 + 0.65 * f)
            lo[k], hi[k] = c_ - hw, c_ + hw
            top[k] = z0 + (top[k] - z0) * (0.55 + 0.45 * f)
        if t < 0.12:                               # round the heel
            f = math.sqrt(max(0.0, 1 - ((0.12 - t) / 0.12) ** 2))
            c_ = (lo[k] + hi[k]) / 2; hw = (hi[k] - lo[k]) / 2 * (0.55 + 0.45 * f)
            lo[k], hi[k] = c_ - hw, c_ + hw
    me = bpy.data.meshes.new("Shoe" + S); ob = bpy.data.objects.new("Shoe" + S, me)
    bpy.context.scene.collection.objects.link(ob)
    b4 = bmesh.new()
    grid = []
    for k, (a, _) in enumerate(rows):
        t = k / N
        spring = 0.014 * u * max(0.0, (t - 0.78) / 0.22) ** 2
        cl, hw, ht = (lo[k] + hi[k]) / 2, (hi[k] - lo[k]) / 2, top[k] - z0
        ring = []
        for m in range(M):
            th = 2 * math.pi * m / M
            cx_, sz = math.cos(th), math.sin(th)
            x = math.copysign(abs(cx_) ** 0.55, cx_)        # rounded-rectangle (superellipse) section
            zz = math.copysign(abs(sz) ** 0.55, sz)
            zz = max(zz, -0.95)
            zn = (zz + 0.95) / 1.95                          # 0 = sole bottom, 1 = top
            bulge = 1.0 + 0.06 * math.sin(zn * math.pi)      # sidewall bulges slightly
            q = O + fwd * a + lat * (cl + x * hw * (1.04 if zn < 0.2 else bulge))
            q.z = z0 + spring * (1 - zn) + zn * ht
            ring.append(b4.verts.new(q))
        grid.append(ring)
    faces_top = []
    for k in range(N):
        for m in range(M):
            f = b4.faces.new((grid[k][m], grid[k][(m + 1) % M], grid[k + 1][(m + 1) % M], grid[k + 1][m]))
            a_mid = rows[k][0]
            zs_ = [vv.co.z for vv in f.verts]
            if a_mid < ankle_a + 0.02 * u and min(zs_) > collar - 0.025 * u:
                faces_top.append(f)                          # ankle opening
    for ring, end in ((grid[0], True), (grid[-1], False)):
        c = b4.verts.new(sum((v.co for v in ring), Vector()) / len(ring))
        for m in range(M):
            a_, b_ = ring[m], ring[(m + 1) % M]
            b4.faces.new((c, b_, a_) if end else (c, a_, b_))
    bmesh.ops.delete(b4, geom=faces_top, context="FACES_ONLY")
    bmesh.ops.recalc_face_normals(b4, faces=b4.faces)
    b4.to_mesh(me); b4.free()
    for poly in me.polygons: poly.use_smooth = True
    cls = []
    for v in me.vertices:
        a_ = (v.co - O).dot(fwd)
        if v.co.z < z0 + sole_t:
            c = 6                                    # cupsole
        elif v.co.z < z0 + sole_t + 0.006 * u:
            c = 7                                    # mudguard stripe
        elif a_ < ankle_a + 0.05 * u and v.co.z > collar - 0.03 * u:
            c = 5                                    # padded collar
        elif a_ > (tip - heel) * 0.62 + heel and v.co.z > z0 + sole_t + 0.03 * u:
            c = 3                                    # toe box
        else:
            c = 3
        cls.append(c)
    col = me.color_attributes.new(name="Col", type="FLOAT_COLOR", domain="POINT")
    for i, c in enumerate(cls): col.data[i].color = (c / 8.0, 0, 0, 1)
    me.color_attributes.active_color = col
    gF = ob.vertex_groups.new(name="mixamorig:" + S + "Foot")
    gF.add([v.index for v in me.vertices], 1.0, "REPLACE")   # rigid: moves with the foot, never bends
    ob.parent = root
    md = ob.modifiers.new("Armature", "ARMATURE"); md.object = root
    print("sneaker", S, "verts", len(me.vertices), "length", round((tip - heel) / u, 3), "m",
          "width", round(max(hi[k] - lo[k] for k in range(N + 1)) / u, 3), "m")
    return ob


shoeL, shoeR = make_sneaker("Left"), make_sneaker("Right")
fk = {f.index for f in mesh.polygons if all(shoe_v(v) for v in f.vertices)}   # feet under the shoes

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


hide = interior(jk) | interior(sk) | fk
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

objs = [bm, jer, sho, shoeL, shoeR]
# ---- decal anchor points for the renderer (jersey numbers), in glTF coordinates (x, y-up, z-forward) ----
jw = [jer.matrix_world @ v.co for v in jer.data.vertices]
num_z = bz["Spine2"].z - 0.035 * u
band = [q for q in jw if abs(q.x - cx) < 0.04 * u and abs(q.z - num_z) < 0.04 * u]
meta = {"cx": cx, "num_y": num_z, "front_z": -min(q.y for q in band), "back_z": -max(q.y for q in band),
        "num_h": 0.2 * u, "u": u, "z0": z0, "height": H}
json.dump(meta, open(a.out.replace(".glb", ".json"), "w"), indent=1)
print("decal meta", {k: round(v, 3) for k, v in meta.items()})
if a.preview:
    pal = {0: (0.075, 0.035, 0.02), 1: (0.8, 0.02, 0.04), 2: (0.8, 0.02, 0.04), 3: (0.02, 0.02, 0.025), 4: (0.9, 0.9, 0.9), 5: (0.9, 0.9, 0.9), 6: (0.92, 0.92, 0.92), 7: (0.8, 0.02, 0.04)}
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
