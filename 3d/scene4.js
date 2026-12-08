// 3D "How to Build" test: Kobe, step 1 (the fadeaway). Rendered frame by frame from Python via renderAt(t).
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { FBXLoader } from 'three/addons/loaders/FBXLoader.js';
import { makeRetargeter } from './retarget.js';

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
function courtTexture() {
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
  g.fillStyle = 'rgba(85,37,131,0.9)';                     // lane paint (Lakers purple)
  g.fillRect(px(HOOP.x + 1.575 - 5.8), pz(-2.45), 5.8 / SPAN * S, 4.9 / SPAN * S);
  g.strokeRect(px(HOOP.x + 1.575 - 5.8), pz(-2.45), (5.8) / SPAN * S, 4.9 / SPAN * S);
  g.beginPath(); g.arc(px(HOOP.x + 1.575 - 5.8), hz, 1.8 / SPAN * S, 0, Math.PI * 2); g.stroke();
  const a = Math.asin(6.6 / 7.24);
  g.beginPath(); g.arc(hx, hz, 7.24 / SPAN * S, Math.PI - a, Math.PI + a); g.stroke();
  g.beginPath(); g.moveTo(px(HOOP.x + 1.575), pz(-6.6)); g.lineTo(px(HOOP.x - Math.cos(a) * 7.24), pz(-6.6)); g.stroke();
  g.beginPath(); g.moveTo(px(HOOP.x + 1.575), pz(6.6)); g.lineTo(px(HOOP.x - Math.cos(a) * 7.24), pz(6.6)); g.stroke();
  g.beginPath(); g.arc(hx, hz, 1.25 / SPAN * S, Math.PI / 2, Math.PI * 1.5); g.stroke();
  g.beginPath(); g.moveTo(px(HOOP.x + 1.575), 0); g.lineTo(px(HOOP.x + 1.575), S); g.stroke();   // baseline
  g.font = `bold ${0.9 / SPAN * S}px sans-serif`; g.fillStyle = 'rgba(253,185,39,0.85)';
  g.save(); g.translate(px(-1.8), pz(0)); g.rotate(-Math.PI / 2); g.textAlign = 'center'; g.fillText('24', 0, 30); g.restore();
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  return tex;
}
const floor = new THREE.Mesh(new THREE.PlaneGeometry(15, 15),
  new THREE.MeshStandardMaterial({ map: courtTexture(), roughness: 0.32, metalness: 0.05 }));
floor.rotation.x = -Math.PI / 2; floor.position.set(2, 0, 0); floor.receiveShadow = true;
scene.add(floor);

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


// bobblehead photo disc (hologram until the head is installed)
const loader = new THREE.TextureLoader();
const faceTex = loader.load('face_disc.png'), holoTex = loader.load('face_holo.png');
faceTex.colorSpace = holoTex.colorSpace = THREE.SRGBColorSpace;
const headMat = new THREE.MeshBasicMaterial({ map: holoTex, transparent: true, depthWrite: false });
const head = new THREE.Mesh(new THREE.PlaneGeometry(0.72, 0.72), headMat);
head.renderOrder = 2;
scene.add(head);

