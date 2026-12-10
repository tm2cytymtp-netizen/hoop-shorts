// Blocky toy-figure story scenes ("In This Town"-style look, owner request 2026-12-09).
// One page renders one beat of a life story: town / car wash / gym / draft stage sets, chunky rounded-block
// characters (the real player's head is ALWAYS his licensed photo badge; everyone else is faceless and generic),
// scripted motion per beat, a dynamic camera, and SFX events (window.events).
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

const W = 1080, H = 1920;
const D = await fetch('/job/data.json').then((r) => r.json());
const BEAT = D.beat, DUR = D.dur;
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, logarithmicDepthBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
renderer.outputColorSpace = THREE.SRGBColorSpace;
document.body.prepend(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(42, W / H, 0.05, 200);

const smooth = (k) => { k = Math.min(1, Math.max(0, k)); return k * k * (3 - 2 * k); };
const lerp = (a, b, k) => a + (b - a) * k;
const clamp01 = (k) => Math.min(1, Math.max(0, k));
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const col = (c) => new THREE.Color(c);
const mat = (c, r = 0.55) => new THREE.MeshStandardMaterial({ color: col(c), roughness: r, metalness: 0.02 });
const box = (w, h, d, c, r = 0.06) => { const m = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.2, h / 2.2, d / 2.2)), typeof c === 'object' ? c : mat(c));
  m.castShadow = true; m.receiveShadow = true; return m; };
function canvasTex(w, h, draw, nearest = false) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; if (nearest) { t.magFilter = t.minFilter = THREE.NearestFilter; } t.anisotropy = 8; return t; }
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const events = []; const ev = (t, sfx, g = 0) => events.push({ t: +Math.max(0, t).toFixed(3), sfx, gain_db: g }); window.events = events;

// ------------------------------------------------------------------ sky + lights (time of day)
const skyTex = canvasTex(4, 256, () => {});
scene.background = skyTex;
function setSky(top, bottom) {
  const g = skyTex.image.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 256);
  gr.addColorStop(0, top); gr.addColorStop(1, bottom); g.fillStyle = gr; g.fillRect(0, 0, 4, 256); skyTex.needsUpdate = true;
}
const hemi = new THREE.HemisphereLight(0xdff0ff, 0x6a5a40, 1.4); scene.add(hemi);
const sun = new THREE.DirectionalLight(0xfff1d6, 2.6); sun.position.set(-6, 14, 9); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -14, right: 14, top: 14, bottom: -14, far: 60 }); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.03;
scene.add(sun, sun.target);
const SKIES = { day: ['#4aa8ff', '#bfe6ff'], morning: ['#7cb8ff', '#ffe2b8'], sunrise: ['#ff9a6b', '#ffd9a0'], sunset: ['#5a3d8a', '#ff9e6b'],
  night: ['#060a1c', '#1b2550'], snow: ['#1a2238', '#3b4a6e'], indoor: ['#14151f', '#2a2c3d'] };
function timeOfDay(name, k = 1) {
  const s = SKIES[name]; setSky(s[0], s[1]);
  const dark = name === 'night' || name === 'snow';
  hemi.intensity = dark ? 0.6 : name === 'indoor' ? 0.9 : 1.4; sun.intensity = dark ? 0.25 : name === 'indoor' ? 1.2 : 2.6 * k;
  sun.color = col(name === 'sunset' || name === 'sunrise' ? 0xffb37a : dark ? 0x8fa8ff : 0xfff1d6);
  scene.fog = new THREE.Fog(col(s[1]), dark ? 18 : 35, dark ? 50 : 110);
}

// ------------------------------------------------------------------ characters (rounded blocks)
const loader = new THREE.TextureLoader();
const faceTex = await loader.loadAsync('/job/face_disc.png'); faceTex.colorSpace = THREE.SRGBColorSpace;
function numberTex(n, fg, bg) { return canvasTex(256, 256, (g) => { g.clearRect(0, 0, 256, 256); if (n == null || n === '') return;
  g.font = '900 170px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
  g.lineWidth = 22; g.strokeStyle = bg; g.strokeText(String(n), 128, 136); g.fillStyle = fg; g.fillText(String(n), 128, 136); }); }
function makeChar(o) {
  const s = o.scale || 1, c = { root: new THREE.Group(), o };
  const skin = mat(o.skin || '#5a3a28', 0.5), shirt = mat(o.shirt || '#ffffff'), pants = mat(o.pants || o.shirt || '#333344'),
    shoe = mat(o.shoe || '#1d1f26', 0.4), trim = mat(o.trim || '#ffffff');
  const LEG = 0.8, TOR = 0.78;
  // legs: hip -> thigh -> KNEE -> shin -> sock + shoe
  const kneeBall = (m) => { const b = new THREE.Mesh(new THREE.SphereGeometry(0.15, 16, 12), m); b.castShadow = true; return b; };
  c.knees = [];
  c.legs = [-1, 1].map((sd) => { const p = new THREE.Group(); p.position.set(0.18 * sd, LEG, 0);
    const thigh = box(0.32, 0.44, 0.34, pants, 0.09); thigh.position.y = -0.2; p.add(thigh);
    const knee = new THREE.Group(); knee.position.y = -0.4; p.add(knee); c.knees.push(knee);
    const shinM = o.shorts !== false ? skin : pants;
    knee.add(kneeBall(shinM));
    const shin = box(0.28, 0.36, 0.3, shinM, 0.09); shin.position.y = -0.18; knee.add(shin);
    if (o.shorts !== false) { const so = box(0.3, 0.12, 0.32, trim, 0.04); so.position.y = -0.3; knee.add(so); }
    const sh = box(0.34, 0.15, 0.48, shoe, 0.07); sh.position.set(0, -0.36, 0.07); knee.add(sh);
    const sole = box(0.35, 0.04, 0.49, mat('#f4f4f4', 0.6), 0.02); sole.position.set(0, -0.43, 0.07); knee.add(sole);
    c.root.add(p); return p; });
  c.hips = new THREE.Group(); c.hips.position.y = LEG; c.root.add(c.hips);
  c.torso = new THREE.Group(); c.hips.add(c.torso);
  const tm = box(0.74, TOR, 0.4, shirt, 0.1); tm.position.y = TOR / 2; c.torso.add(tm);
  if (o.trimLines !== false) { for (const sd of [-1, 1]) { const st = box(0.06, TOR * 0.95, 0.41, trim, 0.02); st.position.set(0.35 * sd, TOR / 2, 0); c.torso.add(st); } }
  c.numMat = new THREE.MeshBasicMaterial({ map: numberTex(o.number, o.numFg || '#ffffff', o.numBg || '#111111'), transparent: true });
  const np = new THREE.Mesh(new THREE.PlaneGeometry(0.42, 0.42), c.numMat); np.position.set(0, TOR * 0.52, 0.205); c.torso.add(np);
  const bp = np.clone(); bp.rotation.y = Math.PI; bp.position.z = -0.205; c.torso.add(bp);
  // arms: shoulder -> upper arm -> ELBOW -> forearm -> WRIST -> mitten hand with thumb
  c.elbows = [];
  c.arms = [-1, 1].map((sd) => { const p = new THREE.Group(); p.position.set(0.48 * sd, TOR - 0.1, 0);
    const upM = o.sleeves ? shirt : skin;
    const sl = box(0.28, 0.24, 0.3, o.sleeves ? shirt : (o.shirt ? shirt : skin), 0.08); sl.position.y = -0.06; if (!o.sleeves) sl.scale.y = 0.7; p.add(sl);
    const up = box(0.24, 0.36, 0.26, upM, 0.09); up.position.y = -0.2; p.add(up);
    const el = new THREE.Group(); el.position.y = -0.36; p.add(el); c.elbows.push(el);
    const eb = new THREE.Mesh(new THREE.SphereGeometry(0.12, 14, 10), o.sleeves ? shirt : skin); eb.castShadow = true; el.add(eb);
    const fo = box(0.22, 0.32, 0.24, o.sleeves ? shirt : skin, 0.08); fo.position.y = -0.16; el.add(fo);
    const wrist = new THREE.Group(); wrist.position.y = -0.33; el.add(wrist);
    const handG = new THREE.Group(); wrist.add(handG);
    const palm = box(0.22, 0.22, 0.14, skin, 0.06); palm.position.y = -0.1; handG.add(palm);
    const fingers = box(0.2, 0.1, 0.12, skin, 0.05); fingers.position.set(0, -0.23, 0.01); fingers.rotation.x = 0.25; handG.add(fingers);
    const thumb = box(0.07, 0.13, 0.08, skin, 0.035); thumb.position.set(-0.1 * sd, -0.07, 0.07); thumb.rotation.z = 0.45 * sd; handG.add(thumb);
    const hand = new THREE.Group(); hand.position.y = -0.2; wrist.add(hand);
    p.userData.hand = hand; p.userData.handMesh = handG; p.userData.wrist = wrist;
    c.torso.add(p); return p; });
  c.head = new THREE.Group(); c.head.position.y = TOR + 0.02; c.torso.add(c.head);
  const hd = box(0.6, 0.6, 0.6, skin, 0.14); hd.position.y = 0.32; c.head.add(hd);
  if (o.face) {                                                     // the real player: licensed photo badge on the face
    const f = new THREE.Mesh(new THREE.CircleGeometry(0.33, 48), new THREE.MeshBasicMaterial({ map: o.face, transparent: true }));
    f.position.set(0, 0.33, 0.305); f.scale.setScalar(0.9); c.head.add(f);
  } else {                                                          // generic: faceless, just a hair cap
    const hair = box(0.62, 0.2, 0.62, mat(o.hair || '#15100c'), 0.1); hair.position.y = 0.58; c.head.add(hair);
    if (o.long) { const back = box(0.62, 0.45, 0.16, mat(o.hair || '#15100c'), 0.06); back.position.set(0, 0.35, -0.24); c.head.add(back); }
  }
  c.root.scale.setScalar(s);
  if (o.headScale) c.head.scale.setScalar(o.headScale);
  scene.add(c.root);
  return c;
}
// pose: {x,y,z,ry, lean, twist, side, hx, hy, aL:[x,z], aR:[x,z], lL, lR}
function pose(c, P) {
  c.root.position.set(P.x || 0, P.y || 0, P.z || 0); c.root.rotation.set(0, P.ry || 0, 0);
  c.hips.position.y = 0.8 + (P.dip || 0);
  c.torso.rotation.set(P.lean || 0, P.twist || 0, P.side || 0);
  c.head.rotation.set(P.hx || 0, P.hy || 0, P.hz || 0);
  const aL = P.aL || [0, 0.1], aR = P.aR || [0, -0.1];
  c.arms[0].rotation.set(aL[0], aL[2] || 0, aL[1]); c.arms[1].rotation.set(aR[0], aR[2] || 0, aR[1]);
  c.legs[0].rotation.set(P.lL || 0, 0, P.lLz || 0); c.legs[1].rotation.set(P.lR || 0, 0, P.lRz || 0);
  c.elbows[0].rotation.x = P.eL ?? -0.2; c.elbows[1].rotation.x = P.eR ?? -0.2;
  c.knees[0].rotation.x = P.kL ?? 0.06; c.knees[1].rotation.x = P.kR ?? 0.06;
  c.arms[0].userData.wrist.rotation.x = P.wL ?? 0; c.arms[1].userData.wrist.rotation.x = P.wR ?? 0;
  c.root.updateMatrixWorld(true);
}
const handPos = (c, i = 1) => c.arms[i].userData.hand.getWorldPosition(new THREE.Vector3());
// motion library
const idle = (t, o = {}) => ({ lean: 0.03 + Math.sin(t * 1.6) * 0.02, hx: Math.sin(t * 1.1) * 0.05, hy: Math.sin(t * 0.7) * 0.15,
  aL: [Math.sin(t * 1.6) * 0.08, 0.14], aR: [-Math.sin(t * 1.6) * 0.08, -0.14], eL: -0.3 - Math.sin(t * 1.6) * 0.08, eR: -0.3 + Math.sin(t * 1.6) * 0.08,
  dip: -0.04 + Math.sin(t * 3.2) * 0.02, kL: 0.12 + Math.sin(t * 3.2) * 0.04, kR: 0.12 + Math.sin(t * 3.2) * 0.04, ...o });
