// 3D "How to Build" test: Kobe, step 1 (the fadeaway). Rendered frame by frame from Python via renderAt(t).
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const W = 1080, H = 1920;
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1);
renderer.setSize(W, H);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.05;
renderer.outputColorSpace = THREE.SRGBColorSpace;
document.body.prepend(renderer.domElement);

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x05070d);
scene.fog = new THREE.Fog(0x05070d, 11, 26);
const camera = new THREE.PerspectiveCamera(40, W / H, 0.05, 80);

// ---------------------------------------------------------------- lights
scene.add(new THREE.HemisphereLight(0x8fb4ff, 0x1a1208, 0.55));
const key = new THREE.SpotLight(0xffe7c4, 90, 22, Math.PI / 5, 0.5, 1.4);
key.position.set(0.5, 9, 3.5); key.target.position.set(1.2, 0, 0);
key.castShadow = true; key.shadow.mapSize.set(1024, 1024); key.shadow.bias = -0.0004;
scene.add(key, key.target);
const rim = new THREE.SpotLight(0x7fc8ff, 60, 20, Math.PI / 4, 0.6, 1.4);
rim.position.set(-3, 6, -5); rim.target.position.set(0, 1, 0);
scene.add(rim, rim.target);
const hoopLight = new THREE.SpotLight(0xfff2dc, 50, 14, Math.PI / 6, 0.5, 1.4);
hoopLight.position.set(3.5, 8, 2); hoopLight.target.position.set(4.2, 3, 0);
scene.add(hoopLight, hoopLight.target);

// ---------------------------------------------------------------- court (procedural hardwood + lines)
const HOOP = new THREE.Vector3(4.2, 3.05, 0);
function courtTexture(paint) {
  const S = 2048, c = document.createElement('canvas'); c.width = c.height = S;
  const g = c.getContext('2d');
  const X0 = -5.5, Z0 = -7.5, SPAN = 15, px = (x) => (x - X0) / SPAN * S, pz = (z) => (z - Z0) / SPAN * S;
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const pw = 0.075 / SPAN * S;
  for (let y = 0; y < S; y += pw) {                         // planks run along x
    let x = -rnd() * 300;
    while (x < S) {
      const len = 250 + rnd() * 500, tone = 150 + rnd() * 30;
      g.fillStyle = `rgb(${tone + 30},${tone - 25},${tone - 75})`;
      g.fillRect(x, y, len, pw);
      g.fillStyle = 'rgba(60,35,15,0.55)'; g.fillRect(x, y, 2, pw);
      x += len;
    }
    g.fillStyle = 'rgba(70,40,18,0.5)'; g.fillRect(0, y, S, 1.5);
  }
  const lw = 0.05 / SPAN * S;
  g.lineWidth = lw; g.strokeStyle = '#f4efe6';
  const hx = px(HOOP.x), hz = pz(0);
  g.fillStyle = paint;                                      // lane paint (team colour)
  g.fillRect(px(HOOP.x + 1.575 - 5.8), pz(-2.45), 5.8 / SPAN * S, 4.9 / SPAN * S);
  g.strokeRect(px(HOOP.x + 1.575 - 5.8), pz(-2.45), (5.8) / SPAN * S, 4.9 / SPAN * S);
  g.beginPath(); g.arc(px(HOOP.x + 1.575 - 5.8), hz, 1.8 / SPAN * S, 0, Math.PI * 2); g.stroke();
  const a = Math.asin(6.6 / 7.24);
  g.beginPath(); g.arc(hx, hz, 7.24 / SPAN * S, Math.PI - a, Math.PI + a); g.stroke();
  g.beginPath(); g.moveTo(px(HOOP.x + 1.575), pz(-6.6)); g.lineTo(px(HOOP.x - Math.cos(a) * 7.24), pz(-6.6)); g.stroke();
  g.beginPath(); g.moveTo(px(HOOP.x + 1.575), pz(6.6)); g.lineTo(px(HOOP.x - Math.cos(a) * 7.24), pz(6.6)); g.stroke();
  g.beginPath(); g.arc(hx, hz, 1.25 / SPAN * S, Math.PI / 2, Math.PI * 1.5); g.stroke();
  g.beginPath(); g.moveTo(px(HOOP.x + 1.575), 0); g.lineTo(px(HOOP.x + 1.575), S); g.stroke();   // baseline
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  return tex;
}
function addFloor(paint) {
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(15, 15),
    new THREE.MeshStandardMaterial({ map: courtTexture(paint), roughness: 0.32, metalness: 0.05 }));
  floor.rotation.x = -Math.PI / 2; floor.position.set(2, 0, 0); floor.receiveShadow = true;
  scene.add(floor);
}