// ---------------------------------------------------------------- rigged body (Mixamo X Bot) + build shader
const PART = { arms: 0, thighs: 1, shins: 2, torso: 3, head: 4 };
function boneGroup(name) {
  const n = name.replace('mixamorig', '');
  if (/Neck|Head|Eye/.test(n)) return PART.head;
  if (/Arm|Hand/.test(n)) return PART.arms;            // LeftArm, RightForeArm, fingers...
  if (/UpLeg/.test(n)) return PART.thighs;
  if (/Leg|Foot|Toe/.test(n)) return PART.shins;
  return PART.torso;                                   // Hips, Spine*, Shoulder (clavicles)
}
// per-part state, set every frame: solid (0/1), and a dissolve-in progress for the part being installed
const U = {
  uSolid: { value: [0, 0, 0, 0, 0] },
  uReveal: { value: 0 }, uRevealPart: { value: -1 },
  uColors: { value: [new THREE.Color(0xeef0f6), new THREE.Color(0xfdb927), new THREE.Color(0xeef0f6),
                     new THREE.Color(0x552583), new THREE.Color(0xeef0f6)] },
  uTime: { value: 0 },
};
function patch(mat, ghost) {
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

const rig = { ready: false };
new GLTFLoader().load('models/Xbot.glb', (g) => {
  const model = g.scene;
  model.rotation.y = Math.PI / 2;                       // face +x (toward the hoop)
  const meshes = [];
  model.traverse((o) => { if (o.isSkinnedMesh) meshes.push(o); });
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
    m.material = patch(new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: isJoint ? 0.3 : 0.45, metalness: isJoint ? 0.5 : 0.08 }), false);
    m.castShadow = true;
    const ghost = new THREE.SkinnedMesh(geo, patch(new THREE.MeshBasicMaterial({ wireframe: true, transparent: true, depthWrite: false }), true));
    ghost.bind(m.skeleton, m.bindMatrix);
    m.parent.add(ghost);
    m.frustumCulled = ghost.frustumCulled = false;
  }
  scene.add(model);
  const B = {};
  model.traverse((o) => { if (o.isBone) B[o.name.replace('mixamorig', '')] = o; });
  B.Head.scale.setScalar(0.001);                       // the photo disc is the head
  model.updateMatrixWorld(true);
  const wp = (b) => b.getWorldPosition(new THREE.Vector3());
  const len = (a, b) => wp(B[a]).distanceTo(wp(B[b]));
  Object.assign(rig, {
    model, B, wp, ready: true,
    hips0: wp(B.Hips).sub(model.position),
    L: { th: len('RightUpLeg', 'RightLeg'), sh: len('RightLeg', 'RightFoot'),
         ua: len('RightArm', 'RightForeArm'), fa: len('RightForeArm', 'RightHand') },
    rest: {}, ankleY: wp(B.RightFoot).y,
  });
  for (const k in B) rig.rest[k] = B[k].quaternion.clone();
  rig.restHips = B.Hips.position.clone();
  const hy = wp(B.Hips).y;
  rig.mocap = {};
  Promise.all(['Dribble', 'Joyful_Jump', 'Victory'].map((n) => new FBXLoader().loadAsync('anims/' + n + '.fbx').then((fbx) => {
    const mx = new THREE.AnimationMixer(fbx), act = mx.clipAction(fbx.animations[0]);
    act.play(); act.paused = true;
    rig.mocap[n] = { fbx, mx, act, rt: null, dur: fbx.animations[0].duration };
  }))).then(() => {
    // retargeters are built against the destination at REST (model placed at origin, rest pose)
    for (const n in rig.mocap) rig.mocap[n].rt = makeRetargeter(rig.mocap[n].fbx, model, hy);
    rig.mocapReady = true;
  });
});