function walk(t, sp = 1, o = {}) { const ph = t * 6.5 * sp, sw = Math.sin(ph);
  return { lean: 0.1 * sp, lL: sw * 0.65, lR: -sw * 0.65, kL: 0.15 + Math.max(0, sw) * 1.0 * sp, kR: 0.15 + Math.max(0, -sw) * 1.0 * sp,
    aL: [-sw * 0.65, 0.1], aR: [sw * 0.65, -0.1], eL: -0.5 - Math.max(0, -sw) * 0.5, eR: -0.5 - Math.max(0, sw) * 0.5,
    dip: -0.05 - Math.abs(Math.cos(ph)) * 0.06, y: Math.abs(Math.cos(ph)) * 0.05 * sp, hx: 0.05, twist: sw * 0.12 * sp, ...o }; }
function dribble(t, o = {}) { const ph = t * 7, sp = o.sp ?? 0.6;
  return { ...walk(t, sp), dip: -0.16, kL: 0.5 + Math.max(0, Math.sin(t * 6.5 * sp)) * 0.7, kR: 0.5 + Math.max(0, -Math.sin(t * 6.5 * sp)) * 0.7,
    lean: 0.22, aR: [-0.45 + Math.sin(ph) * 0.25, -0.2], eR: -0.7 + Math.sin(ph) * 0.45, wR: -0.3 + Math.sin(ph) * 0.4, aL: [-0.5, 0.4], eL: -0.9, ...o }; }
const ballAtDribble = (c, t) => { const h = handPos(c); const b = Math.abs(Math.sin(t * 7)); return V3(h.x, 0.14 + b * (h.y - 0.3), h.z); };
const shootPose = (k, o = {}) => { const load = 1 - smooth(clamp01(k * 3)), rel = smooth(clamp01((k - 0.2) * 3));
  return { y: Math.sin(Math.PI * clamp01(k)) * 0.6, dip: -0.22 * load, lean: -0.05, kL: 0.15 + 0.9 * load, kR: 0.15 + 0.9 * load, lL: -0.25 * load, lR: -0.25 * load,
    aL: [lerp(-0.9, -2.6, smooth(k * 1.6)), 0.3], aR: [lerp(-1.2, -2.9, smooth(k * 1.6)), -0.12], eL: lerp(-1.4, -0.6, rel), eR: lerp(-1.8, -0.05, rel),
    wR: lerp(-0.8, 0.9, rel), hx: -0.25, ...o }; };
const sitPose = (o = {}) => ({ y: -0.4, lL: -1.5, lR: -1.45, kL: 1.5, kR: 1.45, lean: 0.38, hx: 0.42, aL: [-0.7, 0.15], aR: [-0.7, -0.15], eL: -1.1, eR: -1.1, ...o });
const cheer = (t, o = {}) => ({ y: Math.abs(Math.sin(t * 6)) * 0.3, kL: 0.3 + Math.abs(Math.cos(t * 6)) * 0.6, kR: 0.3 + Math.abs(Math.cos(t * 6)) * 0.6,
  aL: [-2.8, 0.5 + Math.sin(t * 12) * 0.15], aR: [-2.8, -0.5 - Math.sin(t * 12) * 0.15], eL: -0.3, eR: -0.3, hx: -0.3, ...o });

// ------------------------------------------------------------------ props + sets
const ball = new THREE.Mesh(new THREE.SphereGeometry(0.16, 32, 20), new THREE.MeshStandardMaterial({ map: canvasTex(256, 128, (g) => {
  g.fillStyle = '#e8721f'; g.fillRect(0, 0, 256, 128); g.strokeStyle = '#2a1206'; g.lineWidth = 5; g.beginPath(); g.moveTo(0, 64); g.lineTo(256, 64);
  g.moveTo(64, 0); g.lineTo(64, 128); g.moveTo(192, 0); g.lineTo(192, 128); g.stroke(); }), roughness: 0.6 }));
ball.castShadow = true; scene.add(ball); ball.visible = false;
const GV = 9.8;
function arc(p0, p1, t0, T, t) { const s = clamp01((t - t0) / T) * T, v = p1.clone().sub(p0).divideScalar(T); v.y += 0.5 * GV * T;
  return p0.clone().add(v.clone().multiplyScalar(s)).add(V3(0, -0.5 * GV * s * s, 0)); }

const TICK = [];   // per-frame background animation
function ground(color, size = 160) { const g = new THREE.Mesh(new THREE.PlaneGeometry(size, size), mat(color, 0.95)); g.rotation.x = -Math.PI / 2; g.position.y = -0.06; g.receiveShadow = true; scene.add(g); return g; }
function house(x, z, c, roof, s = 1) { const g = new THREE.Group(); const b = box(3 * s, 2.4 * s, 3 * s, c, 0.1); b.position.y = 1.2 * s; g.add(b);
  const r = new THREE.Mesh(new THREE.ConeGeometry(2.4 * s, 1.3 * s, 4), mat(roof)); r.position.y = 3.05 * s; r.rotation.y = Math.PI / 4; r.castShadow = true; g.add(r);
  const d = box(0.6 * s, 1.1 * s, 0.1, '#6b4a33', 0.04); d.position.set(0, 0.55 * s, 1.5 * s); g.add(d);
  for (const sd of [-1, 1]) { const w = box(0.6 * s, 0.6 * s, 0.08, '#bfe6ff', 0.04); w.position.set(0.85 * sd * s, 1.5 * s, 1.51 * s); g.add(w); }
  g.position.set(x, 0, z); scene.add(g); return g; }
function palm(x, z, h = 5) { const g = new THREE.Group(); const tm = mat('#8a6a45');
  for (let i = 0; i < 6; i++) { const sgm = box(0.34 - i * 0.02, h / 6, 0.34 - i * 0.02, tm, 0.06); sgm.position.set(Math.sin(i * 0.35) * 0.25 * i / 6, h / 12 + i * h / 6, 0); g.add(sgm); }
  const top = V3(Math.sin(6 * 0.35) * 0.25, h, 0);
  for (let i = 0; i < 7; i++) { const lf = box(1.9, 0.08, 0.42, '#3f9b4a', 0.03); const a = i / 7 * Math.PI * 2;
    lf.position.copy(top).add(V3(Math.cos(a) * 0.8, -0.18, Math.sin(a) * 0.8)); lf.rotation.set(0, -a, -0.35); g.add(lf); }
  g.position.set(x, 0, z); scene.add(g); return g; }
function townSet(opts = {}) { opts.night = opts.night || false;
  ground(opts.snow ? '#eef3fb' : '#7fcf6e');
  const road = new THREE.Mesh(new THREE.PlaneGeometry(160, 6), mat(opts.snow ? '#c9d2e0' : '#5b5f6b', 0.9)); road.rotation.x = -Math.PI / 2; road.position.set(0, 0.01, -7); road.receiveShadow = true; scene.add(road);
  for (let x = -60; x < 60; x += 4) { const l = box(1.6, 0.02, 0.18, '#f2d35b', 0.01); l.position.set(x, 0.02, -7); scene.add(l); }
  const walk = new THREE.Mesh(new THREE.PlaneGeometry(160, 3), mat(opts.snow ? '#f6f9ff' : '#c9c3b5', 0.9)); walk.rotation.x = -Math.PI / 2; walk.position.set(0, 0.015, -3.2); scene.add(walk);
  const pal = opts.snow ? [['#b0413e', '#2d2f3a'], ['#3d5a80', '#2d2f3a'], ['#e0c097', '#5a3d2b']] : [['#ffb3c1', '#7a3e48'], ['#a0d8ef', '#2f5d7c'], ['#ffe08a', '#a0522d'], ['#c7f0b8', '#3f6b3a']];
  for (let i = 0; i < 9; i++) { const p = pal[i % pal.length]; house(-24 + i * 6.2, -13 - (i % 2) * 2, p[0], opts.snow ? '#f4f7fc' : p[1], 1 + (i % 3) * 0.15); }
  if (!opts.snow && !opts.noPalms) for (let i = 0; i < 8; i++) palm(-20 + i * 6 + (i % 2) * 1.3, -9.6 - (i % 3) * 0.6, 5 + (i % 3));
  // drifting blocky clouds + sun
  if (!opts.night && !opts.snow) {
    const cm = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 1, emissive: 0xffffff, emissiveIntensity: 0.25 });
    for (let i = 0; i < 9; i++) { const g = new THREE.Group(); const n = 3 + (i % 3);
      for (let j = 0; j < n; j++) { const b = box(1.6 + rnd() * 1.4, 0.9 + rnd() * 0.6, 1.4, cm, 0.4); b.castShadow = false; b.position.set(j * 1.2, (j % 2) * 0.4, rnd() * 0.5); g.add(b); }
      const x0 = -40 + i * 10, y0 = 11 + (i % 3) * 2.5, z0 = -26 - (i % 4) * 6, sp = 0.25 + (i % 3) * 0.12;
      scene.add(g); TICK.push((t) => g.position.set(((x0 + t * sp + 50) % 100) - 50, y0, z0)); }
    const sunD = new THREE.Mesh(new THREE.CircleGeometry(2.2, 40), new THREE.MeshBasicMaterial({ color: 0xfff3b0, fog: false })); sunD.position.set(-18, 20, -60); scene.add(sunD);
    TICK.push(() => sunD.lookAt(camera.position));
  }
  // traffic on the road
  if (!opts.noTraffic) for (let i = 0; i < 3; i++) { const cr = car(0, i % 2 ? -6.0 : -8.0, ['#3a7bd5', '#ffd23f', '#3fd17a'][i]); cr.scale.setScalar(0.85);
    const dir = i % 2 ? 1 : -1, x0 = -30 + i * 22;
    if (opts.snow || opts.night) cr.traverse((o) => { if (o.isMesh) o.material = o.material.clone(); });
    TICK.push((t) => { cr.position.x = (((x0 + dir * t * 6) % 70) + 105) % 70 - 35; cr.rotation.y = dir > 0 ? 0 : Math.PI; }); }
  if (opts.snow) {   // twinkling string lights along the houses
    const cols = [0xff4d3a, 0xffd23f, 0x3fd17a, 0x2d6cdf, 0xffffff];
    for (let i = 0; i < 70; i++) { const m = new THREE.MeshBasicMaterial({ color: cols[i % 5] }); const b = new THREE.Mesh(new THREE.SphereGeometry(0.08, 8, 6), m);
      const hx = -24 + Math.floor(i / 8) * 6.2, k = i % 8; b.position.set(hx - 1.5 + k * 0.43, 2.55 + Math.sin(k) * 0.06, -13 - (Math.floor(i / 8) % 2) * 2 + 1.56); scene.add(b);
      TICK.push((t) => { const on = Math.sin(t * 4 + i * 1.7) > -0.3; m.color.setHex(on ? cols[i % 5] : 0x222222); }); }
  }
}
function carWashSet(closed) {
  const g = new THREE.Group();
  const back = box(9, 3.6, 0.4, '#e8eef6', 0.06); back.position.set(0, 1.8, -4.2); g.add(back);
  const roof = box(9.6, 0.35, 4.6, '#3a7bd5', 0.06); roof.position.set(0, 3.75, -1.3); g.add(roof);
  for (const sd of [-1, 1]) { const p = box(0.4, 3.6, 0.4, '#3a7bd5', 0.06); p.position.set(4.5 * sd, 1.8, 0.8); g.add(p); }
  const signTex = canvasTex(1024, 256, (c) => { c.fillStyle = closed ? '#2b2f3d' : '#ffffff'; c.fillRect(0, 0, 1024, 256);
    c.fillStyle = closed ? '#7d8597' : '#3a7bd5'; c.font = '900 150px "DejaVu Sans", sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle';
    c.fillText(closed ? 'CLOSED' : 'CAR WASH', 512, 134);
    if (!closed) { c.fillStyle = '#8fd0ff'; for (let i = 0; i < 14; i++) { c.beginPath(); c.arc(40 + i * 73, 30 + (i % 3) * 8, 14 + (i % 4) * 4, 0, 7); c.fill(); } } });
  const sign = new THREE.Mesh(new THREE.PlaneGeometry(6, 1.5), new THREE.MeshBasicMaterial({ map: signTex })); sign.position.set(0, 4.75, 0.95); g.add(sign);
  const signBack = box(6.3, 1.7, 0.2, closed ? '#1b1e28' : '#3a7bd5', 0.05); signBack.position.set(0, 4.75, 0.82); g.add(signBack);
  scene.add(g); return g;
}
function car(x, z, c = '#e03b3b') { const g = new THREE.Group();
  const body = box(3.8, 0.85, 1.8, c, 0.22); body.position.y = 0.75; g.add(body);
  const cab = box(2.1, 0.75, 1.6, c, 0.2); cab.position.set(-0.2, 1.45, 0); g.add(cab);
  const glass = mat('#bfe6ff', 0.1); for (const sd of [-1, 1]) { const w = box(1.8, 0.5, 0.02, glass, 0.01); w.position.set(-0.2, 1.48, 0.81 * sd); g.add(w); }
  for (const [wx, wz] of [[-1.2, 0.85], [1.2, 0.85], [-1.2, -0.85], [1.2, -0.85]]) { const wh = new THREE.Mesh(new THREE.CylinderGeometry(0.38, 0.38, 0.3, 20), mat('#1d1f26', 0.6));
    wh.rotation.x = Math.PI / 2; wh.position.set(wx, 0.38, wz); wh.castShadow = true; g.add(wh); }
  g.position.set(x, 0, z); scene.add(g); return g; }