// crowd: dim rows of figures behind the court, fading into the dark
const crowd = new THREE.Group();
{
  const geo = new THREE.SphereGeometry(0.16, 8, 6), body = new THREE.BoxGeometry(0.4, 0.5, 0.3);
  let seed = 3; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let r = 0; r < 6; r++) for (let i = 0; i < 46; i++) {
    const v = 0.06 + rnd() * 0.06;
    const m = new THREE.MeshStandardMaterial({ color: new THREE.Color(v, v, v * 1.3), roughness: 1 });
    const x = -8 + i * 0.42 + rnd() * 0.15, y = 0.6 + r * 0.55, z = -8.5 - r * 0.7;
    const h = new THREE.Mesh(geo, m); h.position.set(x, y + 0.45, z);
    const b = new THREE.Mesh(body, m); b.position.set(x, y, z);
    crowd.add(h, b);
  }
}
scene.add(crowd);

// ---------------------------------------------------------------- hoop
const hoop = new THREE.Group();
{
  const steel = new THREE.MeshStandardMaterial({ color: 0x8b93a6, roughness: 0.35, metalness: 0.7 });
  const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.12, 3.5, 16), steel);
  pole.position.set(HOOP.x + 2.0, 1.75, 0); pole.castShadow = true;
  const arm = new THREE.Mesh(new THREE.BoxGeometry(1.5, 0.12, 0.12), steel); arm.position.set(HOOP.x + 1.25, 3.4, 0);
  const glass = new THREE.Mesh(new THREE.BoxGeometry(0.04, 1.07, 1.83),
    new THREE.MeshPhysicalMaterial({ color: 0xdfe9ff, transparent: true, opacity: 0.28, roughness: 0.05, transmission: 0.3 }));
  glass.position.set(HOOP.x + 0.38, 3.4, 0);
  const frame = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(0.05, 1.07, 1.83)),
    new THREE.LineBasicMaterial({ color: 0xffffff }));
  frame.position.copy(glass.position);
  const box = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(0.05, 0.45, 0.59)),
    new THREE.LineBasicMaterial({ color: 0xffffff }));
  box.position.set(HOOP.x + 0.36, 3.23, 0);
  const pad = new THREE.Mesh(new THREE.BoxGeometry(0.6, 1.0, 0.6), new THREE.MeshStandardMaterial({ color: 0x3a2370 }));
  pad.position.set(HOOP.x + 2.0, 0.5, 0);
  hoop.add(pole, arm, glass, frame, box, pad);
}
const rimMesh = new THREE.Mesh(new THREE.TorusGeometry(0.23, 0.014, 10, 40),
  new THREE.MeshStandardMaterial({ color: 0xff5a1a, roughness: 0.4, metalness: 0.5, emissive: 0x3a0e00 }));
rimMesh.rotation.x = Math.PI / 2; rimMesh.position.copy(HOOP);
hoop.add(rimMesh);
const NETN = 14;
const netGeo = new THREE.BufferGeometry();
const netPos = new Float32Array(NETN * 3 * 2 * 3);
netGeo.setAttribute('position', new THREE.BufferAttribute(netPos, 3));
const net = new THREE.LineSegments(netGeo, new THREE.LineBasicMaterial({ color: 0xf2f4f8 }));
hoop.add(net);
function updateNet(wig) {
  let k = 0;
  const top = (i) => [HOOP.x + 0.23 * Math.cos(i / NETN * Math.PI * 2), HOOP.y, 0.23 * Math.sin(i / NETN * Math.PI * 2)];
  const mid = (i) => { const a = i / NETN * Math.PI * 2 + 0.2; return [HOOP.x + 0.19 * Math.cos(a) + Math.sin(wig * 9 + i) * 0.03 * wig, HOOP.y - 0.24 - 0.04 * wig, 0.19 * Math.sin(a)]; };
  const bot = (i) => { const a = i / NETN * Math.PI * 2; return [HOOP.x + 0.14 * Math.cos(a) + Math.sin(wig * 7 + i) * 0.05 * wig, HOOP.y - 0.45 - 0.06 * wig, 0.14 * Math.sin(a)]; };
  for (let i = 0; i < NETN; i++) {
    for (const [p, q] of [[top(i), mid(i)], [top(i + 1), mid(i)], [mid(i), bot(i)], [mid(i), bot(i + 1)], [mid(i), mid(i + 1)], [bot(i), bot(i + 1)]]) {
      if (k + 6 > netPos.length) break;
      netPos.set(p, k); netPos.set(q, k + 3); k += 6;
    }
  }
  netGeo.attributes.position.needsUpdate = true;
}
scene.add(hoop);