const _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion();
function aim(bone, child, target) {                    // rotate bone (in world space) so child lands on target
  bone.updateMatrixWorld(true);
  const bp = bone.getWorldPosition(new THREE.Vector3()), cp = child.getWorldPosition(new THREE.Vector3());
  const d0 = cp.sub(bp).normalize(), d1 = target.clone().sub(bp).normalize();
  _q.setFromUnitVectors(d0, d1);
  bone.getWorldQuaternion(_q2);
  const parentQ = bone.parent.getWorldQuaternion(new THREE.Quaternion());
  bone.quaternion.copy(parentQ.invert().multiply(_q.multiply(_q2)));
  bone.updateMatrixWorld(true);
}
function ik3(a, t, l1, l2, pole) {                     // two-bone IK with a pole vector -> joint position
  const at = t.clone().sub(a), d = Math.min(l1 + l2 - 1e-3, Math.max(1e-3, at.length()));
  const dir = at.clone().normalize();
  const pv = pole.clone().sub(a); pv.sub(dir.clone().multiplyScalar(pv.dot(dir))).normalize();
  const cosA = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), A = Math.acos(Math.min(1, Math.max(-1, cosA)));
  return a.clone().add(dir.multiplyScalar(Math.cos(A) * l1)).add(pv.multiplyScalar(Math.sin(A) * l1));
}
function solveLimb(up, mid, end, target, pole, l1, l2) {
  const a = rig.wp(up), j = ik3(a, target, l1, l2, pole);
  aim(up, mid, j);
  aim(mid, end, target);
}
// ball
const ballTex = (() => {
  const c = document.createElement('canvas'); c.width = 512; c.height = 256; const g = c.getContext('2d');
  g.fillStyle = '#e2701f'; g.fillRect(0, 0, 512, 256);
  for (let i = 0; i < 6000; i++) { g.fillStyle = `rgba(80,30,5,${Math.random() * 0.15})`; g.fillRect(Math.random() * 512, Math.random() * 256, 2, 2); }
  g.strokeStyle = '#2a1206'; g.lineWidth = 7;
  g.beginPath(); g.moveTo(0, 128); g.lineTo(512, 128); g.stroke();
  for (const x of [128, 384]) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 256); g.stroke(); }
  g.beginPath(); g.ellipse(0, 128, 90, 128, 0, -Math.PI / 2, Math.PI / 2); g.stroke();
  g.beginPath(); g.ellipse(512, 128, 90, 128, 0, Math.PI / 2, Math.PI * 1.5); g.stroke();
  g.beginPath(); g.ellipse(256, 128, 90, 128, 0, 0, Math.PI * 2); g.stroke();
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
})();
const ball = new THREE.Mesh(new THREE.SphereGeometry(0.12, 32, 24), new THREE.MeshStandardMaterial({ map: ballTex, roughness: 0.65 }));
ball.castShadow = true; scene.add(ball);

// sparks for the snap
const SPARKN = 60;
const sparkGeo = new THREE.BufferGeometry();
sparkGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(SPARKN * 3), 3));
const sparks = new THREE.Points(sparkGeo, new THREE.PointsMaterial({ color: 0xffd75a, size: 0.05, transparent: true }));
scene.add(sparks);
const sparkVel = Array.from({ length: SPARKN }, (_, i) => {
  const a = i * 2.39996, b = (i * 0.618) % 1;
  return new THREE.Vector3(Math.cos(a) * (1 + b * 2), 1 + (i % 7) * 0.4, Math.sin(a) * (1 + b * 2));
});
const ring = new THREE.Mesh(new THREE.RingGeometry(0.2, 0.26, 48), new THREE.MeshBasicMaterial({ color: 0xffd75a, transparent: true, side: THREE.DoubleSide }));
scene.add(ring);