const bubbles = []; function addBubbles(n, center, spread) { const m = new THREE.MeshStandardMaterial({ color: 0xffffff, emissive: 0x8fd0ff, emissiveIntensity: 0.35, transparent: true, opacity: 0.8, roughness: 0.1 });
  for (let i = 0; i < n; i++) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.06 + rnd() * 0.08, 12, 8), m);
    b.userData = { p: center.clone().add(V3((rnd() - 0.5) * spread, rnd() * 1.2, (rnd() - 0.5) * 0.6)), s: 0.2 + rnd() * 0.5, ph: rnd() * 10 }; scene.add(b); bubbles.push(b); } }
function updBubbles(t) { for (const b of bubbles) { const u = b.userData, k = ((t * u.s + u.ph) % 3) / 3; b.position.copy(u.p).add(V3(Math.sin(t * 2 + u.ph) * 0.1, k * 1.8, 0)); b.scale.setScalar(1 - k * 0.6); } }

// gym: court along x, hoop at +x
const HOOP = V3(5.2, 3.05, 0);
let scoreTex = null, crowdFolks = [];
function gymSet(o = {}) {
  const floorTex = canvasTex(2048, 1024, (g) => { g.fillStyle = '#d9a86c'; g.fillRect(0, 0, 2048, 1024);
    for (let y = 0; y < 1024; y += 24) { g.fillStyle = `rgba(120,70,30,${0.08 + (y / 24 % 3) * 0.03})`; g.fillRect(0, y, 2048, 2); }
    g.fillStyle = o.paint || '#7a2232'; g.fillRect(1530, 330, 420, 364);
    g.strokeStyle = '#fff'; g.lineWidth = 10; g.strokeRect(1530, 330, 420, 364); g.beginPath(); g.arc(1530, 512, 130, 0, 7); g.stroke();
    g.beginPath(); g.arc(1880, 512, 520, Math.PI * 0.62, Math.PI * 1.38); g.stroke(); g.beginPath(); g.arc(1024, 512, 150, 0, 7); g.stroke();
    g.beginPath(); g.moveTo(1024, 0); g.lineTo(1024, 1024); g.stroke(); });
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(28, 14), new THREE.MeshStandardMaterial({ map: floorTex, roughness: 0.35 }));
  fl.rotation.x = -Math.PI / 2; fl.position.set(-5.2 + 0.0, 0, 0); fl.receiveShadow = true; scene.add(fl);
  ground('#3b3f52');
  // hoop
  const steel = mat('#9aa3b5', 0.35);
  const pole = box(0.28, 3.6, 0.28, steel, 0.05); pole.position.set(HOOP.x + 1.9, 1.8, 0); scene.add(pole);
  const armB = box(1.5, 0.18, 0.18, steel, 0.04); armB.position.set(HOOP.x + 1.2, 3.45, 0); scene.add(armB);
  const glass = box(0.08, 1.1, 1.85, new THREE.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: 0.45, roughness: 0.1 }), 0.02);
  glass.position.set(HOOP.x + 0.42, 3.45, 0); scene.add(glass);
  const sq = box(0.09, 0.46, 0.6, '#ffffff', 0.01); sq.position.set(HOOP.x + 0.41, 3.28, 0); sq.material.transparent = true; sq.material.opacity = 0.0; scene.add(sq);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.025, 10, 40), mat('#ff5a1f', 0.4)); rim.rotation.x = Math.PI / 2; rim.position.copy(HOOP); scene.add(rim);
  const netM = new THREE.LineBasicMaterial({ color: 0xffffff }); const pts = [];
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; pts.push(V3(HOOP.x + Math.cos(a) * 0.24, HOOP.y, Math.sin(a) * 0.24), V3(HOOP.x + Math.cos(a + 0.4) * 0.15, HOOP.y - 0.42, Math.sin(a + 0.4) * 0.15)); }
  scene.add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(pts), netM));
  // bleachers + blocky crowd behind the far sideline
  for (let r = 0; r < 5; r++) { const st = box(26, 0.5, 1.1, '#2f3448', 0.04); st.position.set(-4, 0.25 + r * 0.55, -8 - r * 1.1); scene.add(st); }
  const shirts = ['#ffffff', o.crowd || '#7a2232', '#ffd23f', '#2d6cdf', '#1b1b28', '#e94e77'];
  for (let r = 0; r < 5; r++) for (let i = 0; i < 22; i++) {
    const f = new THREE.Group(); const sk = ['#5a3a28', '#8a5a3c', '#c99a74', '#f0c8a0'][(i + r) % 4];
    const b = box(0.5, 0.6, 0.35, shirts[(i * 7 + r * 3) % shirts.length], 0.08); b.position.y = 0.3; f.add(b);
    const h = box(0.36, 0.36, 0.36, sk, 0.08); h.position.y = 0.82; f.add(h);
    f.position.set(-16 + i * 1.12 + (r % 2) * 0.4, 0.5 + r * 0.55, -8 - r * 1.1); f.userData.ph = rnd() * 6; scene.add(f); crowdFolks.push(f); }
  // scoreboard
  scoreTex = canvasTex(512, 256, () => {});
  const sb = new THREE.Mesh(new THREE.PlaneGeometry(4.2, 2.1), new THREE.MeshBasicMaterial({ map: scoreTex }));
  sb.position.set(-2, 6.4, -10.5); scene.add(sb); const sbb = box(4.5, 2.4, 0.3, '#111', 0.05); sbb.position.set(-2, 6.4, -10.7); scene.add(sbb);
  // banners in the rafters (plain, no logos)
  const banC = [o.crowd || '#7a2232', '#ffd23f', '#e9eef8', '#1d428a'];
  for (let i = 0; i < 6; i++) { const ban = box(1.1, 1.8, 0.05, banC[i % 4], 0.02); ban.position.set(-13 + i * 2.6, 8.2, -9.5); scene.add(ban);
    const st = box(0.5, 0.5, 0.06, '#ffffff', 0.02); st.position.set(-13 + i * 2.6, 8.3, -9.46); st.rotation.z = Math.PI / 4; scene.add(st);
    TICK.push((t) => { ban.rotation.y = Math.sin(t * 0.8 + i) * 0.08; }); }
  // spinning jumbotron
  const jt = canvasTex(512, 256, () => {}); const jumbo = new THREE.Group();
  for (let k = 0; k < 4; k++) { const f = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 1.3), new THREE.MeshBasicMaterial({ map: jt })); f.position.set(Math.sin(k * Math.PI / 2) * 1.31, 0, Math.cos(k * Math.PI / 2) * 1.31); f.rotation.y = k * Math.PI / 2; jumbo.add(f); }
  const jb = box(2.6, 1.4, 2.6, '#111', 0.05); jumbo.add(jb); jumbo.position.set(-2, 9.6, -2); scene.add(jumbo);
  TICK.push((t) => { jumbo.rotation.y = t * 0.25; const g = jt.image.getContext('2d'), hue = (t * 60) % 360;
    g.fillStyle = `hsl(${hue},70%,18%)`; g.fillRect(0, 0, 512, 256); g.fillStyle = '#ffd23f'; g.font = '900 96px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText(Math.sin(t * 2) > 0 ? 'LET\'S GO' : 'DEFENSE', 256, 132); jt.needsUpdate = true; });
  // sweeping light beams
  const beamM = new THREE.MeshBasicMaterial({ color: 0xbfe0ff, transparent: true, opacity: 0.09, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending });
  for (let i = 0; i < 4; i++) { const cone = new THREE.Mesh(new THREE.ConeGeometry(1.6, 11, 24, 1, true), beamM); cone.geometry.translate(0, -5.5, 0);
    const piv = new THREE.Group(); piv.position.set(-10 + i * 6, 11, -6); piv.add(cone); scene.add(piv);
    TICK.push((t) => { piv.rotation.set(0.35 + Math.sin(t * 0.7 + i) * 0.3, 0, Math.sin(t * 0.9 + i * 1.7) * 0.6); }); }
  // camera flashes in the crowd
  const flM = new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, depthWrite: false });
  for (let i = 0; i < 26; i++) { const f = new THREE.Mesh(new THREE.CircleGeometry(0.09, 8), flM.clone()); f.position.set(-15 + rnd() * 24, 1.2 + rnd() * 2.6, -7.5 - rnd() * 4.4); scene.add(f);
    const ph = rnd() * 7, sp = 0.6 + rnd() * 1.4; TICK.push((t) => { f.lookAt(camera.position); const k = (t * sp + ph) % 1; f.material.opacity = k < 0.06 ? 1 - k / 0.06 : 0; }); }
  // arena lights
  for (let i = 0; i < 3; i++) { const sl = new THREE.SpotLight(0xfff6e5, 70, 30, Math.PI / 5, 0.5, 1.2); sl.position.set(-6 + i * 6, 11, 4); sl.target.position.set(-6 + i * 6, 0, 0); scene.add(sl, sl.target); }
  return { glass, rim };
}
function setScore(l1, l2) { const g = scoreTex.image.getContext('2d'); g.fillStyle = '#0b0b12'; g.fillRect(0, 0, 512, 256);
  g.textAlign = 'center'; g.fillStyle = '#ff4d3a'; g.font = '900 54px "DejaVu Sans", monospace'; g.fillText(l1, 256, 92);
  g.fillStyle = '#ffd23f'; g.font = '900 86px "DejaVu Sans", monospace'; g.fillText(l2, 256, 200); scoreTex.needsUpdate = true; }