// ================================================================ "Can the Kings beat a dying ant?" (3D comedy beats)
const Q = new URLSearchParams(location.search);
const BEAT = Q.get('beat') || 'intro', DUR = parseFloat(Q.get('dur') || '9'), REC = Q.get('rec') || '';
const C = { G: 1250, FY: 1238, PY: 1012, RIM: [820, 470] };
const KX = 0.0075, KY = 0.0039, KA = 0.0032, KL = 0.0041;
const Xw = (x) => HOOP.x + (x - C.RIM[0]) * KX;
const Pw = (xm) => C.RIM[0] + (xm - HOOP.x) / KX;          // metres -> px
const V = (x, y) => new THREE.Vector2(x, y);
const smooth = (k) => { k = Math.min(1, Math.max(0, k)); return k * k * (3 - 2 * k); };
const lerp = (a, b, k) => a + (b - a) * k;
addFloor('rgba(90,45,129,0.92)');                           // Kings purple lane
scene.fog = new THREE.Fog(0x05070d, 13, 30);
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
  const B = {}; model.traverse((o) => { if (o.isBone && !(o.parent && o.parent.name === o.name)) B[o.name.replace('mixamorig', '')] = o; });  // skip Y Bot's zero-offset twin bones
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



// ---------------------------------------------------------------- the ant (procedural, cartoon)
const ant = new THREE.Group();
{
  const shell = new THREE.MeshStandardMaterial({ color: 0x2a1a12, roughness: 0.35, metalness: 0.2 });
  const leg = new THREE.MeshStandardMaterial({ color: 0x1c120c, roughness: 0.5 });
  const abd = new THREE.Mesh(new THREE.SphereGeometry(0.2, 24, 18), shell); abd.scale.set(1.35, 0.9, 1); abd.position.set(-0.32, 0, 0);
  const tho = new THREE.Mesh(new THREE.SphereGeometry(0.12, 20, 16), shell); tho.scale.set(1.3, 0.85, 0.9);
  const hd = new THREE.Mesh(new THREE.SphereGeometry(0.13, 20, 16), shell); hd.position.set(0.24, 0.04, 0);
  ant.add(abd, tho, hd);
  // big cartoon eyes (dizzy X's drawn on a canvas)
  const ec = document.createElement('canvas'); ec.width = ec.height = 128; const eg = ec.getContext('2d');
  eg.fillStyle = '#fff'; eg.beginPath(); eg.arc(64, 64, 58, 0, Math.PI * 2); eg.fill();
  eg.strokeStyle = '#111'; eg.lineWidth = 14; eg.beginPath(); eg.moveTo(34, 34); eg.lineTo(94, 94); eg.moveTo(94, 34); eg.lineTo(34, 94); eg.stroke();
  const eyeTex = new THREE.CanvasTexture(ec);
  const oc = document.createElement('canvas'); oc.width = oc.height = 128; const og = oc.getContext('2d');
  og.fillStyle = '#fff'; og.beginPath(); og.arc(64, 64, 58, 0, Math.PI * 2); og.fill();
  og.fillStyle = '#111'; og.beginPath(); og.arc(74, 60, 24, 0, Math.PI * 2); og.fill();
  const openTex = new THREE.CanvasTexture(oc);
  ant.userData.eyes = [];
  for (const z of [0.07, -0.07]) {
    const e = new THREE.Mesh(new THREE.CircleGeometry(0.05, 24), new THREE.MeshBasicMaterial({ map: eyeTex }));
    e.position.set(0.33, 0.08, z * 1.2); e.rotation.y = Math.PI / 2 + (z > 0 ? 0.5 : -0.5); hd.parent.add(e); ant.userData.eyes.push(e);
  }
  ant.userData.eyeTex = { x: eyeTex, open: openTex };
  // bandage on the abdomen
  const band = new THREE.Mesh(new THREE.TorusGeometry(0.205, 0.035, 8, 32), new THREE.MeshStandardMaterial({ color: 0xf4efe6 }));
  band.position.copy(abd.position); band.rotation.y = Math.PI / 2; band.scale.set(1, 0.9, 1.35); ant.add(band);
  // antennae
  for (const z of [0.06, -0.06]) {
    const a = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.28, 6), leg);
    a.position.set(0.36, 0.17, z); a.rotation.set(z * 4, 0, -0.7); ant.add(a);
  }
  // six legs, two segments each (animated)
  ant.userData.legs = [];
  for (let i = 0; i < 6; i++) {
    const side = i < 3 ? 1 : -1, slot = i % 3;
    const hip = new THREE.Group(); hip.position.set(0.08 - slot * 0.09, -0.02, 0.08 * side);
    const up = new THREE.Mesh(new THREE.CylinderGeometry(0.014, 0.012, 0.2, 6), leg); up.position.y = -0.1;
    const knee = new THREE.Group(); knee.position.y = -0.2;
    const low = new THREE.Mesh(new THREE.CylinderGeometry(0.011, 0.006, 0.22, 6), leg); low.position.y = -0.11;
    knee.add(low); up.add(knee); hip.add(up);
    hip.rotation.set(side * 1.0, 0, (slot - 1) * 0.5);
    knee.rotation.x = -side * 0.9;
    ant.add(hip); ant.userData.legs.push({ hip, knee, side, slot });
  }
  ant.traverse((o) => { if (o.isMesh) o.castShadow = true; });
}
scene.add(ant);
const ANTX = 2.3;
function poseAnt(t, mode) {
  // mode: dying (on its back, legs twitching), flick (one leg kicks), standing (wobbly), party
  const L = ant.userData.legs;
  let flipK = 0;
  if (mode.flip != null) flipK = smooth((t - mode.flip) / 0.6);
  const jumpY = mode.flip != null ? Math.max(0, Math.sin(Math.min(1, Math.max(0, (t - mode.flip) / 0.6)) * Math.PI)) * 0.5 : 0;
  ant.position.set(ANTX, 0.2 + jumpY, 0.15);
  ant.rotation.set(Math.PI * (1 - flipK), 0, 0);
  ant.rotation.y = mode.facing || 0;
  for (const { hip, knee, side, slot } of L) {
    const twitch = Math.sin(t * (9 + slot * 3) + slot) * 0.25 * (mode.weak ?? 1);
    hip.rotation.x = side * (1.0 + twitch * (1 - flipK)) + (mode.party ? Math.sin(t * 14 + slot) * 0.5 : 0);
    knee.rotation.x = -side * (0.9 + 0.3 * Math.sin(t * 7 + slot));
  }
  if (mode.kick != null) {                                    // the flick: front leg winds up then snaps
    const k = (t - mode.kick) / 0.25, l = L[0];
    if (k > -1 && k < 1.5) l.hip.rotation.z = k < 0 ? 0.8 * (1 + k) * 0 + -0.9 * smooth(k + 1) : -0.9 + 2.4 * smooth(k);
  }
  const alive = flipK > 0.5;
  for (const e of ant.userData.eyes) { e.material.map = alive ? ant.userData.eyeTex.open : ant.userData.eyeTex.x; }
}