// ---------------------------------------------------------------- animation helpers
const V = (x, y) => new THREE.Vector2(x, y);
const ev = (v, t) => (typeof v === 'function' ? v(t) : v);
const smooth = (k) => { k = Math.min(1, Math.max(0, k)); return k * k * (3 - 2 * k); };
function track(keys, mode = 'cr') {           // keys: [[t, value(num|Vector2|fn)]]
  return (t) => {
    if (t <= keys[0][0]) return ev(keys[0][1], t);
    const n = keys.length;
    if (t >= keys[n - 1][0]) return ev(keys[n - 1][1], t);
    let i = 0; while (!(keys[i][0] <= t && t < keys[i + 1][0])) i++;
    const [t0, v0] = keys[i], [t1, v1] = keys[i + 1], u = (t - t0) / (t1 - t0);
    const a = ev(v0, t), b = ev(v1, t);
    const isV = a instanceof THREE.Vector2;
    const lerp = (p, q, k) => (isV ? p.clone().lerp(q, k) : p + (q - p) * k);
    if (mode === 'ease') return lerp(a, b, smooth(u));
    const dt = t1 - t0;
    const sub = (p, q) => (isV ? q.clone().sub(p) : q - p), mul = (p, s) => (isV ? p.clone().multiplyScalar(s) : p * s);
    const m0 = i > 0 ? mul(sub(ev(keys[i - 1][1], t), b), dt / (t1 - keys[i - 1][0])) : mul(sub(a, a), 0);
    const m1 = i + 2 < n ? mul(sub(a, ev(keys[i + 2][1], t)), dt / (keys[i + 2][0] - t0)) : mul(sub(a, a), 0);
    const h00 = 2 * u ** 3 - 3 * u ** 2 + 1, h10 = u ** 3 - 2 * u ** 2 + u, h01 = -2 * u ** 3 + 3 * u ** 2, h11 = u ** 3 - u ** 2;
    if (isV) return a.clone().multiplyScalar(h00).add(m0.clone().multiplyScalar(h10)).add(b.clone().multiplyScalar(h01)).add(m1.clone().multiplyScalar(h11));
    return h00 * a + h10 * m0 + h01 * b + h11 * m1;
  };
}
function ik(a, tgt, l1, l2, sideSign) {       // 2-bone IK in the x-y plane; sideSign picks the bend
  const d = tgt.clone().sub(a), dist = Math.min(l1 + l2 - 0.001, Math.max(Math.abs(l1 - l2) + 0.01, d.length()));
  const base = Math.atan2(d.y, d.x), A = Math.acos(Math.min(1, Math.max(-1, (l1 * l1 + dist * dist - l2 * l2) / (2 * l1 * dist))));
  let j;
  for (const ang of [base + A, base - A]) {
    j = V(a.x + Math.cos(ang) * l1, a.y + Math.sin(ang) * l1);
    const cr = d.x * (j.y - a.y) - d.y * (j.x - a.x);
    if ((cr > 0) === (sideSign > 0)) break;
  }
  return [j, V(a.x + Math.cos(base) * dist, a.y + Math.sin(base) * dist)];
}
const UP = new THREE.Vector3(0, 1, 0);
function place(mesh, a, b) {                   // stretch a unit-height cylinder from a to b
  const d = b.clone().sub(a), len = d.length();
  mesh.position.copy(a).addScaledVector(d, 0.5);
  mesh.quaternion.setFromUnitVectors(UP, d.normalize());
  mesh.scale.set(1, len, 1);
}
const v3 = (p2, z) => new THREE.Vector3(p2.x, p2.y, z);