function crowdJump(t, amt) { for (const f of crowdFolks) f.position.y = f.userData.baseY ?? (f.userData.baseY = f.position.y), f.position.y = f.userData.baseY + Math.max(0, Math.sin(t * 9 + f.userData.ph)) * 0.35 * amt; }
function stageSet() {
  ground('#14151f');
  const st = box(14, 0.6, 6, '#1d2030', 0.08); st.position.set(0, 0.3, -1); scene.add(st);
  const pod = box(1.2, 1.4, 0.8, '#2b3a6b', 0.06); pod.position.set(1.4, 1.3, -1.6); scene.add(pod);
  const scr = canvasTex(1024, 576, () => {}); const sc = new THREE.Mesh(new THREE.PlaneGeometry(9, 5.06), new THREE.MeshBasicMaterial({ map: scr }));
  sc.position.set(0, 4.4, -3.9); scene.add(sc);
  for (const sd of [-1, 1]) { const sl = new THREE.SpotLight(0xfff0d0, 120, 25, Math.PI / 9, 0.4, 1.2); sl.position.set(4 * sd, 10, 5); sl.target.position.set(0, 0.6, 0); sl.castShadow = sd > 0; scene.add(sl, sl.target); }
  return scr;
}
function drawScreen(tex, big, small, bg = '#0d1b3e', fg = '#ffffff') { const g = tex.image.getContext('2d'); g.fillStyle = bg; g.fillRect(0, 0, 1024, 576);
  g.strokeStyle = '#ffd23f'; g.lineWidth = 14; g.strokeRect(14, 14, 996, 548); g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillStyle = fg; g.font = '900 210px "DejaVu Sans", sans-serif'; g.fillText(big, 512, 250); g.fillStyle = '#ffd23f'; g.font = '900 72px "DejaVu Sans", sans-serif'; g.fillText(small, 512, 440); tex.needsUpdate = true; }
// particles: rain / snow / confetti (deterministic in t)
function particles(n, kind, area) { const geo = new THREE.BufferGeometry(); const pos = new Float32Array(n * 3), base = [];
  for (let i = 0; i < n; i++) base.push([(rnd() - 0.5) * area.x, rnd() * area.y, (rnd() - 0.5) * area.z, rnd()]);
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const m = new THREE.PointsMaterial({ color: kind === 'rain' ? 0x9fb7ff : 0xffffff, size: kind === 'rain' ? 0.05 : 0.09, transparent: true, opacity: kind === 'rain' ? 0.7 : 0.95 });
  const p = new THREE.Points(geo, m); p.userData = { base, kind, area, center: area.c || V3(0, 0, 0) }; scene.add(p); return p; }
function updParticles(p, t) { const { base, kind, area, center } = p.userData, a = p.geometry.attributes.position, sp = kind === 'rain' ? 9 : 1.1;
  base.forEach((b, i) => { const y = ((b[1] - t * sp * (0.8 + b[3] * 0.4)) % area.y + area.y) % area.y;
    a.setXYZ(i, center.x + b[0] + (kind === 'snow' ? Math.sin(t + b[3] * 9) * 0.3 : 0), y, center.z + b[2]); }); a.needsUpdate = true; }
const confetti = []; function addConfetti(n, c) { const cols = ['#ffd23f', '#ff4d3a', '#2d6cdf', '#ffffff', '#3fd17a', '#e94e77'];
  for (let i = 0; i < n; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.12, 0.07), new THREE.MeshBasicMaterial({ color: cols[i % cols.length], side: THREE.DoubleSide }));
    m.userData = { x: c.x + (rnd() - 0.5) * 10, z: c.z + (rnd() - 0.5) * 6, s: 0.6 + rnd(), ph: rnd() * 10 }; scene.add(m); confetti.push(m); } }
function updConfetti(t, t0) { for (const m of confetti) { const u = m.userData, k = Math.max(0, t - t0); m.visible = t > t0;
  m.position.set(u.x + Math.sin(k * 2 + u.ph) * 0.4, 7.5 - ((k * u.s * 1.3) % 7.5), u.z); m.rotation.set(k * 4 + u.ph, k * 3, k * 2); } }
function trophy() { const g = new THREE.Group(), gold = new THREE.MeshStandardMaterial({ color: 0xf2c14e, metalness: 0.85, roughness: 0.25 });
  const base = box(0.34, 0.16, 0.34, '#2a2a2a', 0.03); g.add(base); const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.08, 0.35, 16), gold); stem.position.y = 0.25; g.add(stem);
  const cup = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.09, 0.32, 24), gold); cup.position.y = 0.55; g.add(cup);
  const b = new THREE.Mesh(new THREE.SphereGeometry(0.13, 20, 14), gold); b.position.y = 0.82; g.add(b);
  g.traverse((o) => { if (o.isMesh) o.castShadow = true; }); scene.add(g); return g; }
function poof(center) { const g = new THREE.Group(); const m = new THREE.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: 0.9 });
  for (let i = 0; i < 18; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.3 + rnd() * 0.35, 14, 10), m); s.userData.d = V3(rnd() - 0.5, rnd() * 0.8, rnd() - 0.5).normalize(); g.add(s); }
  g.position.copy(center); g.visible = false; scene.add(g); return g; }
function updPoof(g, t, t0) { const k = (t - t0) / 0.7; g.visible = k > 0 && k < 1; if (!g.visible) return; g.children.forEach((s) => s.position.copy(s.userData.d).multiplyScalar(0.3 + k * 1.4));
  g.children[0].material.opacity = 0.9 * (1 - k); }

// ------------------------------------------------------------------ cast
const TEAM = D.team || ['#1d428a', '#ffffff'];
const isDark = (h) => { const c = col(h); return c.r * 0.3 + c.g * 0.59 + c.b * 0.11 < 0.35; };
function hero(o = {}) { return makeChar({ face: faceTex, skin: D.skin, shirt: TEAM[0], pants: TEAM[0], trim: TEAM[1], number: D.number,
  numFg: isDark(TEAM[0]) ? '#ffffff' : '#111111', numBg: isDark(TEAM[0]) ? TEAM[1] : '#ffffff', ...o }); }

// ------------------------------------------------------------------ UI
const ui = { kick: document.getElementById('kicker'), title: document.getElementById('title'), pop: document.getElementById('pop') };
ui.kick.innerHTML = D.kicker ? `<span>${D.kicker}</span>` : '';
const TITLE_AT = 0.12;
function uiAt(t, popTxt, popOn, popT0) {
  const k = clamp01((t - DUR * TITLE_AT) / 0.25);
  ui.title.textContent = D.text || ''; ui.title.style.opacity = k; ui.title.style.transform = `scale(${0.6 + 0.4 * smooth(k) + (k >= 1 ? 0.015 * Math.sin(t * 5) : 0)}) rotate(-2deg)`;
  ui.kick.style.opacity = clamp01(t / 0.25);
  if (popOn) { const q = clamp01((t - popT0) / 0.15); ui.pop.textContent = popTxt; ui.pop.style.opacity = 1; ui.pop.style.transform = `scale(${0.4 + 0.6 * q + (q >= 1 ? 0.05 * Math.sin((t - popT0) * 14) : 0)})`; }
  else ui.pop.style.opacity = 0;
}
// camera: keyframes [{t (0..1 of DUR), p:[x,y,z], l:[x,y,z], fov}], smooth between, + handheld drift + kicks
let CAM = [], KICKS = [], CAMF = null;
function camAt(t) { if (CAMF) { const c = CAMF(t); CAM = [{ t: 0, ...c }]; } const u = t / DUR; let a = CAM[0], b = CAM[CAM.length - 1];
  for (let i = 0; i < CAM.length - 1; i++) if (u >= CAM[i].t && u <= CAM[i + 1].t) { a = CAM[i]; b = CAM[i + 1]; break; }
  const k = a === b ? 0 : smooth((u - a.t) / (b.t - a.t));
  const p = V3(...a.p).lerp(V3(...b.p), k), l = V3(...a.l).lerp(V3(...b.l), k);
  let kick = 0; for (const kt of KICKS) { const d = t - kt; if (d > 0 && d < 0.5) kick = Math.max(kick, Math.exp(-d * 8)); }
  p.add(V3(Math.sin(t * 1.3) * 0.05 + Math.sin(t * 77) * 0.05 * kick, Math.cos(t * 1.1) * 0.04 + Math.cos(t * 63) * 0.05 * kick, 0));
  camera.position.copy(p); camera.lookAt(l); camera.rotateZ(Math.sin(t * 0.6) * 0.012 + kick * 0.03);
  camera.fov = lerp(a.fov || 42, b.fov || 42, k) - 5 * kick; camera.updateProjectionMatrix(); }

// follow camera: frames two points (e.g. player + ball), slow orbit, distance grows with their spread
function follow(A, Bp, ang, dist = 4.5, h = 0.5, fov = 42) { const mid = A.clone().add(Bp).multiplyScalar(0.5).add(V3(0, -0.45, 0)), span = A.distanceTo(Bp); dist += 2.2;
  const d = Math.max(dist, span * 1.25 + 2.6); return { p: [mid.x + Math.sin(ang) * d, mid.y + h, mid.z + Math.cos(ang) * d], l: [mid.x, mid.y, mid.z], fov }; }