// ---------------------------------------------------------------- the Kings (generic, faceless purple players)
const PURPLE = 0x5a2d81, SILVER = 0x63727a;
const kings = [];
for (let i = 0; i < 3; i++) kings.push(await makeRig([0xe7e9ef, SILVER, 0xe7e9ef, PURPLE, 0xe7e9ef], false));
function kingsDisc() {
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d');
  g.fillStyle = '#5a2d81'; g.beginPath(); g.arc(128, 128, 112, 0, Math.PI * 2); g.fill();
  g.lineWidth = 12; g.strokeStyle = '#c4ced4'; g.stroke();
  g.fillStyle = '#e8ecf0'; g.font = 'bold 84px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('SAC', 128, 134);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
const kTex = kingsDisc();
const kHeads = kings.map(() => discMesh(kTex, 0.58));

// 2D frame builder in the same px space the rig expects (x right, y down, FY = floor)
function frame(px, py, lean, f, hn, hf, fn, ff) {
  const a = THREE.MathUtils.degToRad(lean) * f;
  const sh = [px + Math.sin(a) * 175, py - Math.cos(a) * 175];
  const rel = (o) => [sh[0] + o[0] * f, sh[1] + o[1]];
  return { p: [px, py], lean, f, sh, hn: rel(hn), hf: rel(hf), fn, ff };
}
const REST_N = [24, 168], REST_F = [-12, 170];
function standing(px, f, t, opts = {}) {
  const bob = Math.sin(t * 2.2 + px) * 4;
  const py = C.PY + 14 + bob + (opts.crouch || 0);
  return frame(px, py, (opts.lean ?? 6), f, opts.hn || REST_N, opts.hf || REST_F, [px + 34 * f, C.FY], [px - 26 * f, C.FY]);
}
function lying(px, f) {                                          // collapsed on the floor, face-up
  return { p: [px, C.G - 60], lean: -82, f, sh: [px - 175 * f, C.G - 50], hn: [px - 300 * f, C.G - 20], hf: [px - 260 * f, C.G - 10],
           fn: [px + 210 * f, C.FY], ff: [px + 230 * f, C.FY] };
}
function running(x0, x1, t0, t1, t, f) {                          // simple run: pelvis moves, feet alternate
  const k = smooth((t - t0) / (t1 - t0)), px = lerp(x0, x1, k);
  const ph = (t - t0) * 7;
  const step = (o) => { const s = Math.sin(ph * Math.PI + o); return [px + (34 + s * 70) * f, C.FY - Math.max(0, Math.cos(ph * Math.PI + o)) * 45]; };
  return frame(px, C.PY + 20 + Math.abs(Math.sin(ph * Math.PI)) * 8, 16, f, [50, 120], [-40, 140], step(0), step(Math.PI));
}

// ---------------------------------------------------------------- the beats
const ballM = new THREE.Mesh(new THREE.SphereGeometry(0.12, 32, 24), (() => {
  const c = document.createElement('canvas'); c.width = 512; c.height = 256; const g = c.getContext('2d');
  g.fillStyle = '#e2701f'; g.fillRect(0, 0, 512, 256); g.strokeStyle = '#2a1206'; g.lineWidth = 7;
  g.beginPath(); g.moveTo(0, 128); g.lineTo(512, 128); g.stroke();
  for (const x of [128, 384]) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 256); g.stroke(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  return new THREE.MeshStandardMaterial({ map: t, roughness: 0.6 });
})());
ballM.castShadow = true; scene.add(ballM);
const GV = 9.8;
function arc(p0, p1, t0, T, t) { const s = Math.min(T, Math.max(0, t - t0)), vx = (p1.x - p0.x) / T, vy = (p1.y - p0.y + 0.5 * GV * T * T) / T;
  return V(p0.x + vx * s, p0.y + vy * s - 0.5 * GV * s * s); }
const RIMV = V(HOOP.x, HOOP.y + 0.1);
const ui = { score: document.getElementById('score'), kick: document.getElementById('kicker'), big: document.getElementById('big'),
  sub: document.getElementById('sub') };
const events = [];
const ev = (t, sfx, g = 0) => events.push({ t: +t.toFixed(3), sfx, gain_db: g });
const B = {};                                                    // per-beat timing
if (BEAT === 'intro') {
  ev(0.2, 'crowd', -12); ev(DUR * 0.55, 'scratch', -4); ev(DUR * 0.7, 'ooh', -4);
} else if (BEAT === 'play') {
  B.drive0 = 0.6; B.jump = DUR * 0.32; B.clank = B.jump + 0.45; B.land = B.clank + 0.75; B.kick = B.land + 0.55; B.swish = B.kick + 1.25;
  ev(B.jump - 0.3, 'squeak', -4); ev(B.clank, 'rim', 0); ev(B.clank + 0.05, 'ooh', -4); ev(B.land, 'bounce', -2); ev(B.land + 0.25, 'bounce', -8);
  ev(B.kick, 'pop', 0); ev(B.kick, 'whoosh', -4); ev(B.swish, 'swish', 3); ev(B.swish + 0.05, 'airhorn', -6); ev(B.swish + 0.1, 'crowd', 0);
} else {
  B.shot = DUR * 0.18; B.air = B.shot + 0.95; B.buzz = B.air + 0.6; B.fall = B.buzz + 0.25; B.flip = B.buzz + 0.9;
  ev(B.shot, 'whoosh', -6); ev(B.air, 'bounce', -4); ev(B.air + 0.05, 'scratch', -2); ev(B.buzz, 'airhorn', 0);
  ev(B.fall + 0.35, 'thud', 0); ev(B.fall + 0.45, 'thud', -3); ev(B.flip, 'boom', -2); ev(B.flip + 0.1, 'crowd', 0);
}
window.events = events;

window.renderAt = (t) => {
  let scoreA = 0;
  const K = [];
  let ball = null, camT, camTh, camR, camH = 0.3;
  if (BEAT === 'intro') {
    poseAnt(t, { weak: 1 - t / DUR * 0.5 });
    K.push(standing(Pw(0.9), 1, t, { hn: t > DUR * 0.45 ? [60, -100] : REST_N, hf: t > DUR * 0.45 ? [-50, -100] : REST_F }));
    K.push(standing(Pw(-0.1), 1, t + 1, { lean: -4 }));
    K.push(standing(Pw(3.6), -1, t + 2, { hn: [30, 20], hf: [-20, 30] }));
    ball = V(Pw(-0.1) === 0 ? 0 : Xw(Pw(-0.1)) + 0.4, 0.12 + Math.abs(Math.cos(t * 4.5)) * 0.8);
    // camera: start nose-to-nose with the ant, pull back to reveal the Kings
    const k = smooth(t / (DUR * 0.6));
    camT = new THREE.Vector3(lerp(ANTX, 1.6, k), lerp(0.25, 1.1, k), 0);
    camTh = lerp(0.15, -0.6, k) + 0.05 * Math.sin(t * 0.5); camR = lerp(1.6, 7.5, k); camH = lerp(0.15, 0.6, k);
    ui.kick.textContent = t < DUR * 0.5 ? 'THE ANT · ON LIFE SUPPORT' : (REC ? `THE KINGS · ${REC}` : 'THE KINGS');
  } else if (BEAT === 'play') {
    poseAnt(t, { weak: 0.6, kick: B.kick });
    // king #1 drives and tries to dunk
    let k1;
    if (t < B.jump) k1 = running(Pw(-1.8), Pw(3.3), B.drive0, B.jump, t, 1);
    else {
      const u = Math.min(1, (t - B.jump) / 0.75), py = C.PY - 6 - Math.sin(u * Math.PI) * 230;
      k1 = frame(Pw(3.3) + u * 60, py, 4, 1, [60, -175], [30, -150], [Pw(3.3) + 60, C.FY - Math.sin(u * Math.PI) * 200], [Pw(3.3) + 10, C.FY - Math.sin(u * Math.PI) * 200]);
    }
    K.push(k1);
    K.push(standing(Pw(0.6), 1, t, { lean: 10, hn: t > B.swish ? [10, -40] : REST_N }));
    K.push(standing(Pw(5.4), -1, t + 2));
    if (t < B.jump + 0.35) { const h = k1.hn; ball = t < B.jump ? V(Xw(k1.p[0]) + 0.45, 0.12 + Math.abs(Math.cos((t - B.drive0) * 7)) * 0.85) : V(Xw(h[0]), (C.G - h[1]) * KY + 0.1); }
    else if (t < B.clank) ball = V(lerp(Xw(Pw(3.6)), HOOP.x - 0.2, (t - B.jump - 0.35) / 0.1), HOOP.y + 0.05);
    else if (t < B.land) ball = arc(V(HOOP.x - 0.22, HOOP.y + 0.05), V(ANTX + 0.1, 0.12), B.clank, B.land - B.clank, t);
    else if (t < B.kick) { const s = t - B.land; ball = V(ANTX + 0.1 + s * 0.1, 0.12 + Math.abs(Math.sin(s * 9)) * 0.25 * Math.exp(-s * 4)); }
    else if (t < B.swish) ball = arc(V(ANTX + 0.15, 0.2), RIMV, B.kick, B.swish - B.kick, t);
    else { const s = t - B.swish; ball = V(HOOP.x - s * 0.3, Math.max(0.12, HOOP.y - 0.45 - 4.9 * s * s)); }
    scoreA = t >= B.swish ? 2 : 0;
    // camera: follow the drive, then the miss, then the ant, then ride the ball to the rim
    const toAnt = smooth((t - B.clank) / 0.6), toRim = smooth((t - B.kick - 0.2) / 0.7);
    const drive = new THREE.Vector3(Xw(k1.p[0]) + 0.8, 1.5, 0);
    camT = drive.clone().lerp(new THREE.Vector3(ANTX + 0.2, 0.5, 0), toAnt).lerp(new THREE.Vector3(3.6, 2.6, 0), toRim);
    camTh = lerp(-0.5, -0.15, toAnt) + lerp(0, -0.9, toRim); camR = lerp(lerp(6.0, 2.6, toAnt), 5.0, toRim); camH = lerp(0.3, 0.2, toAnt);
    ui.kick.textContent = t < B.kick ? 'KINGS BALL' : 'THE ANT HAS THE BALL';
  } else {
    poseAnt(t, { weak: 0.4, flip: B.flip, party: t > B.flip + 0.6, facing: 0 });
    const shooter = Pw(0.0);
    let k2;
    if (t < B.fall) {
      const u = Math.min(1, Math.max(0, (t - B.shot + 0.25) / 0.6)), lift = Math.sin(u * Math.PI) * 110;
      k2 = frame(shooter, C.PY - lift, 2, 1, [40, -170], [25, -120], [shooter + 34, C.FY - lift * 0.9], [shooter - 26, C.FY - lift * 0.9]);
    } else k2 = lying(shooter, 1);
    K.push(k2);
    K.push(t < B.fall + 0.1 ? standing(Pw(1.2), 1, t, { lean: 20 }) : lying(Pw(1.2), -1));
    K.push(t < B.fall + 0.2 ? standing(Pw(5.2), -1, t + 2) : lying(Pw(5.2), 1));
    if (t < B.shot) ball = V(Xw(shooter) + 0.25, 2.1);
    else if (t < B.air) ball = arc(V(Xw(shooter) + 0.3, 2.3), V(HOOP.x - 1.1, 0.12), B.shot, B.air - B.shot, t);   // AIRBALL
    else { const s = t - B.air; ball = V(HOOP.x - 1.1 + s * 0.4, 0.12 + Math.abs(Math.sin(s * 8)) * 0.4 * Math.exp(-s * 3)); }
    scoreA = 2;
    const toAnt = smooth((t - B.buzz) / 0.8);
    camT = new THREE.Vector3(lerp(1.4, ANTX, toAnt), lerp(1.4, 0.45, toAnt), 0);
    camTh = lerp(-0.7, 0.2, toAnt) + 0.15 * Math.sin(t * 0.6); camR = lerp(6.5, 2.4, toAnt); camH = lerp(0.4, 0.25, toAnt);
    ui.kick.textContent = t < B.buzz ? '4TH QUARTER · 0.4 LEFT' : 'FINAL';
    ui.big.textContent = t > B.buzz ? (t > B.flip ? 'THE ANT WINS' : 'BUZZER') : '';
    ui.big.style.opacity = t > B.buzz ? 1 : 0;
  }
  // pose the Kings
  K.forEach((fr, i) => { const o = poseRig(kings[i], fr); kHeads[i].position.copy(o.headPos); });
  if (ball) { ballM.position.set(ball.x, Math.max(0.12, ball.y), 0.05); ballM.rotation.z = -t * 8; }
  ui.score.innerHTML = `KINGS <b>0</b> &nbsp;·&nbsp; ANT <b>${scoreA}</b>`;
  camera.position.set(camT.x + Math.sin(camTh) * camR, camT.y + camH, Math.cos(camTh) * camR);
  camera.lookAt(camT);
  for (const h of kHeads) h.quaternion.copy(camera.quaternion);
  updateNet(BEAT === 'play' && t > B.swish ? Math.exp(-(t - B.swish) * 4) : BEAT === 'play' && t > B.clank && t < B.clank + 1 ? 0.6 * Math.exp(-(t - B.clank) * 5) : 0);
  renderer.render(scene, camera);
};
window.ready = Promise.resolve(true);