// ---------------------------------------------------------------- choreography (seconds)
const G = 9.8, TH = 0.48, SH = 0.47, UA = 0.33, FA = 0.31, TORSO = 0.56;
const TAKEOFF = 1.95, LAND = 2.5, REL = 2.12, FLIGHT = 0.9, SNAP = 1.15, FLY0 = 0.25;
const SWISH = REL + FLIGHT;
const px = track([[0, 0], [TAKEOFF, 0], [LAND, -0.45], [9, -0.45]], 'ease');
const pyBase = track([[0, 0.98], [1.5, 0.96], [1.75, 0.88], [1.88, 0.86], [TAKEOFF, 1.0], [LAND, 1.0], [2.62, 0.87], [2.95, 0.98], [9, 0.98]]);
const lean = track([[0, 9], [1.5, 10], [1.85, 15], [1.98, -4], [2.2, -15], [LAND, -8], [2.8, 6], [3.6, 3], [9, 3]]);
function pelvis(t) {
  let y = pyBase(t);
  if (t > TAKEOFF && t < LAND) { const u = (t - TAKEOFF) / (LAND - TAKEOFF); y += 4 * 0.42 * u * (1 - u); }
  if (t < 1.5) y += 0.018 * (0.5 - 0.5 * Math.cos(2 * Math.PI * t / 0.5));
  return V(px(t), y);
}
const upv = (t) => { const a = THREE.MathUtils.degToRad(lean(t)); return V(Math.sin(a), Math.cos(a)); };
const chest = (t) => pelvis(t).add(upv(t).multiplyScalar(TORSO));
const shoulder = (t) => pelvis(t).add(upv(t).multiplyScalar(TORSO * 0.92));
const SHW = { n: V(0, 1.45), f: V(0, 1.45) };
const R = (dx, dy) => (t) => SHW.n.clone().add(V(dx, dy));
const RF = (dx, dy) => (t) => SHW.f.clone().add(V(dx, dy));
const P = (dx, dy) => (t) => pelvis(t).add(V(dx, dy));
// ball: dribble -> gather -> carry -> release -> parabola -> net -> floor bounces
const DRIB = 0.5;
function dribble(t) {
  const p = pelvis(Math.min(t, 1.5)), ph = Math.min(t, 1.5) / DRIB;
  const top = 1.0, fl = 0.12;
  return V(p.x + 0.42, fl + (top - fl) * Math.abs(Math.cos(Math.PI * ph)));
}
const carryOff = track([[1.5, V(0.42, -0.42)], [1.7, V(0.32, -0.12)], [1.88, V(0.3, -0.05)], [2.04, V(0.1, 0.55)], [REL, V(0.22, 0.75)], [9, V(0.22, 0.75)]]);
const carry = (t) => chest(t).add(carryOff(t));
const relPos = () => carry(REL);
const TGT = V(HOOP.x, HOOP.y + 0.1);
function ballPos(t) {
  if (t < 1.5) return dribble(t);
  if (t < 1.68) return dribble(1.5).lerp(carry(t), smooth((t - 1.5) / 0.18));
  if (t < REL) return carry(t);
  const p0 = relPos(), vx = (TGT.x - p0.x) / FLIGHT, vy = (TGT.y - p0.y + 0.5 * G * FLIGHT * FLIGHT) / FLIGHT;
  if (t < SWISH) { const s = t - REL; return V(p0.x + vx * s, p0.y + vy * s - 0.5 * G * s * s); }
  if (t < SWISH + 0.14) return TGT.clone().lerp(V(HOOP.x - 0.03, HOOP.y - 0.5), (t - SWISH) / 0.14);
  // free fall with bounces
  let s = t - SWISH - 0.14, x = HOOP.x - 0.03, y = HOOP.y - 0.5, vxb = -0.7, vyb = -1.2;
  for (let k = 0; k < 6; k++) {
    const tf = (vyb + Math.sqrt(vyb * vyb + 2 * G * (y - 0.12))) / G;
    if (s < tf) return V(x + vxb * s, y + vyb * s - 0.5 * G * s * s);
    s -= tf; x += vxb * tf; const vi = vyb - G * tf; vyb = -vi * 0.6; vxb *= 0.8; y = 0.12;
    if (vyb < 0.4) break;
  }
  return V(x + vxb * (1 - Math.exp(-2 * s)) / 2, 0.12);
}
const dribHand = (t) => { const b = dribble(t); return V(b.x - 0.03, Math.max(b.y + 0.12, 0.84)); };
const B = (dx, dy) => (t) => ballPos(t).add(V(dx, dy));
const handN = track([[0, dribHand], [1.5, dribHand], [1.68, B(-0.1, -0.1)], [REL, B(-0.12, -0.08)], [2.25, R(0.3, 0.6)],
  [3.2, R(0.28, 0.58)], [3.45, R(0.3, 0.45)], [3.65, R(0.24, 0.02)], [3.85, R(0.3, 0.42)], [4.05, R(0.24, 0.0)], [4.6, R(0.05, -0.6)], [9, R(0.05, -0.6)]]);
const handF = track([[0, RF(-0.06, -0.62)], [1.5, RF(-0.02, -0.58)], [1.68, B(0.06, 0.07)], [2.06, B(0.07, 0.06)], [2.25, RF(0.2, 0.36)],
  [3.0, RF(-0.04, -0.6)], [9, RF(-0.04, -0.6)]]);
const footN = track([[0, V(0.15, 0.06)], [TAKEOFF, V(0.15, 0.06)], [2.07, P(0.12, -0.9)], [2.4, P(0.1, -0.9)], [LAND, V(-0.3, 0.06)], [9, V(-0.3, 0.06)]], 'ease');
const footF = track([[0, V(-0.13, 0.06)], [TAKEOFF, V(-0.13, 0.06)], [2.07, P(-0.1, -0.92)], [2.42, P(-0.1, -0.92)], [LAND + 0.04, V(-0.58, 0.06)], [9, V(-0.58, 0.06)]], 'ease');