const headOf = (c) => c.head.getWorldPosition(new THREE.Vector3()).add(V3(0, 0.3 * c.root.scale.x, 0));
const X = D.extra || {};
// ------------------------------------------------------------------ beats
let render = () => {};
const B = {};
if (BEAT === 'hook') {
  timeOfDay('day'); townSet();
  const k = hero(); ball.visible = true;
  CAM = [{ t: 0, p: [0.3, 2.3, 2.9], l: [0, 2.2, 0], fov: 38 }, { t: 0.45, p: [2.2, 1.6, 4.4], l: [0, 1.4, 0], fov: 42 }, { t: 1, p: [-2.6, 0.7, 5.2], l: [0, 1.6, 0], fov: 44 }];
  ev(0.05, 'whoosh', -4); ev(DUR * 0.12, 'boom', -2);
  render = (t) => { pose(k, idle(t, { aR: [-2.9, -0.1], hx: -0.15, ry: Math.sin(t * 0.4) * 0.2 }));
    const h = handPos(k); ball.position.set(h.x, h.y + 0.28, h.z); ball.rotation.y = t * 14; };
} else if (BEAT === 'born') {
  timeOfDay('morning'); townSet({ noPalms: !!X.noPalms });
  const blanket = box(2.4, 0.06, 2, '#7fb7ff', 0.03); blanket.position.set(0, 0.03, 0.5); scene.add(blanket);
  const baby = hero({ scale: 0.42, headScale: 1.55, shirt: '#ffffff', pants: '#ffffff', trim: '#7fb7ff', number: null, shorts: true });
  ball.visible = true; ball.scale.setScalar(0.8);
  CAM = [{ t: 0, p: [0, 1.0, 5.5], l: [0, 0.6, 0.5], fov: 40 }, { t: 1, p: [1.2, 0.75, 2.4], l: [0, 0.6, 0.5], fov: 36 }];
  ev(0.1, 'pop', -6); ev(DUR * 0.5, 'bounce', -10); ev(DUR * 0.62, 'bounce', -12);
  render = (t) => { pose(baby, { ...sitPose(), z: 0.5, y: -0.16, hx: -0.15 + Math.sin(t * 2) * 0.08, aL: [-1.4 + Math.sin(t * 5) * 0.2, 0.3], aR: [-1.4 - Math.sin(t * 5) * 0.2, -0.3] });
    ball.position.set(0, 0.13 + Math.max(0, Math.sin(t * 2.6)) * 0.25, 1.05); ball.rotation.x = t * 3; };
} else if (BEAT === 'carwash') {
  const cw = carWashSet(false); townSet(); const cr = car(0, -1.6, '#d9352f'); cr.rotation.y = Math.PI / 2;
  const kid = hero({ scale: 0.72, shirt: '#ffffff', pants: '#3b5b8f', trim: '#ffffff', number: null, shorts: true, trimLines: false });
  const dad = makeChar({ skin: '#5a3a28', shirt: '#2f6db5', pants: '#2b2e36', trimLines: false, shorts: false, hair: '#15100c' });
  const sponge = box(0.22, 0.14, 0.14, '#ffd23f', 0.04); scene.add(sponge);
  const bucket = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.2, 0.4, 20), mat('#e94e77')); bucket.position.set(1.9, 0.2, 0.6); bucket.castShadow = true; scene.add(bucket);
  addBubbles(22, V3(0.2, 1.0, -1.6), 2.2);
  CAM = [{ t: 0, p: [5.2, 2.6, 6.8], l: [0.6, 1.0, -1.0], fov: 42 }, { t: 0.5, p: [4.6, 1.6, 2.8], l: [1.0, 1.0, -0.6], fov: 40 }, { t: 1, p: [1.8, 3.2, 8.0], l: [0, 1.0, -1.4], fov: 42 }];
  ev(0.1, 'whoosh', -10);
  render = (t) => { const u = t / DUR; const sky = u < 0.33 ? 'sunrise' : u < 0.66 ? 'day' : 'sunset'; timeOfDay(sky);
    sun.position.set(lerp(-14, 14, u), 6 + Math.sin(u * Math.PI) * 10, 8);
    const sc = Math.sin(t * 7);
    pose(kid, { x: 1.45, z: -0.6, ry: -Math.PI / 2, lean: 0.1, aR: [-1.3 + sc * 0.25, -0.4 + Math.cos(t * 7) * 0.25], eR: -0.7 + Math.cos(t * 7) * 0.45, aL: [-0.3, 0.2], eL: -0.6, kL: 0.25, kR: 0.15, dip: -0.05, hx: 0.1 + Math.sin(t * 1.3) * 0.1, hy: -Math.max(0, Math.sin(t * 0.9 - 0.6)) * 1.3, twist: -Math.max(0, Math.sin(t * 0.9 - 0.6)) * 0.35 });
    pose(dad, { x: -1.7, z: -1.2, ry: Math.PI / 2, lean: 0.25, aR: [-1.1 + Math.sin(t * 5 + 1) * 0.25, -0.3 + Math.cos(t * 5) * 0.2], eR: -0.8 + Math.sin(t * 5) * 0.4, aL: [-0.7, 0.3], eL: -0.9, kL: 0.35, kR: 0.35, dip: -0.08, hx: 0.15 });
    sponge.position.copy(handPos(kid)); updBubbles(t); };
} else if (BEAT === 'night') {
  timeOfDay('night'); townSet({ night: true }); carWashSet(true);
  const lamp = box(0.16, 4.6, 0.16, '#3a3f52', 0.03); lamp.position.set(2.6, 2.3, 1.2); scene.add(lamp);
  const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.22, 16, 12), new THREE.MeshBasicMaterial({ color: 0xffe6a8 })); bulb.position.set(2.6, 4.65, 1.2); scene.add(bulb);
  const pl = new THREE.PointLight(0xffd59a, 40, 12, 1.4); pl.position.set(2.6, 4.4, 1.2); pl.castShadow = true; scene.add(pl);
  const curb = box(8, 0.25, 0.5, '#6b6f7d', 0.03); curb.position.set(0, 0.12, 1.6); scene.add(curb);
  for (let i = 0; i < 6; i++) { const pd = new THREE.Mesh(new THREE.CircleGeometry(0.5 + rnd() * 0.7, 28), new THREE.MeshStandardMaterial({ color: 0x1b2550, roughness: 0.05, metalness: 0.6 }));
    pd.rotation.x = -Math.PI / 2; pd.position.set(-4 + i * 1.8, 0.02, 2.6 + (i % 2) * 0.9); pd.scale.y = 0.6; scene.add(pd); }
  const teen = hero({ scale: 0.92, shirt: '#2b2e36', pants: '#2b2e36', trim: '#2b2e36', number: null, sleeves: true, shorts: false, trimLines: false });
  const rain = particles(1600, 'rain', { x: 18, y: 9, z: 10, c: V3(0, 0, 1) });
  CAM = [{ t: 0, p: [-1.5, 3.2, 10.5], l: [1.2, 1.4, 1.4], fov: 42 }, { t: 1, p: [3.6, 1.5, 6.2], l: [1.4, 1.05, 1.7], fov: 36 }];
  render = (t) => { pose(teen, { ...sitPose({ hx: 0.55 + Math.sin(t * 0.8) * 0.03 }), x: 1.4, z: 1.75 });
    updParticles(rain, t); };
} else if (BEAT === 'game16') {
  timeOfDay('indoor'); const gy = gymSet({ paint: '#1f3b73', crowd: '#1f3b73' });
  const teen = hero({ scale: 0.95, shirt: '#1f3b73', pants: '#1f3b73', trim: '#f2c14e', number: null });
  const mom = makeChar({ scale: 0.88, skin: '#6b4430', shirt: '#9b59b6', pants: '#2b2e36', shorts: false, trimLines: false, long: true, sleeves: true });
  ball.visible = true;
  B.drive = 0.05 * DUR; B.jump = 0.32 * DUR; B.score = B.jump + 0.55; B.hug = 0.62 * DUR;
  CAM = [{ t: 0, p: [-3, 2.4, 7.5], l: [-1, 1.4, 0], fov: 44 }, { t: 0.3, p: [1.5, 2.4, 6.5], l: [3.8, 2.2, 0], fov: 42 }, { t: 0.55, p: [2, 2.6, 7], l: [4, 2.4, 0], fov: 42 },
    { t: 0.68, p: [1.2, 1.9, 4.6], l: [1.6, 1.4, 0.5], fov: 40 }, { t: 1, p: [2.6, 1.7, 3.0], l: [1.6, 1.5, 0.5], fov: 34 }];
  CAMF = (t) => { const x = t < B.jump ? lerp(-3.5, 3.6, smooth(clamp01((t - B.drive) / (B.jump - B.drive)))) : 4;
    if (t < B.hug - 0.3) return { p: [x - 2.6, 2.2, 6.2], l: [x + 0.8, t < B.jump ? 1.4 : 2.4, 0], fov: 44 };
    const k = smooth((t - B.hug + 0.3) / 1.2); return { p: [lerp(1.4, 2.2, k), lerp(2.2, 2.0, k), lerp(6.2, 4.8, k)], l: [1.7, 1.5, 0.5], fov: 40 }; };
  for (let i = 0; i < 4; i++) ev(B.drive + 0.3 + i * 0.32, 'bounce', -8);
  ev(B.jump - 0.15, 'squeak', -4); ev(B.score, 'swish', 2); ev(B.score + 0.05, 'crowd', -4);
  render = (t) => { const k = clamp01((t - B.drive) / (B.jump - B.drive));
    if (t < B.jump) { const x = lerp(-3.5, 3.6, smooth(k)); pose(teen, { ...dribble(t, { sp: 1 }), x, ry: Math.PI / 2 }); ball.position.copy(ballAtDribble(teen, t)); }
    else if (t < B.hug) { const j = clamp01((t - B.jump) / 0.7); pose(teen, { ...shootPose(j), x: lerp(3.6, 4.4, smooth(j)), ry: Math.PI / 2, aR: [lerp(-1, -3.0, smooth(j * 2)), -0.1], aL: [-0.6, 0.3] });
      ball.position.copy(t < B.jump + 0.3 ? handPos(teen) : t < B.score ? arc(handPos(teen), HOOP.clone().add(V3(0, 0.1, 0)), B.jump + 0.3, B.score - B.jump - 0.3, t) : V3(HOOP.x - (t - B.score) * 0.3, Math.max(0.16, HOOP.y - 4.9 * (t - B.score) ** 2), 0.1)); }
    else { const h = clamp01((t - B.hug) / 0.6); pose(teen, { x: 1.4, z: 0.5, ry: Math.PI / 2 - 0.6, hx: 0.5, lean: 0.25, aL: [-1.2 * h, 0.5 * h], aR: [-1.2 * h, -0.5 * h], eL: -1.4 * h, eR: -1.4 * h, kL: 0.15, kR: 0.2 }); ball.visible = t < B.hug + 0.4; }
    const mk = clamp01((t - B.hug + 0.6) / 0.8);
    pose(mom, mk <= 0 ? { x: -6, z: 2 } : { ...(mk < 1 ? walk(t, 0.8) : {}), x: lerp(-1.5, 1.95, smooth(mk)), z: 0.5 + 0.3 * (1 - mk), ry: -Math.PI / 2 + 0.6, lean: 0.12,
      aL: [-1.3 * smooth(mk), -0.6 * smooth(mk) + 0.1], aR: [-1.3 * smooth(mk), 0.6 * smooth(mk) - 0.1], eL: -1.5 * smooth(mk), eR: -1.5 * smooth(mk), hx: 0.2 });
    const pts = Math.min(17, Math.floor(t / (DUR * 0.55) * 17));
    setScore('KING HIGH', `${t >= B.score ? Math.max(pts, 17) : pts} PTS`); crowdJump(t, t > B.score && t < B.hug ? 1 : 0.1); };
} else if (BEAT === 'college') {
  timeOfDay('indoor'); gymSet({ paint: '#a6192e', crowd: '#a6192e' }); setScore('AZTECS', 'BLOCKED');
  const k = hero({ shirt: '#a6192e', pants: '#a6192e', trim: '#111111', number: D.number });
  const opp = makeChar({ skin: '#8a5a3c', shirt: '#e8eaef', pants: '#e8eaef', trim: '#50545f' }); ball.visible = true;
  B.up = 0.3 * DUR; B.block = B.up + 0.42;
  CAM = [{ t: 0, p: [-0.5, 1.6, 6.5], l: [2.6, 1.8, 0], fov: 44 }, { t: 0.4, p: [1.0, 1.0, 4.2], l: [3, 2.4, 0], fov: 38 }, { t: 1, p: [-1.5, 2.5, 6.8], l: [2.5, 2, 0], fov: 46 }];
  CAMF = (t) => follow(headOf(k), t < B.block ? headOf(opp) : ball.position, 0.35 + 0.1 * Math.sin(t * 0.5), 4.6, 0.3);
  KICKS = [B.block]; ev(B.up - 0.2, 'squeak', -4); ev(B.block, 'boom', 0); ev(B.block + 0.05, 'ooh', -2); ev(B.block + 0.9, 'bounce', -6);
  render = (t) => { const j = clamp01((t - B.up) / 0.8);
    pose(opp, t < B.up ? { ...dribble(t, { sp: 0.3 }), x: 1.8, ry: Math.PI / 2 } : { ...shootPose(j), x: 1.8, ry: Math.PI / 2 });
    const kj = clamp01((t - B.up - 0.12) / 0.8);
    pose(k, t < B.up ? { x: 3.2 + Math.sin(t * 3) * 0.25, ry: -Math.PI / 2, dip: -0.25, y: -0.05, kL: 0.8, kR: 0.8, lL: -0.35, lR: -0.35, lean: 0.25, aL: [-0.5, 1.1 + Math.sin(t * 6) * 0.1], aR: [-0.5, -1.1 - Math.sin(t * 6) * 0.1], eL: -0.5, eR: -0.5, lLz: 0.25, lRz: -0.25 } : { ...shootPose(kj), x: 3.0, ry: -Math.PI / 2, aR: [-3.0, -0.2], aL: [-1.0, 0.6] });
    if (t < B.up) ball.position.copy(ballAtDribble(opp, t));
    else if (t < B.up + 0.3) ball.position.copy(handPos(opp));
    else if (t < B.block) ball.position.copy(handPos(opp).lerp(handPos(k), clamp01((t - B.up - 0.3) / (B.block - B.up - 0.3))));
    else ball.position.copy(arc(handPos(k), V3(-6, 0.16, 3), B.block, 0.9, t)); crowdJump(t, t > B.block ? 1 : 0.1); };
} else if (BEAT === 'draft') {
  timeOfDay('indoor'); const scr = stageSet();
  const k = hero({ shirt: '#1d1f26', pants: '#1d1f26', trim: '#ffffff', number: null, sleeves: true, shorts: false });
  const pf = poof(V3(0, 1.6, 0.4)); addConfetti(60, V3(0, 0, -1));
  B.walk = 0.05 * DUR; B.at = 0.35 * DUR; B.trade = 0.55 * DUR; B.claw = 0.78 * DUR;
  CAM = [{ t: 0, p: [0, 2.2, 9], l: [0, 2.4, -1], fov: 44 }, { t: 0.5, p: [0.8, 1.6, 5.2], l: [0, 1.7, 0], fov: 40 }, { t: 0.75, p: [-0.6, 1.9, 4.4], l: [0, 1.8, 0], fov: 38 }, { t: 1, p: [0.7, 2.5, 5.0], l: [0, 2.0, 0.4], fov: 38 }];
  KICKS = [B.trade]; ev(B.at, 'ding', -2); ev(B.trade, 'boom', -2); ev(B.trade + 0.05, 'pop', 0); ev(B.claw, 'riser', -4); ev(B.claw + 0.6, 'pop', -2);
  render = (t) => { const w = clamp01((t - B.walk) / (B.at - B.walk));
    if (t < B.at) pose(k, { ...walk(t, 0.8), x: lerp(-4.5, 0, smooth(w)), z: 0.4, ry: Math.PI / 2 * (1 - smooth(clamp01((w - 0.8) / 0.2))) , y: 0.6 });
    else pose(k, { ...idle(t), y: 0.6, z: 0.4, aR: t > B.claw && X.claw !== false ? [-0.9, -1.35 - Math.sin(t * 10) * 0.12] : [0, -0.1], aL: t > B.claw && X.claw !== false ? [-0.9, 1.35 + Math.sin(t * 10) * 0.12] : [0, 0.1] });
    if (t >= B.trade && !k.swapped) { k.swapped = true; k.root.traverse((o) => { if (o.isMesh && o.material && o.material.color) {
      if (o.material.color.getHexString() === '1d1f26') o.material = mat(TEAM[0]); } }); k.numMat.map = numberTex(D.number ?? 2, isDark(TEAM[0]) ? '#ffffff' : '#111111', TEAM[1]); k.numMat.needsUpdate = true; }
    if (t >= B.trade) for (const m of k.torso.children) if (m.isMesh && m.geometry.parameters?.width === 0.06) m.material = mat(TEAM[1]);
    const hs = t > B.claw && X.claw !== false ? 1 + 1.6 * smooth((t - B.claw) / 0.5) : 1; for (const a of k.arms) a.userData.handMesh.scale.setScalar(hs);
    if (t < B.trade) drawScreen(scr, t < B.at ? (X.year || '2011') : (X.pick || 'PICK 15'), t < B.at ? 'NBA DRAFT' : (X.by || 'INDIANA'));
    else drawScreen(scr, 'TRADED!', X.to || 'TO SAN ANTONIO', TEAM[0], TEAM[1]);
    updPoof(pf, t, B.trade); updConfetti(t, B.trade); };
} else if (BEAT === 'trophy') {
  timeOfDay('indoor'); gymSet({ paint: '#111111', crowd: '#c4ced4' }); setScore('CHAMPS', 'FINALS MVP');
  const k = hero(); const tr = trophy(); addConfetti(140, V3(0, 0, 0));
  CAM = [{ t: 0, p: [0.5, 0.6, 4.2], l: [0, 2.4, 0], fov: 46 }, { t: 0.6, p: [-2.4, 0.9, 3.6], l: [0, 2.3, 0], fov: 42 }, { t: 1, p: [-3.2, 2.5, 5.5], l: [0, 2.0, 0], fov: 44 }];
  ev(0.1, 'airhorn', -4); ev(0.15, 'crowd', -2); ev(DUR * 0.5, 'crowd', -6);
  CAMF = (t) => follow(headOf(k).add(V3(0, -0.6, 0)), headOf(k).add(V3(0, 0.6, 0)), -0.5 + t * 0.18, 4.4, -0.6, 40);
  render = (t) => { const lift = smooth(t / 0.8); pose(k, { ...idle(t), y: Math.abs(Math.sin(t * 3)) * 0.14, kL: 0.15 + Math.abs(Math.cos(t * 3)) * 0.4, kR: 0.15 + Math.abs(Math.cos(t * 3)) * 0.4, eL: -0.25, eR: -0.25, aL: [-2.9 * lift, 0.15], aR: [-2.9 * lift, -0.15], hx: -0.08 * lift, ry: Math.sin(t * 0.5) * 0.3 });
    const h = handPos(k, 0).add(handPos(k, 1)).multiplyScalar(0.5); tr.position.set(h.x, h.y + 0.05, h.z); tr.rotation.y = Math.sin(t) * 0.3;
    updConfetti(t, 0); crowdJump(t, 1); };
} else if (BEAT === 'claw') {
  timeOfDay('indoor'); gymSet({ paint: '#111111', crowd: '#c4ced4' }); setScore('DEFENSE', 'LOCKED');
  const k = hero(); const opp = makeChar({ skin: '#c99a74', shirt: '#e8eaef', pants: '#e8eaef', trim: '#50545f' }); ball.visible = true;
  B.grow = 0.2 * DUR; B.swat = 0.5 * DUR;
  CAM = [{ t: 0, p: [0.5, 1.6, 6], l: [1.5, 1.5, 0], fov: 44 }, { t: 0.45, p: [1.2, 1.3, 3.6], l: [1.6, 1.6, 0], fov: 38 }, { t: 1, p: [-1.5, 2.2, 6.2], l: [1.5, 1.6, 0], fov: 46 }];
  CAMF = (t) => follow(headOf(k), headOf(opp), 0.15 + 0.25 * Math.sin(t * 0.4), 5.6, 0.5, 44);
  KICKS = [B.swat]; ev(B.grow, 'riser', -4); ev(B.swat, 'boom', 0); ev(B.swat + 0.05, 'pop', 0); ev(B.swat + 0.1, 'ooh', -2);
  render = (t) => { const hs = 1 + 2.2 * smooth((t - B.grow) / 0.8) - 1.2 * smooth((t - B.swat - 1.2) / 0.8);
    for (const a of k.arms) a.userData.handMesh.scale.setScalar(hs);
    pose(opp, { ...dribble(t, { sp: 0.25 }), x: 0.4, ry: Math.PI / 2 });
    pose(k, t < B.swat ? { x: 2.3 + Math.sin(t * 2.6) * 0.3, ry: -Math.PI / 2, dip: -0.25, y: -0.05, kL: 0.85, kR: 0.85, lL: -0.35, lR: -0.35, lean: 0.25, lLz: 0.3, lRz: -0.3, aL: [-0.6, 1.2 + Math.sin(t * 6) * 0.15], aR: [-0.6, -1.2 - Math.sin(t * 6) * 0.15], eL: -0.4, eR: -0.4 }
      : { x: 2.1, ry: -Math.PI / 2, lean: 0.35, aR: [-1.6, -0.2], eR: -0.1, aL: [-0.5, 0.6], eL: -0.6, dip: -0.15, kL: 0.5, kR: 0.2, lL: -0.4 });
    ball.position.copy(t < B.swat - 0.2 ? ballAtDribble(opp, t) : t < B.swat ? ballAtDribble(opp, B.swat - 0.2) : arc(ballAtDribble(opp, B.swat - 0.2), V3(-8, 0.16, 4), B.swat, 1.0, t));
    crowdJump(t, t > B.swat ? 1 : 0.1); uiPop = t > B.swat && t < B.swat + 1.1 ? ['CLAW!', B.swat] : null; };
} else if (BEAT === 'bounce') {
  timeOfDay('indoor'); gymSet({ paint: TEAM[0], crowd: TEAM[0] }); setScore('GAME 7', '90 - 90');
  const k = hero(); const opp = makeChar({ scale: 1.08, skin: '#3e2417', shirt: '#e8eaef', pants: '#e8eaef', trim: '#50545f' });
  addConfetti(120, V3(2, 0, 0)); ball.visible = true;
  B.shot = 0.18 * DUR; B.rel = B.shot + 0.45; B.hit = B.rel + 0.85; const bT = [0, 0.55, 1.0, 1.35, 1.62].map((d) => B.hit + d); B.in = bT[4] + 0.25;
  const start = V3(2.4, 0, 3.1);
  CAM = [{ t: 0, p: [-0.6, 2.0, 6.8], l: [3.4, 2.2, 0.5], fov: 44 }, { t: (B.hit - 0.2) / DUR, p: [1.6, 2.6, 4.2], l: [HOOP.x, HOOP.y, 0], fov: 40 },
    { t: (B.hit + 0.3) / DUR, p: [HOOP.x - 1.6, HOOP.y + 0.2, 1.2], l: [HOOP.x, HOOP.y, 0], fov: 32 }, { t: (B.in) / DUR, p: [HOOP.x - 1.7, HOOP.y + 0.1, 1.3], l: [HOOP.x, HOOP.y - 0.2, 0], fov: 32 },
    { t: Math.min(0.98, (B.in + 0.8) / DUR), p: [-0.2, 1.4, 6.0], l: [2.2, 1.0, 2.2], fov: 42 }, { t: 1, p: [0.4, 1.2, 5.6], l: [2.2, 1.0, 2.6], fov: 40 }];
  CAMF = (t) => { if (t < B.hit - 0.15) return follow(headOf(k), ball.position.clone(), 1.05 + 0.12 * Math.sin(t * 0.6), 4.6, 0.3, 42);
    if (t < B.in + 0.35) return { p: [HOOP.x - 1.6, HOOP.y + 0.25, 1.25], l: [HOOP.x, HOOP.y - 0.05, 0], fov: 32 };
    const h = headOf(k); const q = smooth((t - B.in - 0.35) / 1.0);
    return { p: [h.x + lerp(3.4, 2.6, q), h.y + 0.5, h.z - lerp(1.2, 1.9, q) + 4.6], l: [h.x, h.y - 0.6, h.z], fov: 44 }; };
  KICKS = [B.in]; ev(B.shot, 'squeak', -4); ev(B.rel, 'whoosh', -6);
  bT.slice(0, 4).forEach((x) => ev(x, 'rim', -3)); ev(B.in, 'swish', 3); ev(B.in + 0.05, 'airhorn', -2); ev(B.in + 0.1, 'crowd', 0);
  const rimPts = [V3(HOOP.x - 0.2, HOOP.y + 0.12, 0.05), V3(HOOP.x + 0.22, HOOP.y + 0.12, -0.04), V3(HOOP.x - 0.12, HOOP.y + 0.12, 0.1), V3(HOOP.x + 0.1, HOOP.y + 0.12, -0.08), V3(HOOP.x, HOOP.y + 0.1, 0)];
  render = (t) => { const j = clamp01((t - B.shot) / 0.9);
    pose(k, t < B.in + 0.3 ? { ...shootPose(j), x: start.x - j * 0.5, z: start.z, ry: Math.atan2(HOOP.x - start.x, -start.z) , lean: -0.25 * smooth(j * 2) }
      : { x: start.x - 0.5, z: start.z, ry: 0.6, y: -0.5, dip: -0.08, lL: -1.35, lR: -1.1, kL: 2.0, kR: 1.8, lean: 0.4, aL: [-0.9, 0.5], aR: [-0.9, -0.5], eL: -0.9, eR: -0.9, hx: -0.35 + Math.sin(t * 4) * 0.05 });
    pose(opp, { ...shootPose(clamp01((t - B.shot - 0.1) / 0.9)), x: start.x + 0.9, z: start.z - 0.9, ry: Math.atan2(start.x - start.x - 0.9, 0.9) - 0.3, aR: [-3.0, 0], aL: [-2.4, 0.4] });
    if (t < B.rel) ball.position.copy(handPos(k));
    else if (t < bT[0]) ball.position.copy(arc(handPos(k), rimPts[0], B.rel, bT[0] - B.rel, t));
    else { let i = 0; while (i < 3 && t >= bT[i + 1]) i++;
      if (t < bT[4]) ball.position.copy(arc(rimPts[i], rimPts[i + 1], bT[i], bT[i + 1] - bT[i], t));
      else ball.position.copy(V3(HOOP.x, Math.max(0.16, HOOP.y + 0.1 - 4.9 * (t - bT[4]) ** 2 - 0.4 * (t - bT[4])), 0)); }
    let n = 0; bT.slice(0, 4).forEach((x) => { if (t >= x) n++; });
    uiPop = t >= bT[0] && t < B.in ? [String(n), bT[n - 1]] : t >= B.in && t < B.in + 1.2 ? ['IT DROPS!', B.in] : null;
    updConfetti(t, B.in); crowdJump(t, t > B.in ? 1 : 0.15); setScore('GAME 7', t > B.in ? '92 - 90' : '90 - 90'); };
} else if (BEAT === 'score') {
  timeOfDay('indoor'); gymSet({ paint: TEAM[0], crowd: TEAM[0] });
  const k = hero(); ball.visible = true; const shots = [0.08, 0.38, 0.68].map((u) => u * DUR), spots = [V3(0.2, 0, 2.2), V3(-0.4, 0, -1.6), V3(0.6, 0, 0.4)];
  CAM = [{ t: 0, p: [-3.5, 2.0, 5.5], l: [1.5, 2, 0], fov: 44 }, { t: 0.5, p: [-2.0, 1.4, -4.5], l: [1.5, 2, 0], fov: 44 }, { t: 1, p: [-4.2, 2.6, 2.5], l: [1.8, 2, 0], fov: 46 }];
  CAMF = (t) => follow(headOf(k), ball.position.clone().max(V3(-99, 1.2, -99)), -0.45 + t * 0.12, 5.0, 0.4, 44);
  shots.forEach((s) => { ev(s + 0.35, 'whoosh', -8); ev(s + 1.25, 'swish', 0); ev(s + 1.3, 'crowd', -8); });
  render = (t) => { let i = 0; while (i < 2 && t >= shots[i + 1]) i++; const s = shots[i], p = spots[i], j = clamp01((t - s) / 0.9);
    pose(k, { ...shootPose(j), x: p.x, z: p.z, ry: Math.atan2(HOOP.x - p.x, -p.z) });
    const rel = s + 0.35, hit = s + 1.25;
    ball.position.copy(t < rel ? handPos(k) : t < hit ? arc(handPos(k), HOOP.clone().add(V3(0, 0.1, 0)), rel, hit - rel, t) : V3(HOOP.x, Math.max(0.16, HOOP.y - 4.9 * (t - hit) ** 2), 0));
    setScore(...(X.sb || ['2025-26', '27.9 PPG'])); crowdJump(t, 0.6); };
} else if (BEAT === 'italy') {
  // age 6, Italy: terracotta piazza, bell tower, cypresses, a church-playground hoop; kid shooting for hours
  timeOfDay('day'); ground('#cdb998');
  const pal = [['#e8a56b', '#b5532e'], ['#f2d0a4', '#a8452a'], ['#d9825b', '#8f3b22'], ['#f0e0b8', '#b5532e']];
  for (let i = 0; i < 8; i++) { const p = pal[i % 4]; house(-16 + i * 4.6, -9 - (i % 2) * 1.5, p[0], p[1], 1.05 + (i % 3) * 0.12); }
  const tower = box(1.6, 8, 1.6, '#e9d6b0', 0.05); tower.position.set(-4.5, 4, -6.5); scene.add(tower);
  const tr = new THREE.Mesh(new THREE.ConeGeometry(1.25, 1.8, 4), mat('#a8452a')); tr.position.set(-4.5, 8.9, -6.5); tr.rotation.y = Math.PI / 4; scene.add(tr);
  const bell = box(0.8, 0.9, 0.2, '#3b2a1a', 0.1); bell.position.set(-4.5, 6.8, -5.69); scene.add(bell);
  for (let i = 0; i < 7; i++) { const c = new THREE.Mesh(new THREE.ConeGeometry(0.45, 3.4, 10), mat('#2f5d34')); c.position.set(-12 + i * 3.8, 1.7, -4.8 - (i % 2)); c.castShadow = true; scene.add(c); }
  const fount = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.2, 0.5, 24), mat('#d8cdb8')); fount.position.set(-2.6, 0.25, -1.6); scene.add(fount);
  const H2 = V3(3.6, 2.6, -0.2), steel = mat('#5f6b7a', 0.4);
  const pole = box(0.18, 3.0, 0.18, steel, 0.04); pole.position.set(H2.x + 1.0, 1.5, H2.z); scene.add(pole);
  const bb = box(0.08, 0.8, 1.3, '#f4f4f4', 0.02); bb.position.set(H2.x + 0.35, H2.y + 0.35, H2.z); scene.add(bb);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(0.2, 0.02, 8, 30), mat('#ff5a1f', 0.4)); rim.rotation.x = Math.PI / 2; rim.position.copy(H2); scene.add(rim);
  const kid = hero({ scale: 0.6, shirt: '#ffffff', pants: '#2a5db0', trim: '#2a5db0', number: null }); ball.visible = true; ball.scale.setScalar(0.8);
  const dad = makeChar({ skin: '#5a3a28', shirt: '#7a2e8f', pants: '#2b2e36', shorts: false, trimLines: false, hair: '#15100c' });
  const shots = [0.1, 0.42, 0.72].map((u) => u * DUR), spots = [V3(1.3, 0, 0.6), V3(0.8, 0, -1.2), V3(1.6, 0, 1.4)];
  shots.forEach((s2) => { ev(s2 + 0.3, 'whoosh', -10); ev(s2 + 1.2, 'swish', -2); ev(s2 + 1.25, 'pop', -12); });
  CAMF = (t) => follow(headOf(kid).add(V3(0, -0.3, 0)), H2.clone(), 0.3 + t * 0.06, 3.2, 0.4, 46);
  render = (t) => { let i = 0; while (i < 2 && t >= shots[i + 1]) i++; const s2 = shots[i], p = spots[i], j = clamp01((t - s2) / 0.9);
    pose(kid, { ...shootPose(j), x: p.x, z: p.z, ry: Math.atan2(H2.x - p.x, H2.z - p.z) });
    const rel = s2 + 0.3, hit = s2 + 1.2;
    ball.position.copy(t < rel ? handPos(kid) : t < hit ? arc(handPos(kid), H2.clone().add(V3(0, 0.1, 0)), rel, hit - rel, t) : V3(H2.x, Math.max(0.13, H2.y - 4.9 * (t - hit) ** 2), H2.z));
    pose(dad, { ...idle(t), x: -1.2, z: 1.2, ry: 0.9, aL: [-1.2, -0.3 + Math.sin(t * 9) * 0.25], aR: [-1.2, 0.3 - Math.sin(t * 9) * 0.25], eL: -1.3, eR: -1.3 }); };
} else if (BEAT === 'rings') {
  // rings appear one at a time on pedestals; the hero celebrates
  timeOfDay('indoor'); gymSet({ paint: TEAM[0], crowd: TEAM[0] });
  const k = hero(); const n = X.count || 3, years = X.years || [];
  const cups = [], plates = [];
  for (let i = 0; i < n; i++) { const pd = box(0.7, 1.0, 0.7, '#1b1b28', 0.05); const x = -1.6 + i * (3.2 / Math.max(1, n - 1 || 1)) * (n > 1 ? 1 : 0); pd.position.set(x, 0.5, 1.6); scene.add(pd);
    const c = trophy(); c.position.set(x, 1.08, 1.6); c.scale.setScalar(1.6); cups.push(c);
    const pt = canvasTex(256, 96, (g) => { g.fillStyle = '#1b1b28'; g.fillRect(0, 0, 256, 96); g.fillStyle = '#ffd23f'; g.font = '900 64px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(String(years[i] || ''), 128, 52); });
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(0.62, 0.23), new THREE.MeshBasicMaterial({ map: pt })); pl.position.set(x, 0.6, 1.96); scene.add(pl); plates.push(pl); }
  const at = cups.map((_, i) => DUR * (0.12 + 0.22 * i)); at.forEach((a) => { ev(a, 'pop', 0); ev(a + 0.02, 'ding', -4); });
  addConfetti(120, V3(0, 0, 0)); ev(at[n - 1] + 0.3, 'crowd', -2); ev(at[n - 1] + 0.3, 'airhorn', -6);
  CAMF = (t) => follow(headOf(k), V3(0, 1.2, 1.6), 0.2 * Math.sin(t * 0.35), 4.4, 0.4, 44);
  render = (t) => { cups.forEach((c, i) => { const q = clamp01((t - at[i]) / 0.35); c.scale.setScalar(1.6 * (q < 1 ? smooth(q) * 1.15 : 1 + 0.04 * Math.sin((t - at[i]) * 6))); c.rotation.y = t * 1.2 + i; plates[i].visible = q > 0.5; });
    const all = t > at[n - 1] + 0.2;
    pose(k, all ? { ...cheer(t), z: -0.4 } : { ...idle(t), z: -0.4, aR: [-0.9, -0.3], eR: -1.2 });
    setScore(X.sb ? X.sb[0] : 'CHAMPS', `${cups.filter((_, i) => t >= at[i]).length} ${X.unit || 'RINGS'}`); updConfetti(t, at[n - 1] + 0.2); crowdJump(t, all ? 1 : 0.2); };
} else if (BEAT === 'micdrop') {
  // last game: one more fadeaway, then center court: the mic drop
  timeOfDay('indoor'); gymSet({ paint: TEAM[0], crowd: TEAM[0] });
  const k = hero(); ball.visible = true; addConfetti(140, V3(0, 0, 0));
  const mic = new THREE.Group(); const mh = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.03, 0.26, 12), mat('#1d1f26', 0.3)); mh.position.y = -0.1;
  const mb = new THREE.Mesh(new THREE.SphereGeometry(0.07, 14, 10), mat('#9aa3b5', 0.3)); mb.position.y = 0.06; mic.add(mh, mb); mic.traverse((o) => { if (o.isMesh) o.castShadow = true; }); scene.add(mic);
  B.shot = 0.05 * DUR; B.hit = B.shot + 1.25; B.walk = B.hit + 0.4; B.talk = 0.5 * DUR; B.drop = 0.74 * DUR;
  const spot = new THREE.SpotLight(0xfff3d6, 260, 22, Math.PI / 12, 0.35, 1.2); spot.position.set(0, 12, 2); spot.target.position.set(0, 0, 0); spot.castShadow = true; scene.add(spot, spot.target);
  ev(B.shot + 0.35, 'whoosh', -8); ev(B.hit, 'swish', 2); ev(B.hit + 0.05, 'crowd', -2); ev(B.drop + 0.55, 'thud', 0); ev(B.drop + 0.6, 'boom', -2); ev(B.drop + 0.7, 'crowd', 0); KICKS = [B.drop + 0.55];
  CAMF = (t) => t < B.walk ? follow(headOf(k), ball.position.clone().max(V3(-99, 1.2, -99)), -0.3, 4.6, 0.4, 44)
    : (() => { const h = headOf(k), q = smooth((t - B.walk) / 2.5); return { p: [h.x + lerp(1.2, 0.8, q), h.y + lerp(0.2, -0.2, q), h.z + lerp(5.4, 4.0, q)], l: [h.x, h.y - lerp(0.7, 0.45, q), h.z], fov: lerp(44, 40, q) }; })();
  render = (t) => { const p0 = V3(1.6, 0, 1.4);
    if (t < B.walk) { const j = clamp01((t - B.shot) / 0.9); pose(k, { ...shootPose(j), x: p0.x - j * 0.3, z: p0.z, ry: Math.atan2(HOOP.x - p0.x, -p0.z), lean: -0.2 * smooth(j * 2) });
      const rel = B.shot + 0.35; ball.position.copy(t < rel ? handPos(k) : t < B.hit ? arc(handPos(k), HOOP.clone().add(V3(0, 0.1, 0)), rel, B.hit - rel, t) : V3(HOOP.x, Math.max(0.16, HOOP.y - 4.9 * (t - B.hit) ** 2), 0)); mic.visible = false; }
    else { ball.visible = false; const w = clamp01((t - B.walk) / Math.max(0.3, B.talk - B.walk));
      const talking = t < B.drop, letGo = t > B.drop + 0.35;
      pose(k, w < 1 ? { ...walk(t, 0.7), x: lerp(p0.x - 0.3, 0, smooth(w)), z: lerp(p0.z, 0, smooth(w)), ry: lerp(1.2, 0, smooth(w)), aR: [-1.4, -0.2], eR: -1.6 }
        : { ...idle(t), aR: talking ? [-1.35, -0.25] : [lerp(-1.35, -0.2, smooth((t - B.drop) / 0.5)), -0.5], eR: talking ? -1.75 : -0.3, aL: [-0.3 + Math.sin(t * 3) * 0.2 * (talking ? 1 : 0), 0.3], eL: -0.8, hx: talking ? -0.05 + Math.sin(t * 7) * 0.04 : 0.15 });
      mic.visible = true;
      if (!letGo) { const hp = handPos(k); mic.position.copy(hp).add(V3(0, 0.18, 0)); mic.rotation.set(0.3, 0, 0); }
      else { const d2 = t - B.drop - 0.35, y0 = handPos(k).y; mic.position.set(mic.position.x, Math.max(0.08, 1.1 - 4.9 * d2 * d2), mic.position.z); mic.rotation.z = d2 > 0.2 ? Math.PI / 2 : d2 * 6; } }
    updConfetti(t, B.drop + 0.6); crowdJump(t, t > B.hit && t < B.walk + 0.5 ? 1 : t > B.drop + 0.6 ? 1 : 0.15);
    setScore(...(X.sb || ['FINAL GAME', '60 PTS']));
    uiPop = t > B.drop + 0.5 ? [X.pop || 'MAMBA OUT', B.drop + 0.5] : null; };
} else if (BEAT === 'oscar') {
  timeOfDay('indoor'); const scr = stageSet(); drawScreen(scr, X.big || 'WINNER', X.small || 'BEST ANIMATED SHORT', '#2a1a05', '#ffd23f');
  const k = hero({ shirt: '#111111', pants: '#111111', trim: '#111111', number: null, sleeves: true, shorts: false, trimLines: false });
  const bowt = box(0.28, 0.12, 0.06, '#111111', 0.03); k.torso.add(bowt); bowt.position.set(0, 0.74, 0.21);
  const collar = box(0.3, 0.26, 0.04, '#f4f4f4', 0.02); k.torso.add(collar); collar.position.set(0, 0.62, 0.2);
  const gold = new THREE.MeshStandardMaterial({ color: 0xf2c14e, metalness: 0.9, roughness: 0.2 });
  const aw = new THREE.Group(); const base = box(0.16, 0.12, 0.16, '#1b1b1b', 0.02); aw.add(base);
  const body = new THREE.Mesh(new THREE.CapsuleGeometry(0.045, 0.26, 6, 12), gold); body.position.y = 0.24; aw.add(body);
  const hd2 = new THREE.Mesh(new THREE.SphereGeometry(0.05, 14, 10), gold); hd2.position.y = 0.44; aw.add(hd2); aw.traverse((o) => { if (o.isMesh) o.castShadow = true; }); scene.add(aw);
  addConfetti(90, V3(0, 0, -1)); ev(0.15, 'crowd', -2); ev(DUR * 0.35, 'ding', -4); ev(DUR * 0.4, 'crowd', -4);
  CAM = [{ t: 0, p: [0, 2.6, 8.5], l: [0, 2.2, -1], fov: 44 }, { t: 0.55, p: [1.3, 1.5, 4.0], l: [0, 1.9, 0.4], fov: 38 }, { t: 1, p: [-1.0, 1.4, 3.4], l: [0, 2.0, 0.4], fov: 36 }];
  render = (t) => { const lift = smooth((t - DUR * 0.3) / 0.6);
    pose(k, { ...idle(t), y: 0.6, z: 0.4, aR: [lerp(-0.8, -2.9, lift), -0.15], eR: lerp(-1.4, -0.15, lift), aL: [-0.4, 0.3], eL: -0.7, hx: -0.1 * lift });
    const h = handPos(k); aw.position.set(h.x, h.y - 0.05, h.z); updConfetti(t, DUR * 0.3); };
} else if (BEAT === 'banners') {
  // both jersey numbers rise into the rafters
  timeOfDay('indoor'); gymSet({ paint: TEAM[0], crowd: TEAM[0] });
  const k = hero({ shirt: '#111111', pants: '#111111', trim: '#111111', number: null, sleeves: true, shorts: false, trimLines: false });
  const nums = X.numbers || [8, 24], bans = nums.map((n, i) => { const tx = canvasTex(256, 384, (g) => { g.fillStyle = TEAM[0]; g.fillRect(0, 0, 256, 384);
      g.strokeStyle = TEAM[1]; g.lineWidth = 14; g.strokeRect(10, 10, 236, 364); g.fillStyle = TEAM[1]; g.font = '900 170px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(String(n), 128, 200); });
    const b = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 2.4), new THREE.MeshStandardMaterial({ map: tx, roughness: 0.7, side: THREE.DoubleSide })); b.castShadow = true; scene.add(b); return b; });
  ev(0.2, 'riser', -4); ev(DUR * 0.62, 'crowd', -2); ev(DUR * 0.62, 'ding', -4);
  CAM = [{ t: 0, p: [0.6, 1.3, 5.2], l: [0, 1.7, 0], fov: 42 }, { t: 0.55, p: [1.2, 1.0, 5.6], l: [0, 4.2, -2.0], fov: 46 }, { t: 1, p: [0.2, 1.6, 7.2], l: [0, 5.6, -3.4], fov: 48 }];
  render = (t) => { const u = smooth(t / (DUR * 0.62));
    bans.forEach((b, i) => { b.position.set(-1.1 + i * 2.2, lerp(1.4, 7.2, u), lerp(-1.2, -3.6, u)); b.rotation.y = Math.sin(t * 0.8 + i) * 0.06; });
    pose(k, { ...idle(t), z: 0.6, hx: lerp(0, -0.7, u), aR: [-0.9, -0.5], eR: -1.6, aL: [0, 0.12] }); crowdJump(t, t > DUR * 0.62 ? 0.8 : 0.1); setScore(...(X.sb || ['FOREVER', '8 & 24'])); };
} else if (BEAT === 'sunset') {
  // quiet tribute: empty outdoor court at golden hour, a ball at center court. No characters, no jokes.
  timeOfDay('sunset'); townSet({ night: false, noTraffic: true });
  const court = new THREE.Mesh(new THREE.PlaneGeometry(12, 8), mat(TEAM[0], 0.8)); court.rotation.x = -Math.PI / 2; court.position.set(1.5, 0.02, 1); court.receiveShadow = true; scene.add(court);
  const ring = new THREE.Mesh(new THREE.RingGeometry(1.0, 1.08, 48), new THREE.MeshBasicMaterial({ color: TEAM[1] })); ring.rotation.x = -Math.PI / 2; ring.position.set(1.5, 0.03, 1); scene.add(ring);
  const steel = mat('#5f6b7a', 0.4); const pole = box(0.22, 3.6, 0.22, steel, 0.04); pole.position.set(HOOP.x + 1.4, 1.8, 1); scene.add(pole);
  const bb = box(0.1, 1.1, 1.8, '#ffffff', 0.03); bb.position.set(HOOP.x + 0.42, 3.45, 1); scene.add(bb);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.025, 10, 40), mat('#ff5a1f', 0.4)); rim.rotation.x = Math.PI / 2; rim.position.set(HOOP.x, HOOP.y, 1); scene.add(rim);
  ball.visible = true; ball.position.set(1.5, 0.16, 1);
  const nums = X.numbers || [];
  nums.forEach((n, i) => { const tx = canvasTex(256, 384, (g) => { g.fillStyle = TEAM[0]; g.fillRect(0, 0, 256, 384); g.strokeStyle = TEAM[1]; g.lineWidth = 14; g.strokeRect(10, 10, 236, 364);
      g.fillStyle = TEAM[1]; g.font = '900 170px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(String(n), 128, 200); });
    const b = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 1.8), new THREE.MeshStandardMaterial({ map: tx, side: THREE.DoubleSide })); b.position.set(-1.2 + i * 1.6, 5.2, -4.5); scene.add(b);
    TICK.push((t) => { b.rotation.y = Math.sin(t * 0.6 + i) * 0.08; }); });
  sun.position.set(-20, 4, -30);
  CAM = [{ t: 0, p: [-2.5, 1.0, 7.5], l: [1.5, 0.8, 0.5], fov: 42 }, { t: 1, p: [0.2, 0.45, 3.3], l: [1.5, 0.5, 0.8], fov: 36 }];
  render = (t) => { ball.rotation.y = t * 0.1; };
} else if (BEAT === 'toronto') {
  timeOfDay('snow'); townSet({ snow: true }); const snow = particles(1400, 'snow', { x: 22, y: 10, z: 14, c: V3(1, 0, 0) });
  const court = new THREE.Mesh(new THREE.PlaneGeometry(10, 7), mat('#3a4a6a', 0.8)); court.rotation.x = -Math.PI / 2; court.position.set(2, 0.02, 0); court.receiveShadow = true; scene.add(court);
  const steel = mat('#9aa3b5', 0.35); const pole = box(0.25, 3.6, 0.25, steel, 0.04); pole.position.set(HOOP.x + 1.4, 1.8, 0); scene.add(pole);
  const bb = box(0.1, 1.1, 1.8, '#ffffff', 0.03); bb.position.set(HOOP.x + 0.42, 3.45, 0); scene.add(bb);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.025, 10, 40), mat('#ff5a1f', 0.4)); rim.rotation.x = Math.PI / 2; rim.position.copy(HOOP); scene.add(rim);
  const lamp = new THREE.PointLight(0xffd59a, 30, 14, 1.4); lamp.position.set(1, 5, 3); lamp.castShadow = true; scene.add(lamp);
  const k = hero(); ball.visible = true; B.jump = 0.45 * DUR; B.dunk = B.jump + 0.45;
  CAM = [{ t: 0, p: [-4.5, 1.6, 6], l: [0, 1.5, 0], fov: 44 }, { t: 0.42, p: [2.6, 0.7, 4.5], l: [4.2, 2.6, 0], fov: 40 }, { t: 1, p: [1.2, 0.5, 4.0], l: [4.2, 2.8, 0], fov: 38 }];
  CAMF = (t) => follow(headOf(k), t < B.jump ? headOf(k).add(V3(1.5, -0.8, 0)) : HOOP.clone(), 0.55 - t * 0.06, 4.8, 0.1, 44);
  KICKS = [B.dunk]; for (let i = 0; i < 4; i++) ev(0.3 + i * 0.35, 'bounce', -8); ev(B.dunk, 'rim', 0); ev(B.dunk + 0.05, 'boom', -2);
  render = (t) => { updParticles(snow, t);
    if (t < B.jump) { const x = lerp(-2.5, 3.9, smooth(t / B.jump)); pose(k, { ...dribble(t, { sp: 1 }), x, ry: Math.PI / 2 }); ball.position.copy(ballAtDribble(k, t)); }
    else { const j = clamp01((t - B.jump) / 0.9); const hang = t > B.dunk && t < B.dunk + 0.6;
      pose(k, { x: lerp(3.9, 4.75, smooth(j * 2)), ry: Math.PI / 2, y: hang ? 1.25 : Math.sin(Math.PI * Math.min(1, j * 1.1)) * 1.3, aR: [-3.0, -0.1], eR: -0.1, aL: [hang ? -3.0 : -1.5, 0.2], eL: hang ? -0.2 : -0.8, lL: -0.7, lR: 0.3, kL: 1.3, kR: hang ? 1.1 : 0.5, hx: -0.3 });
      ball.position.copy(t < B.dunk ? handPos(k) : V3(HOOP.x, Math.max(0.16, HOOP.y - 0.2 - 4.9 * (t - B.dunk) ** 2), 0)); } };
}
let uiPop = null;
window.renderAt = (t) => {
  uiPop = null; render(t); camAt(t); for (const f of TICK) f(t); uiAt(t, uiPop ? uiPop[0] : '', !!uiPop, uiPop ? uiPop[1] : 0);
  renderer.render(scene, camera);
};
window.ready = Promise.resolve(true);
