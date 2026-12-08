// ---------------------------------------------------------------- build shader (per-part blueprint / solid / dissolve)
const PART = { arms: 0, thighs: 1, shins: 2, torso: 3, head: 4 };
function boneGroup(name) {
  const n = name.replace('mixamorig', '');
  if (/Neck|Head|Eye/.test(n)) return PART.head;
  if (/Arm|Hand/.test(n)) return PART.arms;
  if (/UpLeg/.test(n)) return PART.thighs;
  if (/Leg|Foot|Toe/.test(n)) return PART.shins;
  return PART.torso;
}
function uniformsFor(colors) {
  return { uSolid: { value: [1, 1, 1, 1, 1] }, uReveal: { value: 1 }, uRevealPart: { value: -1 },
           uColors: { value: colors.map((c) => new THREE.Color(c)) }, uTime: { value: 0 } };
}
function patch(mat, ghost, U) {
  mat.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = 'attribute float partId;\nvarying float vPart;\nvarying vec3 vW;\n' + sh.vertexShader.replace(
      '#include <skinning_vertex>', '#include <skinning_vertex>\n vPart = partId;\n vW = (modelMatrix * vec4(transformed, 1.0)).xyz;');
    const head = `varying float vPart; varying vec3 vW; uniform float uSolid[5]; uniform float uReveal; uniform float uRevealPart;
      uniform vec3 uColors[5]; uniform float uTime;
      float hsh(vec3 p){ p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
      float solidness(){ int i = int(vPart + 0.5); float s = uSolid[i];
        if (abs(vPart - uRevealPart) < 0.5) { float n = hsh(floor(vW * 40.0)); s = step(n, uReveal); } return s; }\n`;
    sh.fragmentShader = head + sh.fragmentShader;
    if (ghost) {
      sh.fragmentShader = sh.fragmentShader.replace('#include <dithering_fragment>',
        `#include <dithering_fragment>\n if (solidness() > 0.5) discard;
         float scan = 0.65 + 0.35 * step(0.5, fract(vW.y * 40.0 - uTime * 2.0));
         gl_FragColor = vec4(0.38, 0.77, 1.0, 0.55 * scan);`);
    } else {
      sh.fragmentShader = sh.fragmentShader.replace('#include <color_fragment>',
        `#include <color_fragment>\n if (solidness() < 0.5) discard;
         int pi = int(vPart + 0.5); diffuseColor.rgb = uColors[pi];
         if (abs(vPart - uRevealPart) < 0.5 && uReveal < 1.0) {
           float n = hsh(floor(vW * 40.0)); float edge = smoothstep(0.0, 0.08, uReveal - n);
           diffuseColor.rgb = mix(vec3(1.0, 0.85, 0.3) * 3.0, diffuseColor.rgb, edge); }`);
    }
  };
  mat.needsUpdate = true;
  return mat;
}