// ---------------------------------------------------------------- per-frame update (rigged body)
let bob = V(0, 0), bobV = V(0, 0), neckHist = [], lastDrib = null;
const Z_AXIS = new THREE.Vector3(0, 0, 1);
function poseRig(t) {
  const { B, model, wp } = rig;
  for (const k in rig.rest) B[k].quaternion.copy(rig.rest[k]);
  B.Head.scale.setScalar(0.001);
  const p = pelvis(t), dy = rig.hips0.y - 0.98 - 0.09;    // authored for a 0.98 m hip; sit 9 cm lower (athletic knee bend)
  model.position.set(p.x - rig.hips0.x, p.y + dy - rig.hips0.y, -rig.hips0.z);
  model.updateMatrixWorld(true);
  // torso lean, spread over hips and the three spine bones (bend toward +x = rotate about -z)
  const lean = THREE.MathUtils.degToRad(upvDeg(t));
  for (const [name, share] of [['Spine', 0.3], ['Spine1', 0.35], ['Spine2', 0.35]]) {
    const b = B[name]; b.updateMatrixWorld(true);
    const wq = b.getWorldQuaternion(new THREE.Quaternion());
    const rot = new THREE.Quaternion().setFromAxisAngle(Z_AXIS, -lean * share);
    const pq = b.parent.getWorldQuaternion(new THREE.Quaternion());
    b.quaternion.copy(pq.invert().multiply(rot.multiply(wq)));
    b.updateMatrixWorld(true);
  }
  // shoulders (for shoulder-relative hand targets): R = right = near side (+z), L = far
  const sR = wp(B.RightArm), sL = wp(B.LeftArm);
  SHW.n = V(sR.x, sR.y); SHW.f = V(sL.x, sL.y);
  const L = rig.L;
  // legs
  for (const [side, foot, z] of [['Right', footN, 0.11], ['Left', footF, -0.11]]) {
    let ft = foot(t); ft = V(ft.x, Math.max(0.06, ft.y));
    const tgt = new THREE.Vector3(ft.x, ft.y - 0.06 + rig.ankleY, z);
    const hip = wp(B[side + 'UpLeg']);
    const pole = hip.clone().add(new THREE.Vector3(1.0, -0.4, z * 0.5));
    solveLimb(B[side + 'UpLeg'], B[side + 'Leg'], B[side + 'Foot'], tgt, pole, L.th, L.sh);
    // keep the foot flat on the floor when planted, pointed down in the air
    const fb = B[side + 'Foot'], fq = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, Math.PI / 2, 0));
    const air = Math.min(1, Math.max(0, (ft.y - 0.08) / 0.25));
    fq.multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), 0.9 + air * 0.6));
    const pq = fb.parent.getWorldQuaternion(new THREE.Quaternion());
    fb.quaternion.copy(pq.invert().multiply(fq));
  }
  // arms
  for (const [side, hand, hz, sgn] of [['Right', handN, 0.2, 1], ['Left', handF, -0.12, -1]]) {
    const h = hand(t), sp = wp(B[side + 'Arm']);
    const tgt = new THREE.Vector3(h.x, h.y, hz);
    const pole = sp.clone().add(new THREE.Vector3(-0.5, -0.7, sgn * 0.45));
    solveLimb(B[side + 'Arm'], B[side + 'ForeArm'], B[side + 'Hand'], tgt, pole, L.ua, L.fa);
  }
  model.updateMatrixWorld(true);
}
function postPose(t) {
  const { B, wp } = rig;
  // bobblehead photo disc on the neck
  const neck = wp(B.Neck), headPos = wp(B.Head);
  const up = headPos.clone().sub(neck).normalize();
  neckHist.push(V(neck.x, neck.y)); if (neckHist.length > 3) neckHist.shift();
  if (neckHist.length === 3) {
    const acc = neckHist[2].clone().sub(neckHist[1].clone().multiplyScalar(2)).add(neckHist[0]);
    bobV.multiplyScalar(0.82).sub(bob.clone().multiplyScalar(0.2)).sub(acc.multiplyScalar(30));
    bob.add(bobV.clone().multiplyScalar(0.033)); bob.clampLength(0, 0.1);
  }
  head.position.copy(neck.clone().add(up.multiplyScalar(0.3))).add(new THREE.Vector3(bob.x, bob.y, 0.05));
  head.quaternion.copy(camera.quaternion);
  head.rotateZ(-bob.x * 2.2);
  // ball: locked to the real (mocap) dribbling hand, then my carry/shot physics
  let b, bz = t < SWISH ? 0.1 : 0;
  if (t < 1.5) {
    const hp = wp(B.RightHand), FL = 0.12, PER = 0.733;
    const ph = Math.max(0, t - 0.333) / PER;
    const top = hp.y - 0.12;
    b = V(hp.x + 0.04, FL + (top - FL) * Math.abs(Math.cos(Math.PI * ph)));
    bz = hp.z; lastDrib = { b: b.clone(), z: bz };
  } else if (t < 1.68 && lastDrib) {
    const k = smooth((t - 1.5) / 0.18);
    b = lastDrib.b.clone().lerp(carry(t), k); bz = lastDrib.z + (0.1 - lastDrib.z) * k;
  } else b = ballPos(t);
  ball.position.set(b.x, b.y, bz);
  ball.rotation.z = t < REL ? -t * 6 : -REL * 6 + (t - REL) * 9;
  return { sh: SHW.n, b };
}

// mocap blending: real Dribble before the gather, real Joyful Jump + Victory after the swish
function mocapAt(t) {
  if (t < 1.62) return [['Dribble', t, 1 - smooth((t - 1.32) / 0.3)]];
  const c0 = SWISH + 0.2;
  if (t < c0) return [];
  const w = smooth((t - c0) / 0.45);
  if (t < c0 + 1.75) return [['Joyful_Jump', t - c0, w]];
  const w2 = smooth((t - c0 - 1.75) / 0.4);
  return [['Joyful_Jump', Math.min(t - c0, 1.86), 1 - w2], ['Victory', t - c0 - 1.75 + 0.4, w2]];
}
function snapshot() {
  const o = {}; for (const k in rig.B) o[k] = rig.B[k].quaternion.clone();
  o.__hips = rig.B.Hips.position.clone(); return o;
}
function restore(s) { for (const k in rig.B) rig.B[k].quaternion.copy(s[k]); rig.B.Hips.position.copy(s.__hips); }
function poseFull(t) {
  poseRig(t);                                       // IK pose (also places the model root)
  const ik = snapshot();
  const layers = mocapAt(t).filter(([, , w]) => w > 0.001);
  if (layers.length) {
    let acc = ik, accW = 0;
    for (const [name, ct, w] of layers) {
      const m = rig.mocap[name];
      for (const k in rig.rest) rig.B[k].quaternion.copy(rig.rest[k]);
      rig.B.Hips.position.copy(rig.restHips);
      rig.model.updateMatrixWorld(true);
      m.act.time = Math.min(ct, m.dur - 0.001); m.mx.update(0);
      m.rt.apply(1, true);
      const mo = snapshot();
      // blend acc -> mo by the layer weight
      const out = {};
      for (const k in rig.B) out[k] = acc[k].clone().slerp(mo[k], w);
      out.__hips = acc.__hips.clone().lerp(mo.__hips, w);
      acc = out; accW += w;
    }
    restore(acc);
  }
  rig.model.updateMatrixWorld(true);
  const sR = rig.wp(rig.B.RightArm); SHW.n = V(sR.x, sR.y);
  return postPose(t);
}