// ---------------------------------------------------------------- rigs
const loaderT = new THREE.TextureLoader();
function discMesh(tex, size) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false }));
  m.renderOrder = 2; scene.add(m); return m;
}
function greyDiscTex() {
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d');
  g.fillStyle = '#60646f'; g.beginPath(); g.arc(128, 128, 112, 0, Math.PI * 2); g.fill();
  g.lineWidth = 10; g.strokeStyle = '#3c3f4b'; g.stroke();
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
const HAS_YBOT = (await fetch('models/Ybot.fbx', { method: 'HEAD' })).ok;
async function loadBody() {
  if (HAS_YBOT) {                                     // Mixamo Y Bot (male), FBX in centimetres
    const { FBXLoader } = await import('three/addons/loaders/FBXLoader.js');
    const f = await new FBXLoader().loadAsync('models/Ybot.fbx');
    const g = new THREE.Group(); f.scale.setScalar(0.01); g.add(f); return g;
  }
  return (await new GLTFLoader().loadAsync('models/Xbot.glb')).scene;
}
async function makeRig(colors, ghostable) {
  const model = await loadBody();
  const U = uniformsFor(colors);
  const meshes = []; model.traverse((o) => { if (o.isSkinnedMesh) meshes.push(o); });
  for (const m of meshes) {
    const geo = m.geometry, si = geo.attributes.skinIndex, sw = geo.attributes.skinWeight, bones = m.skeleton.bones;
    const part = new Float32Array(si.count);
    for (let v = 0; v < si.count; v++) {
      let best = 0, bw = -1;
      for (let k = 0; k < 4; k++) { const w = sw.getComponent(v, k); if (w > bw) { bw = w; best = si.getComponent(v, k); } }
      part[v] = boneGroup(bones[best].name);
    }
    geo.setAttribute('partId', new THREE.BufferAttribute(part, 1));
    const isJoint = /Joint/.test(m.name);
    m.material = patch(new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: isJoint ? 0.3 : 0.45, metalness: isJoint ? 0.5 : 0.08 }), false, U);
    m.castShadow = true; m.frustumCulled = false;
    if (ghostable) {
      const gh = new THREE.SkinnedMesh(geo, patch(new THREE.MeshBasicMaterial({ wireframe: true, transparent: true, depthWrite: false }), true, U));
      gh.bind(m.skeleton, m.bindMatrix); gh.frustumCulled = false; m.parent.add(gh);
    }
  }
  scene.add(model);
  const B = {}; model.traverse((o) => { if (o.isBone) B[o.name.replace('mixamorig', '')] = o; });
  B.Head.scale.setScalar(0.001);
  model.rotation.y = Math.PI / 2; model.updateMatrixWorld(true);
  const wp = (b) => b.getWorldPosition(new THREE.Vector3());
  const len = (a, b) => wp(B[a]).distanceTo(wp(B[b]));
  const rest = {}; for (const k in B) rest[k] = B[k].quaternion.clone();
  return { model, B, U, wp, rest, hips0: wp(B.Hips).sub(model.position), restHips: B.Hips.position.clone(),
           L: { th: len('RightUpLeg', 'RightLeg'), sh: len('RightLeg', 'RightFoot'), ua: len('RightArm', 'RightForeArm'), fa: len('RightForeArm', 'RightHand') },
           ankleY: wp(B.RightFoot).y, bob: V(0, 0), bobV: V(0, 0), hist: [] };
}
function aim(bone, child, target) {
  bone.updateMatrixWorld(true);
  const bp = bone.getWorldPosition(new THREE.Vector3()), cp = child.getWorldPosition(new THREE.Vector3());
  const q = new THREE.Quaternion().setFromUnitVectors(cp.sub(bp).normalize(), target.clone().sub(bp).normalize());
  const wq = bone.getWorldQuaternion(new THREE.Quaternion());
  const pq = bone.parent.getWorldQuaternion(new THREE.Quaternion());
  bone.quaternion.copy(pq.invert().multiply(q.multiply(wq)));
  bone.updateMatrixWorld(true);
}
function ik3(a, t, l1, l2, pole) {
  const at = t.clone().sub(a), d = Math.min(l1 + l2 - 1e-3, Math.max(1e-3, at.length()));
  const dir = at.clone().normalize();
  const pv = pole.clone().sub(a); pv.sub(dir.clone().multiplyScalar(pv.dot(dir))).normalize();
  const A = Math.acos(Math.min(1, Math.max(-1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))));
  return a.clone().add(dir.multiplyScalar(Math.cos(A) * l1)).add(pv.multiplyScalar(Math.sin(A) * l1));
}
function limb(R, up, mid, end, target, pole, l1, l2) { const a = R.wp(up); aim(up, mid, ik3(a, target, l1, l2, pole)); aim(mid, end, target); }
const Z = new THREE.Vector3(0, 0, 1);