const upvDeg = (t) => lean(t);
const cam = {
  r: track([[0, 4.6], [SNAP, 3.9], [1.75, 4.6], [REL, 5.4], [SWISH, 4.9], [SWISH + 0.5, 4.9], [4.3, 4.3], [9, 4.7]]),
  th: track([[0, -0.45], [SNAP, -0.25], [1.75, -0.75], [REL, -1.2], [SWISH, -1.05], [SWISH + 0.5, -0.9], [4.3, -0.35], [9, -0.1]]),
  h: track([[0, 0.3], [SNAP, 0.15], [REL, 0.15], [SWISH, 0.25], [SWISH + 0.5, 0.2], [4.3, 0.2], [9, 0.3]]),
  tx: track([[0, 0.2], [SNAP, 0.15], [1.75, 0.6], [REL, 1.7], [SWISH, 2.6], [SWISH + 0.5, 2.4], [4.3, -0.3], [9, -0.35]]),
  ty: track([[0, 1.35], [SNAP, 1.5], [REL, 2.05], [SWISH, 2.55], [SWISH + 0.5, 2.3], [4.3, 1.4], [9, 1.4]]),
};
const ui = { stat: document.getElementById('stat'), pass: document.getElementById('pass'),
  title: document.getElementById('title'), cap: document.getElementById('cap') };

window.renderAt = (t, caption) => {
  if (!rig.ready) return;
  U.uTime.value = t;
  const camTarget = new THREE.Vector3(cam.tx(t), cam.ty(t), 0);
  const th = cam.th(t), r = cam.r(t);
  let shake = 0;
  if (t > SNAP && t < SNAP + 0.25) shake = 0.04 * (1 - (t - SNAP) / 0.25);
  camera.position.set(camTarget.x + Math.sin(th) * r + Math.sin(t * 90) * shake, camTarget.y + cam.h(t) + Math.cos(t * 70) * shake, Math.cos(th) * r);
  camera.lookAt(camTarget);
  const st = poseFull(t);
  // build state: step 1 installs the arms (dissolve-in with a hot edge); everything else stays blueprint
  U.uSolid.value = [t >= SNAP ? 1 : 0, 0, 0, 0, 0];
  U.uRevealPart.value = PART.arms;
  U.uReveal.value = Math.min(1, Math.max(0, (t - FLY0) / (SNAP - FLY0)));
  const pos = sparkGeo.attributes.position, s = t - SNAP;
  const sh3 = new THREE.Vector3(st.sh.x, st.sh.y, 0.25);
  sparks.visible = s > 0 && s < 0.6;
  for (let i = 0; i < SPARKN; i++) {
    const v = sparkVel[i];
    pos.setXYZ(i, sh3.x + v.x * s * 0.8, sh3.y + v.y * s - 4.9 * s * s, sh3.z + v.z * s * 0.8);
  }
  pos.needsUpdate = true;
  sparks.material.opacity = Math.max(0, 1 - s / 0.6);
  const rs = t - SWISH;
  ring.visible = (s > 0 && s < 0.35) || (rs > 0 && rs < 0.4);
  if (s > 0 && s < 0.35) { ring.position.copy(sh3); ring.scale.setScalar(1 + s * 9); ring.material.opacity = 1 - s / 0.35; }
  if (rs > 0 && rs < 0.4) { ring.position.set(HOOP.x, HOOP.y, 0); ring.scale.setScalar(1 + rs * 10); ring.material.opacity = 1 - rs / 0.4; }
  ring.quaternion.copy(camera.quaternion);
  updateNet(rs > 0 ? Math.exp(-rs * 4.5) : 0);
  ui.title.style.transform = `translateX(${-400 * (1 - smooth(t / 0.35))}px)`;
  ui.stat.style.opacity = t > SNAP ? Math.min(1, (t - SNAP) / 0.2) : 0;
  ui.stat.style.fontSize = `${30 + 14 * smooth((t - SNAP) / 0.25)}px`;
  ui.pass.style.opacity = rs > 0 ? 1 : 0;
  ui.pass.style.fontSize = `${80 - 22 * smooth(rs / 0.2)}px`;
  ui.cap.innerHTML = caption || '';
  renderer.render(scene, camera);
};
window.ready = new Promise((res) => {
  const chk = () => (faceTex.image && holoTex.image && rig.ready && rig.mocapReady ? res(true) : setTimeout(chk, 50));
  chk();
});