// pose one rig from a 2D frame record {p, lean, f, sh, hn, hf, fn, ff}
function poseRig(R, fr) {
  const { B, model, wp } = R, f = fr.f;
  for (const k in R.rest) B[k].quaternion.copy(R.rest[k]);
  B.Hips.position.copy(R.restHips);
  model.rotation.y = f > 0 ? Math.PI / 2 : -Math.PI / 2;
  model.position.set(0, 0, 0); model.updateMatrixWorld(true);
  const h0 = wp(B.Hips);
  const px = Xw(fr.p[0]), py = h0.y - 0.09 + (C.PY - fr.p[1]) * KY;
  model.position.set(px - h0.x, py - h0.y, -h0.z);
  model.updateMatrixWorld(true);
  const lean = THREE.MathUtils.degToRad(fr.lean) * -f;
  for (const [name, share] of [['Spine', 0.3], ['Spine1', 0.35], ['Spine2', 0.35]]) {
    const b = B[name]; b.updateMatrixWorld(true);
    const wq = b.getWorldQuaternion(new THREE.Quaternion());
    const rot = new THREE.Quaternion().setFromAxisAngle(Z, lean * share);
    const pq = b.parent.getWorldQuaternion(new THREE.Quaternion());
    b.quaternion.copy(pq.invert().multiply(rot.multiply(wq))); b.updateMatrixWorld(true);
  }
  const near = f > 0 ? 'Right' : 'Left', far = f > 0 ? 'Left' : 'Right';
  const pel3 = wp(B.Hips);
  // feet: planted -> world x (no sliding); airborne -> relative to the pelvis
  for (const [side, ft2, z] of [[near, fr.fn, 0.11], [far, fr.ff, -0.11]]) {
    const air = smooth((C.FY - ft2[1] - 2) / 30);
    const xw = Xw(ft2[0]), xr = pel3.x + (ft2[0] - fr.p[0]) * KL;
    const y = Math.max(0.06, (C.FY - ft2[1]) * KL + 0.06);
    const tgt = new THREE.Vector3(xw + (xr - xw) * air, y - 0.06 + R.ankleY, z);
    const hip = wp(B[side + 'UpLeg']);
    limb(R, B[side + 'UpLeg'], B[side + 'Leg'], B[side + 'Foot'], tgt, hip.clone().add(new THREE.Vector3(f * 1.0, -0.4, z * 0.5)), R.L.th, R.L.sh);
    const fb = B[side + 'Foot'];
    const fq = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, f > 0 ? Math.PI / 2 : -Math.PI / 2, 0))
      .multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), 0.9 + air * 0.6));
    fb.quaternion.copy(fb.parent.getWorldQuaternion(new THREE.Quaternion()).invert().multiply(fq));
  }
  // hands: shoulder-relative 2D offsets, scaled to the 3D arm
  const out = {};
  for (const [side, h2, hz, key] of [[near, fr.hn, 0.2, 'n'], [far, fr.hf, -0.14, 'f']]) {
    const sp = wp(B[side + 'Arm']);
    const tgt = new THREE.Vector3(sp.x + (h2[0] - fr.sh[0]) * KA, sp.y - (h2[1] - fr.sh[1]) * KA, hz);
    const sg = key === 'n' ? 1 : -1;
    limb(R, B[side + 'Arm'], B[side + 'ForeArm'], B[side + 'Hand'], tgt, sp.clone().add(new THREE.Vector3(-f * 0.5, -0.7, sg * 0.45)), R.L.ua, R.L.fa);
    out[key] = wp(B[side + 'Hand']);
  }
  model.updateMatrixWorld(true);
  // bobblehead
  const neck = wp(B.Neck), up = wp(B.Head).sub(neck).normalize();
  R.hist.push(V(neck.x, neck.y)); if (R.hist.length > 3) R.hist.shift();
  if (R.hist.length === 3) {
    const acc = R.hist[2].clone().sub(R.hist[1].clone().multiplyScalar(2)).add(R.hist[0]);
    R.bobV.multiplyScalar(0.82).sub(R.bob.clone().multiplyScalar(0.2)).sub(acc.multiplyScalar(30));
    R.bob.add(R.bobV.clone().multiplyScalar(0.033)); R.bob.clampLength(0, 0.1);
  }
  out.headPos = neck.clone().add(up.multiplyScalar(0.3)).add(new THREE.Vector3(R.bob.x, R.bob.y, 0.05));
  out.sh = wp(B[near + 'Arm']);
  return out;
}

