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
const FACES = await Promise.all((D.others || []).map((ok, i) => ok ? loader.loadAsync(`/job/face_${i}.png`).then((tx) => (tx.colorSpace = THREE.SRGBColorSpace, tx)) : null));   // other real players' licensed photo badges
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
  c.root.position.set(P.x || 0, P.y || 0, P.z || 0); c.root.rotation.set(P.rx || 0, P.ry || 0, P.rz || 0, 'YXZ');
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
function heroBase(o = {}) { return makeChar({ face: faceTex, skin: D.skin, shirt: TEAM[0], pants: TEAM[0], trim: TEAM[1], number: D.number,
  numFg: isDark(TEAM[0]) ? '#ffffff' : '#111111', numBg: isDark(TEAM[0]) ? TEAM[1] : '#ffffff', ...o }); }

function hero(o = {}) { const c = heroBase(o); const hc = (D.extra || {}).hair;
  if (hc && !o.noHair) {
    const grain = canvasTex(256, 256, (g) => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, 256, 256);   // short-hair grain: tiny strands, light/dark
      for (let i = 0; i < 5200; i++) { const x = rnd() * 256, y = rnd() * 256, l = 2 + rnd() * 4, a = rnd() * Math.PI * 2, v = 150 + (rnd() * 105 | 0);
        g.strokeStyle = `rgb(${v},${v},${v})`; g.lineWidth = 1 + rnd(); g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); } });
    grain.wrapS = grain.wrapT = THREE.RepeatWrapping; grain.repeat.set(2, 2);
    const capM = new THREE.MeshStandardMaterial({ color: hc === 'rainbow' ? 0xff3fa4 : col(hc), map: grain, bumpMap: grain, bumpScale: 0.6, roughness: 0.92, emissive: 0x000000 });
    const top = box(0.625, 0.14, 0.625, capM, 0.07); top.position.y = 0.6; c.head.add(top);                 // crown
    const back = box(0.625, 0.36, 0.05, capM, 0.025); back.position.set(0, 0.47, -0.295); c.head.add(back);   // back of the head
    for (const sd of [-1, 1]) { const side = box(0.05, 0.2, 0.5, capM, 0.025); side.position.set(0.295 * sd, 0.53, -0.04); c.head.add(side);   // short sides above the ears
      const sb = box(0.05, 0.08, 0.09, capM, 0.02); sb.position.set(0.295 * sd, 0.41, 0.12); c.head.add(sb); }                                   // sideburns
    const line = box(0.5, 0.05, 0.05, capM, 0.02); line.position.set(0, 0.56, 0.295); c.head.add(line);           // hairline above the face
    if (hc === 'rainbow') TICK.push((t) => { capM.color.setHSL((t * 0.35) % 1, 0.8, 0.55); capM.emissive.setHSL((t * 0.35) % 1, 0.8, 0.06); }); c.hairMat = capM; }
  return c; }
function dressUp(c) {   // white wedding dress + veil + bouquet (the 1996 book signing)
  const white = mat('#fbfbff', 0.45);
  const skirt = new THREE.Mesh(new THREE.ConeGeometry(0.85, 1.05, 28, 1, true), white); skirt.position.y = 0.5; skirt.castShadow = true; skirt.material.side = THREE.DoubleSide; c.root.add(skirt);
  const ruffle = new THREE.Mesh(new THREE.TorusGeometry(0.84, 0.06, 10, 40), white); ruffle.rotation.x = Math.PI / 2; ruffle.position.y = 0.02; c.root.add(ruffle);
  const veil = new THREE.Mesh(new THREE.PlaneGeometry(0.95, 1.5), new THREE.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: 0.55, side: THREE.DoubleSide, roughness: 0.3 }));
  veil.position.set(0, 0.05, -0.34); c.head.add(veil);
  const tiara = new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.025, 8, 24, Math.PI), new THREE.MeshStandardMaterial({ color: 0xf2e6b0, metalness: 0.8, roughness: 0.2 })); tiara.position.set(0, 0.68, 0.1); c.head.add(tiara);
  const bq = new THREE.Group(); const fc = ['#ff6b9a', '#ffffff', '#ffd23f', '#ff3b30'];
  for (let i = 0; i < 9; i++) { const f = new THREE.Mesh(new THREE.SphereGeometry(0.07, 10, 8), mat(fc[i % 4], 0.6)); f.position.set((rnd() - 0.5) * 0.18, rnd() * 0.12, (rnd() - 0.5) * 0.18); bq.add(f); }
  scene.add(bq); return { bq, veil };
}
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
  const k = a === b || b.cut ? 0 : smooth((u - a.t) / (b.t - a.t));
  const p = V3(...a.p).lerp(V3(...b.p), k), l = V3(...a.l).lerp(V3(...b.l), k);
  let kick = 0; for (const kt of KICKS) { const d = t - kt; if (d > 0 && d < 0.5) kick = Math.max(kick, Math.exp(-d * 8)); }
  p.add(V3(Math.sin(t * 1.3) * 0.05 + Math.sin(t * 77) * 0.05 * kick, Math.cos(t * 1.1) * 0.04 + Math.cos(t * 63) * 0.05 * kick, 0));
  camera.position.copy(p); camera.lookAt(l); camera.rotateZ(Math.sin(t * 0.6) * 0.012 + kick * 0.03);
  camera.fov = lerp(a.fov || 42, b.fov || 42, k) - 5 * kick; camera.updateProjectionMatrix(); }

// follow camera: frames two points (e.g. player + ball), slow orbit, distance grows with their spread
function follow(A, Bp, ang, dist = 4.5, h = 0.5, fov = 42) { const mid = A.clone().add(Bp).multiplyScalar(0.5).add(V3(0, -0.45, 0)), span = A.distanceTo(Bp); dist += 2.2;
  const d = Math.max(dist, span * 1.25 + 2.6); return { p: [mid.x + Math.sin(ang) * d, mid.y + h, mid.z + Math.cos(ang) * d], l: [mid.x, mid.y, mid.z], fov }; }
// multi-angle follow cam: hard cuts between shots that all frame a moving target
// shots: [{at (0..1 of DUR), ang, dist, h, fov, look}] -- 'look' lifts/lowers the aim point
function cutCam(t, target, shots) { const u = t / DUR; let s = shots[0]; for (const x of shots) if (u >= x.at) s = x;
  const since = t - s.at * DUR, ang = s.ang + since * (s.spin ?? 0.12), d = s.dist ?? 4.5, tg = target.clone().add(V3(0, s.look ?? 0, 0));
  return { p: [tg.x + Math.sin(ang) * d, tg.y + (s.h ?? 0.3), tg.z + Math.cos(ang) * d], l: [tg.x, tg.y, tg.z], fov: s.fov ?? 44 }; }
const headOf = (c) => c.head.getWorldPosition(new THREE.Vector3()).add(V3(0, 0.3 * c.root.scale.x, 0));
const X = D.extra || {};
// ------------------------------------------------------------------ helpers for the Giannis story (Dec 2026)
function realChar(i, o = {}) { const f = FACES[i]; return makeChar({ skin: D.skin, ...o, face: f || null }); }   // other real players: their own licensed photo badge
function shades(c = '#111111') { const g = new THREE.Group(), fr = mat(c, 0.3), ln = new THREE.MeshStandardMaterial({ color: 0x15151a, metalness: 0.6, roughness: 0.15 });
  for (const sd of [-1, 1]) { const l = box(0.17, 0.1, 0.03, ln, 0.03); l.position.x = 0.11 * sd; g.add(l); const arm = box(0.02, 0.02, 0.22, fr, 0.008); arm.position.set(0.2 * sd, 0.02, -0.11); g.add(arm); }
  const br = box(0.07, 0.025, 0.03, fr, 0.01); br.position.y = 0.02; g.add(br); g.traverse((o) => { if (o.isMesh) o.castShadow = true; }); return g; }
function shotCam(t, shots) { const u = t / DUR; let s = shots[0]; for (const x of shots) if (u >= x.at) s = x;   // hard cuts between fixed set-ups, each with a slow drift
  const d = t - s.at * DUR, dr = s.drift || [0, 0, 0]; return { p: [s.p[0] + dr[0] * d, s.p[1] + dr[1] * d, s.p[2] + dr[2] * d], l: s.l, fov: s.fov || 42 }; }
function athensSet(o = {}) {   // whitewashed Athens street: road, tiled sidewalk, blue shutters, laundry, bougainvillea, a temple on the hill, scooters, tourists, pigeons
  ground('#e6dcc6');
  const road = new THREE.Mesh(new THREE.PlaneGeometry(160, 5), mat('#55585f', 0.9)); road.rotation.x = -Math.PI / 2; road.position.set(0, 0.01, -6.6); road.receiveShadow = true; scene.add(road);
  for (let x = -60; x < 60; x += 4) { const l = box(1.6, 0.02, 0.16, '#f4f4f4', 0.01); l.position.set(x, 0.02, -6.6); scene.add(l); }
  const tt = canvasTex(256, 256, (g) => { g.fillStyle = '#ddd3bd'; g.fillRect(0, 0, 256, 256); g.strokeStyle = '#c4b99f'; g.lineWidth = 3; for (let i = 0; i <= 256; i += 64) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, 256); g.moveTo(0, i); g.lineTo(256, i); g.stroke(); } });
  tt.wrapS = tt.wrapT = THREE.RepeatWrapping; tt.repeat.set(40, 2.5);
  const side = new THREE.Mesh(new THREE.PlaneGeometry(160, 10), new THREE.MeshStandardMaterial({ map: tt, roughness: 0.8 })); side.rotation.x = -Math.PI / 2; side.position.set(0, 0.012, -0.6); side.receiveShadow = true; scene.add(side);
  const shut = ['#2d6cdf', '#1f8fb5', '#2d4a8a', '#3fa7a0'];
  for (let i = 0; i < 12; i++) { const w = 4 + (i % 3) * 0.6, h = 4.5 + (i % 4) * 1.1, x = -30 + i * 5.2, z = -11.5 - (i % 2) * 0.8; const b = box(w, h, 3.4, i % 4 === 3 ? '#f3e7cf' : '#f7f4ee', 0.08); b.position.set(x, h / 2, z); scene.add(b);
    const door = box(0.9, 1.7, 0.1, shut[i % 4], 0.03); door.position.set(x - w * 0.25, 0.85, z + 1.72); scene.add(door);
    for (let r = 0; r < Math.floor(h / 1.8); r++) for (const sd of [-1, 1]) { const wn = box(0.7, 0.8, 0.08, shut[(i + r) % 4], 0.03); wn.position.set(x + 0.9 * sd + 0.3, 1.9 + r * 1.6, z + 1.72); scene.add(wn); }
    if (i % 2 === 0) { const bal = box(w * 0.7, 0.1, 0.7, '#ffffff', 0.03); bal.position.set(x, 3.0, z + 1.95); scene.add(bal);
      const cols = ['#ff6b9a', '#ffd23f', '#7fd1ff', '#ffffff', '#3fd17a']; for (let c = 0; c < 4; c++) { const cl = new THREE.Mesh(new THREE.PlaneGeometry(0.35, 0.45), new THREE.MeshStandardMaterial({ color: col(cols[(c + i) % 5]), side: THREE.DoubleSide })); cl.position.set(x - 1 + c * 0.6, 3.6, z + 2.2); scene.add(cl); TICK.push((t) => { cl.rotation.x = Math.sin(t * 2.2 + c + i) * 0.25; }); } }
    if (i % 3 === 1) for (let f = 0; f < 9; f++) { const fl = new THREE.Mesh(new THREE.SphereGeometry(0.28 + rnd() * 0.18, 10, 8), mat(f % 3 ? '#e0368a' : '#3f9b4a', 0.8)); fl.position.set(x + w / 2 - 0.2, 1.2 + rnd() * h * 0.7, z + 1.7 + rnd() * 0.3); scene.add(fl); } }
  // the hill + a white temple on top (far away, softened by the haze)
  const hill = new THREE.Mesh(new THREE.ConeGeometry(34, 14, 10), mat('#a89a72', 0.95)); hill.position.set(14, 4, -78); hill.scale.y = 0.75; scene.add(hill);
  const tg = new THREE.Group(); const base = box(12, 1, 6, '#efe8d8', 0.05); tg.add(base); for (let i = 0; i < 8; i++) for (const zz of [-2.5, 2.5]) { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.34, 3.2, 12), mat('#f3eee2')); c.position.set(-5.2 + i * 1.48, 2.1, zz); tg.add(c); }
  const roofT = box(12.4, 0.7, 6.2, '#efe8d8', 0.05); roofT.position.y = 4.0; tg.add(roofT); tg.position.set(14, 10.6, -78); scene.add(tg);
  // olive trees + a little café
  for (let i = 0; i < 6; i++) { const g = new THREE.Group(); const tr = box(0.26, 1.8, 0.26, '#7a6247', 0.06); tr.position.y = 0.9; g.add(tr);
    for (let b = 0; b < 4; b++) { const bl = new THREE.Mesh(new THREE.SphereGeometry(0.75 + rnd() * 0.3, 10, 8), mat('#8a9a5b', 0.9)); bl.position.set((rnd() - 0.5) * 1.0, 2.1 + rnd() * 0.6, (rnd() - 0.5) * 0.8); bl.castShadow = true; g.add(bl); }
    g.position.set(-22 + i * 9 + (i % 2) * 2, 0, -4.4); scene.add(g); }
  const cafe = new THREE.Group(); const tb = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.45, 0.05, 20), mat('#ffffff')); tb.position.y = 0.75; cafe.add(tb);
  const leg = box(0.06, 0.75, 0.06, '#444', 0.02); leg.position.y = 0.37; cafe.add(leg); const umb = new THREE.Mesh(new THREE.ConeGeometry(1.4, 0.55, 10), mat('#2d6cdf')); umb.position.y = 2.3; cafe.add(umb);
  const pole = box(0.05, 2.2, 0.05, '#ffffff', 0.02); pole.position.y = 1.1; cafe.add(pole); for (const sd of [-1, 1]) { const ch = box(0.42, 0.08, 0.42, '#c8a46a', 0.03); ch.position.set(0.75 * sd, 0.45, 0); cafe.add(ch); const cb = box(0.42, 0.5, 0.06, '#c8a46a', 0.03); cb.position.set(0.75 * sd + 0.21 * sd, 0.7, 0); cb.rotation.y = Math.PI / 2; cafe.add(cb); }
  cafe.position.set(5.4, 0, -2.4); scene.add(cafe);
  // scooters zipping along the road
  for (let i = 0; i < 3; i++) { const s = new THREE.Group(); const bd = box(1.3, 0.5, 0.45, ['#d7262e', '#ffd23f', '#2d6cdf'][i], 0.15); bd.position.y = 0.55; s.add(bd);
    const rd = box(0.4, 0.75, 0.4, '#2b2e36', 0.1); rd.position.set(-0.15, 1.2, 0); s.add(rd); const hm = new THREE.Mesh(new THREE.SphereGeometry(0.22, 12, 10), mat('#ffffff', 0.3)); hm.position.set(-0.15, 1.75, 0); s.add(hm);
    for (const wx of [-0.5, 0.5]) { const wh = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.25, 0.12, 16), mat('#1d1f26')); wh.rotation.x = Math.PI / 2; wh.position.set(wx, 0.25, 0); s.add(wh); }
    scene.add(s); const dir = i % 2 ? 1 : -1, x0 = -20 + i * 15; TICK.push((t) => { s.position.set((((x0 + dir * t * 7) % 60) + 90) % 60 - 30, 0, dir > 0 ? -5.6 : -7.6); s.rotation.y = dir > 0 ? 0 : Math.PI; }); }
  // pigeons pecking on the tiles: rounded grey body, shiny green-purple neck, head + beak + orange eyes, barred wings, dark tail, pink legs
  const pgBody = mat('#8d96a6', 0.7), pgWing = mat('#a9b1bf', 0.7), pgBar = mat('#3b3f4a', 0.6), pgNeck = new THREE.MeshStandardMaterial({ color: 0x4f7a6a, metalness: 0.45, roughness: 0.35 }),
    pgBeak = mat('#2b2b30', 0.5), pgEye = mat('#ff8a1f', 0.3), pgLeg = mat('#d9707e', 0.6);
  const sph = (r, m, sx = 1, sy = 1, sz = 1) => { const e = new THREE.Mesh(new THREE.SphereGeometry(r, 14, 10), m); e.scale.set(sx, sy, sz); e.castShadow = true; return e; };
  for (let i = 0; i < 7; i++) { const p = new THREE.Group(); const body = sph(0.13, pgBody, 1.45, 0.95, 1); body.position.y = 0.17; p.add(body);
    for (const sd of [-1, 1]) { const w = sph(0.1, pgWing, 1.5, 0.6, 0.45); w.position.set(-0.03, 0.2, 0.09 * sd); p.add(w);
      for (const bx of [-0.05, 0.03]) { const bar = box(0.025, 0.06, 0.012, pgBar, 0.005); bar.position.set(bx, 0.2, 0.135 * sd); p.add(bar); }
      const leg = box(0.02, 0.08, 0.02, pgLeg, 0.006); leg.position.set(0.02, 0.04, 0.04 * sd); p.add(leg); const toe = box(0.07, 0.012, 0.03, pgLeg, 0.004); toe.position.set(0.04, 0.006, 0.04 * sd); p.add(toe); }
    const tail = box(0.16, 0.03, 0.12, pgBar, 0.01); tail.position.set(-0.22, 0.2, 0); tail.rotation.z = 0.35; p.add(tail);
    const neckG = new THREE.Group(); neckG.position.set(0.12, 0.24, 0); p.add(neckG);
    const neck = sph(0.075, pgNeck, 1, 1.3, 1); neck.position.set(0.02, 0.04, 0); neckG.add(neck);
    const head = sph(0.06, pgBody); head.position.set(0.06, 0.12, 0); neckG.add(head);
    const beak = new THREE.Mesh(new THREE.ConeGeometry(0.016, 0.06, 8), pgBeak); beak.rotation.z = -Math.PI / 2; beak.position.set(0.12, 0.115, 0); neckG.add(beak);
    for (const sd of [-1, 1]) { const ey = sph(0.013, pgEye); ey.position.set(0.085, 0.135, 0.045 * sd); neckG.add(ey); }
    const x0 = -3.6 + rnd() * 3.4, z0 = 2.2 + rnd() * 1.4, ph = rnd() * 6, dir = rnd() * 6; p.rotation.y = dir; p.scale.setScalar(1.15); scene.add(p);
    TICK.push((t) => { const peck = Math.max(0, Math.sin(t * 5 + ph)); neckG.rotation.z = -peck * 0.9; neckG.position.x = 0.12 + Math.sin(t * 9 + ph) * 0.015;   // head-bob + peck
      const stroll = Math.sin(t * 0.6 + ph) * 0.35; p.position.set(x0 + Math.cos(dir) * stroll, 0, z0 - Math.sin(dir) * stroll); p.rotation.y = dir + (Math.cos(t * 0.6 + ph) < 0 ? Math.PI : 0); }); }
  // tourists strolling along the sidewalk behind the stall
  for (let i = 0; i < 4; i++) { const c = makeChar({ scale: 0.95, skin: ['#f0c8a0', '#c99a74', '#e0b48a', '#8a5a3c'][i], shirt: ['#ff9e6b', '#7fd1ff', '#ffffff', '#c7f0b8'][i], pants: ['#e9e2cf', '#3b5b8f', '#2b2e36', '#e9e2cf'][i], trim: '#ffffff', hair: ['#c9a46a', '#15100c', '#5a4632', '#15100c'][i], trimLines: false });
    const dir = i % 2 ? 1 : -1, x0 = -12 + i * 7, z = -3.0 - (i % 2) * 0.7; TICK.push((t) => pose(c, { ...walk(t + i, 0.5), x: (((x0 + dir * t * 1.0) % 30) + 45) % 30 - 15, z, ry: dir * Math.PI / 2 })); }
  // the stall: folding table of shades, watches and DVDs, plus a spinning display board of sunglasses
  const S = {};
  if (!o.noStall) {
    const tb2 = box(2.6, 0.08, 0.95, '#f4f4f4', 0.02); tb2.position.set(-0.2, 0.86, -1.0); scene.add(tb2); for (const [lx, lz] of [[-1.2, -0.4], [1.0, -0.4], [-1.2, 0.4], [1.0, 0.4]]) { const l = box(0.05, 0.86, 0.05, '#9aa3b5', 0.02); l.position.set(-0.2 + lx, 0.43, -1.0 + lz); scene.add(l); }
    const cloth = box(2.65, 0.02, 1.0, '#d7262e', 0.01); cloth.position.set(-0.2, 0.9, -1.0); scene.add(cloth);
    for (let i = 0; i < 6; i++) { const sh = shades(['#111111', '#e8721f', '#2d6cdf', '#ff3fa4', '#ffd23f', '#ffffff'][i]); sh.position.set(-1.25 + i * 0.32, 0.95, -0.75); sh.rotation.x = -0.3; scene.add(sh); }
    for (let i = 0; i < 5; i++) { const wt = new THREE.Mesh(new THREE.TorusGeometry(0.07, 0.02, 8, 18), new THREE.MeshStandardMaterial({ color: i % 2 ? 0xc0c6d0 : 0xf2c14e, metalness: 0.9, roughness: 0.2 })); wt.rotation.x = -Math.PI / 2; wt.position.set(0.5 + (i % 3) * 0.22, 0.93, -1.2 + Math.floor(i / 3) * 0.22); scene.add(wt); }
    for (let i = 0; i < 4; i++) { const dv = box(0.3, 0.05 + i * 0.03, 0.4, ['#7a3eff', '#ff3b30', '#2d6cdf', '#111'][i], 0.01); dv.position.set(-1.1 + i * 0.05, 0.93 + i * 0.02, -1.25); dv.rotation.y = i * 0.15; scene.add(dv); }
    const board = new THREE.Group(); const pnl = box(1.2, 1.9, 0.08, '#f7f4ee', 0.04); pnl.position.y = 1.25; board.add(pnl);
    for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) { const sh = shades(['#111111', '#e8721f', '#2d6cdf', '#ff3fa4'][(r + c) % 4]); sh.position.set(-0.36 + c * 0.36, 0.6 + r * 0.42, 0.07); board.add(sh); }
    const st = box(0.08, 0.4, 0.08, '#9aa3b5', 0.02); st.position.y = 0.2; board.add(st); board.position.set(1.6, 0, -1.3); scene.add(board); TICK.push((t) => { board.rotation.y = Math.sin(t * 0.8) * 0.5; });
    S.board = board; }
  return S; }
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
  timeOfDay('morning'); if (X.set === 'athens') athensSet({ noStall: true }); else townSet({ noPalms: !!X.noPalms });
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
    else drawScreen(scr, X.notrade ? 'WELCOME' : 'TRADED!', X.to || 'TO SAN ANTONIO', TEAM[0], TEAM[1]);
    updPoof(pf, t, B.trade); updConfetti(t, B.trade); };
} else if (BEAT === 'trophy') {
  timeOfDay('indoor'); gymSet({ paint: X.paint || '#111111', crowd: X.paint || '#c4ced4' }); setScore(...(X.sb || ['CHAMPS', 'FINALS MVP']));
  const k = hero(); const tr = trophy(); addConfetti(140, V3(0, 0, 0));
  CAM = [{ t: 0, p: [0.5, 0.6, 4.2], l: [0, 2.4, 0], fov: 46 }, { t: 0.6, p: [-2.4, 0.9, 3.6], l: [0, 2.3, 0], fov: 42 }, { t: 1, p: [-3.2, 2.5, 5.5], l: [0, 2.0, 0], fov: 44 }];
  ev(0.1, 'airhorn', -4); ev(0.15, 'crowd', -2); ev(DUR * 0.5, 'crowd', -6);
  CAMF = (t) => follow(headOf(k).add(V3(0, -0.6, 0)), headOf(k).add(V3(0, 0.6, 0)), -0.5 + t * 0.18, 4.4, -0.6, 40);
  render = (t) => { const lift = smooth(t / 0.8); pose(k, { ...idle(t), y: Math.abs(Math.sin(t * 3)) * 0.14, kL: 0.15 + Math.abs(Math.cos(t * 3)) * 0.4, kR: 0.15 + Math.abs(Math.cos(t * 3)) * 0.4, eL: -0.25, eR: -0.25, aL: [-2.9 * lift, 0.15], aR: [-2.9 * lift, -0.15], hx: -0.08 * lift, ry: Math.sin(t * 0.5) * 0.3 });
    const h = handPos(k, 0).add(handPos(k, 1)).multiplyScalar(0.5); tr.position.set(h.x, h.y + 0.05, h.z); tr.rotation.y = Math.sin(t) * 0.3;
    updConfetti(t, 0); crowdJump(t, 1); uiPop = X.pop && t > 0.35 * DUR ? [X.pop, 0.35 * DUR] : null; };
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
  const k = hero({ shirt: X.jacket || '#111111', pants: '#111111', trim: X.jacket || '#111111', number: null, sleeves: true, shorts: false, trimLines: false });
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
} else if (BEAT === 'janitor') {
  // overnight airport janitor: mopping a shiny terminal, planes outside... then the growth spurt
  timeOfDay('night'); ground('#2a2d38');
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(30, 14), new THREE.MeshStandardMaterial({ color: 0xd9dde6, roughness: 0.12, metalness: 0.1 })); fl.rotation.x = -Math.PI / 2; fl.position.y = 0.01; fl.receiveShadow = true; scene.add(fl);
  const wallM = new THREE.MeshStandardMaterial({ color: 0x9fc4ff, transparent: true, opacity: 0.22, roughness: 0.05 });
  const glass = new THREE.Mesh(new THREE.PlaneGeometry(30, 6), wallM); glass.position.set(0, 3, -5); scene.add(glass);
  for (let i = 0; i < 11; i++) { const m = box(0.18, 6, 0.18, '#3a3f52', 0.03); m.position.set(-15 + i * 3, 3, -4.95); scene.add(m); }
  const roof = box(30, 0.3, 14, '#3a3f52', 0.05); roof.position.set(0, 6.1, 1.5); scene.add(roof);
  for (let i = 0; i < 6; i++) { const lp = new THREE.PointLight(0xfff2d6, 12, 9, 1.5); lp.position.set(-10 + i * 4, 5.6, 0.5); scene.add(lp);
    const lb = box(1.4, 0.08, 0.3, '#fff6dd', 0.02); lb.material.emissive = col('#fff6dd'); lb.position.set(-10 + i * 4, 5.9, 0.5); scene.add(lb); }
  // planes taxiing outside the glass
  function plane(x, z, c2) { const g = new THREE.Group(); const body = new THREE.Mesh(new THREE.CapsuleGeometry(0.7, 6, 6, 16), mat('#f4f6fb', 0.4)); body.rotation.z = Math.PI / 2; body.position.y = 2; g.add(body);
    const wing = box(1.6, 0.12, 7.5, '#dfe4ee', 0.04); wing.position.set(0, 1.8, 0); g.add(wing); const tail = box(1.2, 1.8, 0.12, c2, 0.04); tail.position.set(-3.2, 3.0, 0); g.add(tail);
    const st = box(6, 0.12, 0.05, c2, 0.02); st.position.set(0, 2.2, 0.72); g.add(st); g.position.set(x, 0, z); scene.add(g); return g; }
  const p1 = plane(0, -12, '#2d6cdf'), p2 = plane(0, -20, '#d7262e');
  TICK.push((t) => { p1.position.x = 18 - t * 2.4; p2.position.x = -22 + t * 1.6; });
  const k = hero({ shirt: '#3b5b8f', pants: '#2b2e36', trim: '#3b5b8f', number: null, shorts: false, sleeves: true, trimLines: false, noHair: true });
  const mop = new THREE.Group(); const stick = box(0.05, 1.5, 0.05, '#c8a46a', 0.02); stick.position.y = 0.75; mop.add(stick);
  const head = box(0.5, 0.1, 0.22, '#e9e2cf', 0.04); mop.add(head); scene.add(mop);
  const bucket = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.24, 0.45, 18), mat('#ffd23f')); bucket.position.set(-1.4, 0.23, 0.8); scene.add(bucket);
  B.grow = 0.55 * DUR; KICKS = [B.grow + 0.4]; ev(B.grow, 'riser', -2); ev(B.grow + 0.45, 'boom', 0); ev(B.grow + 0.5, 'pop', -2);
  CAMF = (t) => cutCam(t, headOf(k).add(V3(0, -0.6, 0)), [{ at: 0, ang: 0.5, dist: 4.2, h: 0.6 }, { at: 0.28, ang: -0.7, dist: 3.4, h: -0.1, spin: -0.15 },
    { at: 0.54, ang: 0.2, dist: 3.8, h: -0.35, look: 0.25, fov: 48, spin: 0.08 }, { at: 0.8, ang: 0.9, dist: 5.0, h: 0.4 }]);
  render = (t) => { const g = smooth((t - B.grow) / 0.6), sc = lerp(0.86, 1.12, g) + (t > B.grow && t < B.grow + 0.8 ? Math.sin((t - B.grow) * 30) * 0.03 * (1 - g) : 0);
    k.root.scale.setScalar(sc);
    const sw = Math.sin(t * 4); const x = Math.sin(t * 0.6) * 1.2;
    pose(k, t < B.grow ? { ...walk(t, 0.35), x, ry: Math.PI / 2 * Math.sign(Math.cos(t * 0.6)) * 0.4, lean: 0.25, aR: [-0.7 + sw * 0.3, -0.2], eR: -0.9, aL: [-0.9 + sw * 0.3, 0.2], eL: -0.6 }
      : { ...cheer(t), x, hx: -0.4 });
    if (t < B.grow) { const h = handPos(k); mop.visible = true; mop.position.set(h.x + 0.1, 0.06, h.z + 0.5 + sw * 0.25); mop.rotation.set(-0.35, 0, sw * 0.4); }
    else { mop.position.y = Math.max(0.03, mop.position.y - 0.05); mop.rotation.x = -1.45; }
    uiPop = t > B.grow + 0.35 ? [X.pop || '+8 INCHES', B.grow + 0.35] : null; };
} else if (BEAT === 'rebounds') {
  // rebound vacuum: missed shots rain off the rim, he grabs them, dives on the floor -- hard cuts between angles
  timeOfDay('indoor'); gymSet({ paint: TEAM[0], crowd: TEAM[0] }); setScore(...(X.sb || ['1991-92', '18.7 RPG']));
  const k = hero(); const balls = [];
  for (let i = 0; i < 6; i++) { const b = ball.clone(); b.visible = true; scene.add(b); balls.push(b); }
  const n = 6, tt = Array.from({ length: n }, (_, i) => DUR * (0.06 + i * 0.14));
  tt.forEach((x, i) => { ev(x, 'rim', -4); ev(x + 0.55, i === 3 ? 'thud' : 'pop', i === 3 ? 0 : -6); });
  KICKS = tt.map((x) => x + 0.55);
  CAMF = (t) => cutCam(t, headOf(k).add(V3(0, -0.4, 0)), [{ at: 0, ang: 0.3, dist: 5.0, h: 0.6 }, { at: 0.2, ang: 2.4, dist: 3.6, h: -1.2, look: 0.8, fov: 52 },
    { at: 0.4, ang: -1.1, dist: 4.4, h: 2.6, fov: 46 }, { at: 0.55, ang: 0.0, dist: 3.4, h: -0.4, fov: 46, spin: 0.3 }, { at: 0.78, ang: 1.3, dist: 5.6, h: 0.8 }]);
  render = (t) => { let i = 0; while (i < n - 1 && t >= tt[i + 1]) i++; const t0 = tt[i], d = t - t0;
    const spot = V3(HOOP.x - 1.2 - (i % 3) * 0.5, 0, (i % 2 ? 0.8 : -0.7)); const dive = i === 3;
    const grab = t0 + 0.55;
    if (dive && t > grab - 0.2) { const q = smooth((t - grab + 0.2) / 0.35); pose(k, { x: spot.x - 1.2 * q, z: spot.z + 0.6 * q, y: lerp(0, -0.55, q), rx: 1.45 * q, ry: -Math.PI / 2, aL: [-3.0, 0.2], aR: [-3.0, -0.2], eL: -0.1, eR: -0.1, lL: 0.2, lR: 0.4 }); }
    else { const j = clamp01((t - (grab - 0.45)) / 0.6); pose(k, { x: lerp(spot.x - 0.8, spot.x, smooth(clamp01(d / 0.4))), z: spot.z, ry: Math.PI / 2, y: Math.sin(Math.PI * j) * 0.75, kL: 0.3 + 0.8 * (1 - j), kR: 0.3 + 0.8 * (1 - j),
      aL: [-3.0 * Math.min(1, j * 2), 0.3], aR: [-3.0 * Math.min(1, j * 2), -0.3], eL: -0.2, eR: -0.2, hx: -0.5, dip: -0.15 }); }
    balls.forEach((b, bi) => { const tb = tt[bi]; b.visible = t >= tb - 0.6;
      if (t < tb) b.position.copy(arc(V3(-2 + bi, 2.2, bi % 2 ? 2 : -2), HOOP.clone().add(V3(-0.2, 0.12, 0)), tb - 0.9, 0.9, t));
      else if (t < tb + 0.55) b.position.copy(arc(HOOP.clone().add(V3(-0.2, 0.12, 0)), V3(HOOP.x - 1.2 - (bi % 3) * 0.5, 3.0, bi % 2 ? 0.8 : -0.7), tb, 0.55, t));
      else if (bi === i) b.position.copy(handPos(k).add(handPos(k, 0)).multiplyScalar(0.5).add(V3(0, 0.15, 0)));
      else b.position.set(-6 - bi * 0.4, 0.16, 3.5); });
    crowdJump(t, 0.6);
    uiPop = i >= 3 ? [X.pop || '7 STRAIGHT!', tt[3] + 0.55] : null; };
} else if (BEAT === 'hair') {
  // the hair: a new colour every beat, poof, while the camera spins all the way round
  timeOfDay('indoor'); stageSet(); const k = hero(); const pf = poof(V3(0, 2.9, 0.4));
  const cols = X.colors || ['#ff3fa4', '#2dd4ff', '#ffd23f', '#7cff4f', '#ff6a00', '#b44bff'];
  const sw = cols.map((_, i) => 0.15 * DUR + i * (0.75 * DUR / cols.length)); sw.forEach((x) => ev(x, 'pop', -2));
  CAMF = (t) => { const a = t / DUR * Math.PI * 2; return { p: [Math.sin(a) * 3.6, 2.2 + Math.sin(t * 1.5) * 0.3, 0.4 + Math.cos(a) * 3.6], l: [0, 2.2, 0.4], fov: 40 }; };
  render = (t) => { let i = -1; sw.forEach((x, j) => { if (t >= x) i = j; });
    if (k.hairMat) { const c2 = col(cols[Math.max(0, i)]); k.hairMat.color.copy(c2); k.hairMat.emissive.copy(c2).multiplyScalar(0.25); }
    pose(k, { ...idle(t), y: 0.6, z: 0.4, hy: Math.sin(t * 3) * 0.3, aR: [-1.0, -0.9], eR: -1.6, aL: [-0.2, 0.2] });
    updPoof(pf, t, i >= 0 ? sw[i] : -9); pf.position.copy(headOf(k)).add(V3(0, 0.2, 0)); };
} else if (BEAT === 'wedding') {
  // 1996, Fifth Avenue: horse-drawn carriage pulls up, out steps Rodman in a wedding dress
  timeOfDay('day'); ground('#8f949e');
  const road = new THREE.Mesh(new THREE.PlaneGeometry(80, 7), mat('#4a4e58', 0.9)); road.rotation.x = -Math.PI / 2; road.position.set(0, 0.01, 1.5); scene.add(road);
  const walkw = new THREE.Mesh(new THREE.PlaneGeometry(80, 4), mat('#cfc9bb', 0.9)); walkw.rotation.x = -Math.PI / 2; walkw.position.set(0, 0.02, -3.2); scene.add(walkw);
  const winTex = canvasTex(64, 128, (g) => { g.fillStyle = '#5d6b82'; g.fillRect(0, 0, 64, 128); for (let y = 6; y < 128; y += 12) for (let x = 6; x < 64; x += 14) { g.fillStyle = (x * y) % 7 < 3 ? '#ffe9a8' : '#a9c8ee'; g.fillRect(x, y, 8, 7); } });
  winTex.wrapS = winTex.wrapT = THREE.RepeatWrapping;
  for (let i = 0; i < 12; i++) { const h = 9 + (i * 37 % 11); const w = 3 + (i % 3); const m = new THREE.MeshStandardMaterial({ map: winTex.clone(), color: ['#d6cfc2', '#b9c3d1', '#e6dccb', '#a7a29a'][i % 4], roughness: 0.8 });
    m.map.repeat.set(w / 2, h / 4); m.map.needsUpdate = true; const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, 4), m); b.position.set(-22 + i * 4.2, h / 2, -7.5 - (i % 2) * 1.5); b.castShadow = true; scene.add(b); }
  const store = box(7, 3.4, 0.3, '#2b2e36', 0.05); store.position.set(1, 1.7, -5.1); scene.add(store);
  const sgn = new THREE.Mesh(new THREE.PlaneGeometry(6, 0.9), new THREE.MeshBasicMaterial({ map: canvasTex(768, 115, (g) => { g.fillStyle = '#1d3a2a'; g.fillRect(0, 0, 768, 115); g.fillStyle = '#f2e6b0'; g.font = '900 64px "DejaVu Sans", serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('BOOK SIGNING TODAY', 384, 60); }) }));
  sgn.position.set(1, 3.0, -4.9); scene.add(sgn);
  // red carpet + crowd with cameras
  const carpet = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 4.6), mat('#b3122e', 0.9)); carpet.rotation.x = -Math.PI / 2; carpet.position.set(1, 0.03, -1.9); scene.add(carpet);
  const fans = []; for (let i = 0; i < 14; i++) { const f = makeChar({ scale: 0.8 + (i % 3) * 0.06, skin: ['#5a3a28', '#8a5a3c', '#c99a74', '#f0c8a0'][i % 4], shirt: ['#2d6cdf', '#ffd23f', '#e94e77', '#3fd17a', '#ffffff'][i % 5], pants: '#2b2e36', shorts: false, trimLines: false, hair: '#15100c' });
    fans.push({ f, x: (i < 7 ? -3.2 : 3.2) + (i % 7) * 0.62 * (i < 7 ? -1 : 1) * 0.0 + (i < 7 ? -((i % 7) * 0.62) : (i % 7) * 0.62), z: -3.0 - (i % 2) * 0.8, ph: rnd() * 6 }); }
  const flM = new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true }); const flashes = fans.map(() => { const m = new THREE.Mesh(new THREE.CircleGeometry(0.16, 10), flM.clone()); scene.add(m); return m; });
  // horse + carriage
  const car2 = new THREE.Group(); const cb = box(2.0, 1.4, 1.4, '#f4f4f4', 0.15); cb.position.y = 1.2; car2.add(cb);
  const ctop = box(2.1, 0.12, 1.5, '#d4af37', 0.04); ctop.position.y = 1.95; car2.add(ctop);
  const wheels = []; for (const [wx, wz] of [[-0.7, 0.75], [0.7, 0.75], [-0.7, -0.75], [0.7, -0.75]]) { const w = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.06, 8, 20), mat('#d4af37', 0.3)); w.position.set(wx, 0.45, wz); car2.add(w); wheels.push(w); }
  const horse = new THREE.Group(); const hb = box(1.5, 0.6, 0.55, '#f4f1ea', 0.15); hb.position.y = 1.15; horse.add(hb);
  const hn = box(0.35, 0.75, 0.32, '#f4f1ea', 0.1); hn.position.set(0.75, 1.55, 0); hn.rotation.z = -0.5; horse.add(hn); const hh = box(0.55, 0.28, 0.3, '#f4f1ea', 0.1); hh.position.set(1.05, 1.88, 0); horse.add(hh);
  const mane = box(0.5, 0.12, 0.1, '#3b2a1a', 0.04); mane.position.set(0.7, 1.75, 0); mane.rotation.z = -0.5; horse.add(mane);
  const hl = []; for (const [lx, lz] of [[-0.55, 0.18], [0.55, 0.18], [-0.55, -0.18], [0.55, -0.18]]) { const g = new THREE.Group(); g.position.set(lx, 0.88, lz); const l = box(0.14, 0.85, 0.14, '#f4f1ea', 0.05); l.position.y = -0.42; g.add(l); horse.add(g); hl.push(g); }
  horse.position.set(2.2, 0, 0); car2.add(horse); car2.traverse((o) => { if (o.isMesh) o.castShadow = true; }); scene.add(car2);
  const k = hero({ shirt: '#fbfbff', pants: '#fbfbff', trim: '#fbfbff', number: null, sleeves: false, trimLines: false });
  const dr = dressUp(k); addConfetti(110, V3(1, 0, -1));
  B.stop = 0.28 * DUR; B.out = B.stop + 0.45; B.land = B.out + 1.0; B.bq = B.land + 0.45; B.walk = B.land + 0.7; B.ido = Math.max(0.72 * DUR, B.walk + 1.6);
  const pfOut = poof(V3(-3.4, 1.4, 1.6)), pfLand = poof(V3(0.8, 0.2, -0.5)), pfBq = poof(V3(0, 0, 0)); pfBq.scale.setScalar(0.35);
  KICKS = [B.out, B.land];
  ev(0.1, 'whoosh', -10); for (let i = 0; i < 6; i++) ev(0.2 + i * 0.25, 'bounce', -16);
  ev(B.out, 'boom', 0); ev(B.out + 0.02, 'whoosh', 0); ev(B.land, 'thud', 2); ev(B.land + 0.05, 'ooh', -2); ev(B.land + 0.2, 'crowd', -2); ev(B.bq, 'pop', 0);
  ev(B.ido, 'ding', 0); ev(B.ido + 0.05, 'airhorn', -6);
  const carT = V3(0, 1.3, 1.6);
  CAMF = (t) => t < B.out ? cutCam(t, carT.set(car2.position.x + 0.8, 1.4, 1.6), [{ at: 0, ang: -0.6, dist: 7.5, h: 0.8 }, { at: 0.16, ang: 0.9, dist: 5.6, h: -0.6, look: 0.4 }])
    : t < B.land + 0.45 ? { p: [4.6, 2.4, 8.2], l: [lerp(-2.4, 0.6, clamp01((t - B.out) / 1.0)), lerp(1.8, 1.2, clamp01((t - B.out) / 1.0)), 0.4], fov: 50 }
    : cutCam(t, headOf(k).add(V3(0, -0.5, 0)), [{ at: 0, ang: 0.0, dist: 4.4, h: 0.2 }, { at: (B.land + 0.4) / DUR, ang: 0.35, dist: 4.4, h: -0.5, look: 0.3, fov: 48 },
      { at: (B.walk + 0.3) / DUR, ang: 2.75, dist: 3.0, h: 0.2, spin: -0.15 }, { at: B.ido / DUR, ang: 0.15, dist: 3.0, h: -0.2, fov: 40, spin: 0.25 }]);
  render = (t) => { const cx = t < B.stop ? lerp(-14, -3.4, smooth(t / B.stop)) : -3.4; car2.position.set(cx, 0, 1.6);
    const trot = t < B.stop ? Math.sin(t * 12) : 0; hl.forEach((g, i) => { g.rotation.z = trot * 0.5 * (i % 3 === 0 ? 1 : -1); }); horse.position.y = Math.abs(trot) * 0.05;
    wheels.forEach((w) => { w.rotation.z = -cx * 1.4; });
    // carriage rocks, door bursts, he is launched out spinning, superhero landing, then walks the carpet
    if (t > B.out - 0.3 && t < B.out) { car2.rotation.z = Math.sin(t * 60) * 0.04; } else car2.rotation.z = t > B.out && t < B.out + 0.3 ? -0.12 * (1 - (t - B.out) / 0.3) : 0;
    const L0 = V3(-3.4, 1.3, 1.6), L1 = V3(0.8, 0, -0.5);
    const wk = clamp01((t - B.walk) / (B.ido - B.walk - 0.2));
    let px = L1.x, pz = L1.z;
    k.root.visible = t >= B.out;
    if (t < B.land) { const q = clamp01((t - B.out) / (B.land - B.out)); const pos = L0.clone().lerp(L1, q); pos.y = lerp(L0.y, 0, q) + Math.sin(q * Math.PI) * 2.6;
      px = pos.x; pz = pos.z;
      pose(k, { x: pos.x, y: pos.y, z: pos.z, ry: q * Math.PI * 3, rz: Math.sin(q * Math.PI * 2) * 0.5, aL: [-2.6, 0.9], aR: [-2.6, -0.9], eL: -0.2, eR: -0.2, lL: -0.6 * Math.sin(q * 9), lR: 0.6 * Math.sin(q * 9), kL: 0.6, kR: 0.6, hx: -0.3 }); }
    else if (t < B.walk) { const q = clamp01((t - B.land) / 0.35);   // superhero landing, then rise
      pose(k, { x: L1.x, z: L1.z, y: lerp(-0.45, 0, smooth(clamp01((t - B.land - 0.3) / 0.35))), ry: 0, kL: lerp(1.7, 0.1, smooth(clamp01((t - B.land - 0.3) / 0.35))), kR: lerp(1.2, 0.1, smooth(clamp01((t - B.land - 0.3) / 0.35))),
        lL: -0.9 * (1 - q * 0.3), lean: 0.35 * (1 - smooth(clamp01((t - B.land - 0.3) / 0.35))), aR: t > B.bq ? [-0.55, -0.15] : [-0.4, -1.1], eR: t > B.bq ? -1.1 : -0.2, aL: [-0.4, 0.9], eL: -0.3, hx: -0.1 }); }
    else { px = lerp(L1.x, 1, smooth(wk)); pz = lerp(L1.z, -2.4, smooth(wk));
      pose(k, t < B.ido ? { ...(wk > 0 && wk < 1 ? walk(t, 0.45) : idle(t)), x: px, z: pz, ry: wk < 1 ? Math.atan2(1 - L1.x, -2.4 - L1.z) * (1 - smooth(clamp01((wk - 0.8) / 0.2))) : 0, aR: [-0.55, -0.15], eR: -1.1, aL: [-0.5, 0.2], eL: -1.2 }
        : { ...idle(t), x: px, z: pz, ry: 0, aR: [-2.8, -0.3], eR: -0.2, aL: [-0.4, 0.2], eL: -0.6, hx: -0.15 }); }
    updPoof(pfOut, t, B.out); updPoof(pfLand, t, B.land);
    const h = handPos(k); dr.bq.visible = t >= B.bq; const bs = clamp01((t - B.bq) / 0.2); dr.bq.scale.setScalar(bs < 1 ? 0.3 + 0.9 * smooth(bs) : 1);
    dr.bq.position.set(h.x, h.y + 0.1, h.z + 0.06); pfBq.position.copy(h); updPoof(pfBq, t, B.bq); dr.veil.rotation.x = Math.sin(t * 2) * 0.08 + (t > B.out && t < B.land ? 0.6 : 0);
    fans.forEach((F, i) => { pose(F.f, { ...idle(t + F.ph), x: F.x, z: F.z, ry: Math.atan2(px - F.x, pz - F.z), aR: [-1.6, -0.1], eR: -1.2, y: t > B.ido ? Math.abs(Math.sin(t * 8 + F.ph)) * 0.2 : 0 });
      const fh = handPos(F.f); flashes[i].position.copy(fh).add(V3(0, 0.15, 0)); flashes[i].lookAt(camera.position); const q = ((t + F.ph) * 1.7) % 1; flashes[i].material.opacity = t > B.land && q < 0.08 ? 1 : 0; });
    updConfetti(t, B.ido);
    uiPop = t > B.ido ? [X.pop || 'I DO (MYSELF)', B.ido] : null; };
} else if (BEAT === 'wrestling') {
  // the wrestling ring: top-rope elbow drop, ref counts to three
  timeOfDay('indoor'); ground('#14151f');
  const ringH = 0.9, R = 3.2; const mat2 = box(R * 2, 0.25, R * 2, '#e9ecf2', 0.04); mat2.position.y = ringH; scene.add(mat2);
  const apron = box(R * 2 + 0.1, ringH, R * 2 + 0.1, '#1d1f26', 0.03); apron.position.y = ringH / 2 - 0.02; scene.add(apron);
  const posts = []; for (const [px, pz] of [[R, R], [-R, R], [R, -R], [-R, -R]]) { const p2 = box(0.22, 1.7, 0.22, '#9aa3b5', 0.04); p2.position.set(px, ringH + 0.85, pz); scene.add(p2); posts.push(p2);
    const pad = box(0.3, 0.6, 0.3, '#d7262e', 0.08); pad.position.set(px, ringH + 1.3, pz); scene.add(pad); }
  const ropeC = ['#d7262e', '#ffffff', '#2d6cdf'];
  for (let r = 0; r < 3; r++) for (const [a, b] of [[[R, R], [-R, R]], [[-R, R], [-R, -R]], [[-R, -R], [R, -R]], [[R, -R], [R, R]]]) {
    const len = Math.hypot(a[0] - b[0], a[1] - b[1]); const rope = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, len, 8), mat(ropeC[r], 0.4));
    rope.position.set((a[0] + b[0]) / 2, ringH + 0.5 + r * 0.42, (a[1] + b[1]) / 2); rope.rotation.set(a[1] === b[1] ? 0 : Math.PI / 2, 0, a[1] === b[1] ? Math.PI / 2 : 0); scene.add(rope); }
  const crowdA = []; for (let i = 0; i < 70; i++) { const ang = (i / 70) * Math.PI * 2, rr = 7.5 + (i % 3) * 1.2; const f = new THREE.Group();
    const b = box(0.5, 0.6, 0.35, ['#ffffff', '#ffd23f', '#e94e77', '#2d6cdf', '#1b1b28'][i % 5], 0.08); b.position.y = 0.3; f.add(b); const h = box(0.36, 0.36, 0.36, ['#5a3a28', '#8a5a3c', '#c99a74', '#f0c8a0'][i % 4], 0.08); h.position.y = 0.82; f.add(h);
    f.position.set(Math.cos(ang) * rr, (i % 3) * 0.6, Math.sin(ang) * rr); f.lookAt(0, 0, 0); f.userData.ph = rnd() * 6; scene.add(f); crowdA.push(f); }
  for (let i = 0; i < 4; i++) { const sl = new THREE.SpotLight([0xffffff, 0xff4d3a, 0x2d6cdf, 0xffd23f][i], 140, 30, Math.PI / 8, 0.4, 1.2); sl.position.set(Math.cos(i * 1.57) * 6, 11, Math.sin(i * 1.57) * 6); sl.target.position.set(0, ringH, 0); scene.add(sl, sl.target);
    TICK.push((t) => { sl.target.position.set(Math.sin(t * 1.3 + i) * 2, ringH, Math.cos(t * 1.1 + i) * 2); }); }
  const k = hero({ shirt: '#111111', pants: '#111111', trim: '#ffffff', number: null });
  const opp = makeChar({ scale: 1.05, skin: '#6b4430', shirt: '#2f7a4a', pants: '#2f7a4a', trim: '#ffd23f', trimLines: true, hair: '#15100c' });
  const ref = makeChar({ scale: 0.95, skin: '#c99a74', shirt: '#ffffff', pants: '#111111', shorts: false, sleeves: true, trimLines: false, hair: '#3b2a1a' });
  ref.torso.children[0].material = new THREE.MeshStandardMaterial({ map: canvasTex(64, 64, (g) => { for (let x = 0; x < 64; x += 16) { g.fillStyle = '#ffffff'; g.fillRect(x, 0, 8, 64); g.fillStyle = '#111111'; g.fillRect(x + 8, 0, 8, 64); } }), roughness: 0.6 });
  addConfetti(120, V3(0, 0, 0));
  B.slam = 0.18 * DUR; B.climb = 0.32 * DUR; B.leap = 0.52 * DUR; B.hit = B.leap + 0.55; const cnt = [B.hit + 0.45, B.hit + 0.9, B.hit + 1.35];
  KICKS = [B.slam + 0.35, B.hit]; ev(0.1, 'crowd', -4); ev(B.slam + 0.35, 'boom', -2); ev(B.climb, 'riser', -6); ev(B.leap, 'whoosh', -2); ev(B.hit, 'boom', 2); ev(B.hit + 0.05, 'ooh', -2);
  cnt.forEach((x, i) => ev(x, i < 2 ? 'thud' : 'ding', i < 2 ? -4 : 0)); ev(cnt[2] + 0.05, 'airhorn', -4); ev(cnt[2] + 0.1, 'crowd', 0);
  const corner = V3(R - 0.35, ringH + 1.35, R - 0.35);
  CAM = [{ t: 0, p: [0, 2.8, 8.5], l: [0, 1.9, 0], fov: 44 }, { t: 0.3, p: [-2.2, 2.4, 7.4], l: [0, 1.9, 0], fov: 42 },
    { t: 0.31, p: [R + 1.4, 0.8, R + 2.4], l: [corner.x, corner.y + 0.6, corner.z], fov: 46, cut: true }, { t: (B.leap + 0.1) / DUR, p: [R + 1.2, 1.0, R + 2.0], l: [corner.x, corner.y + 0.8, corner.z], fov: 46 },
    { t: (B.leap + 0.15) / DUR, p: [-3.5, ringH + 0.5, 2.2], l: [0.6, ringH + 0.8, 0.6], fov: 48, cut: true }, { t: (B.hit + 0.3) / DUR, p: [-3.2, ringH + 0.4, 2.0], l: [0.6, ringH + 0.4, 0.6], fov: 48 },
    { t: (B.hit + 0.35) / DUR, p: [0.4, ringH + 2.6, 4.2], l: [0.6, ringH + 0.3, 0.6], fov: 44, cut: true }, { t: 1, p: [2.4, ringH + 1.6, 5.2], l: [0.4, ringH + 1, 0.4], fov: 44 }];
  render = (t) => { const base = ringH + 0.12;
    // opponent: squares up, gets slammed, stays down
    const down = t > B.slam + 0.35;
    pose(opp, !down ? { ...idle(t), x: 0.9, y: base, z: 0.6 + Math.sin(t * 2) * 0.3, ry: -Math.PI / 2, kL: 0.5, kR: 0.5, dip: -0.15, aL: [-1.2, 0.6], aR: [-1.2, -0.6], eL: -1.2, eR: -1.2 }
      : { x: 0.6, z: 0.6, y: base + 0.18, rx: -Math.PI / 2, ry: 0, aL: [-0.2, 1.3], aR: [-0.2, -1.3], lL: 0.1, lR: -0.1, hx: 0.2 });
    // Rodman: slam -> climb corner -> leap -> elbow -> pin -> celebrate
    let P;
    if (t < B.slam) P = { ...idle(t), x: -0.6, y: base, z: 0.6, ry: Math.PI / 2, kL: 0.5, kR: 0.5, dip: -0.15, aL: [-1.2, 0.6], aR: [-1.2, -0.6], eL: -1.2, eR: -1.2 };
    else if (t < B.climb) { const q = clamp01((t - B.slam) / 0.35); P = { x: lerp(-0.6, 0.2, q), y: base + Math.sin(q * Math.PI) * 0.3, z: 0.6, ry: Math.PI / 2, aL: [-2.6, 0.3], aR: [-2.6, -0.3], eL: -0.4, eR: -0.4, lean: 0.5 * q }; }
    else if (t < B.leap) { const q = smooth((t - B.climb) / (B.leap - B.climb - 0.2)); P = { ...walk(t, 0.6), x: lerp(0.2, corner.x, q), z: lerp(0.6, corner.z, q), y: lerp(base, corner.y - 0.2, q), ry: Math.PI / 4,
      ...(q >= 1 ? { ry: -3 * Math.PI / 4, aL: [-2.9, 0.4], aR: [-2.9, -0.4], eL: -0.2, eR: -0.2, kL: 0.3, kR: 0.3 } : {}) }; }
    else if (t < B.hit) { const q = clamp01((t - B.leap) / 0.55); const p = corner.clone().lerp(V3(0.6, base + 0.4, 0.6), q); p.y += Math.sin(q * Math.PI) * 1.2;
      P = { x: p.x, y: p.y, z: p.z, ry: -3 * Math.PI / 4, rx: 1.2 * q, aR: [-1.6, -0.2], eR: -2.2, aL: [-2.6, 0.5], lL: -0.4, lR: 0.2, kL: 1.0 }; }
    else if (t < cnt[2] + 0.2) P = { x: 0.6, z: 0.85, y: base + 0.3, rx: 1.35, ry: -3 * Math.PI / 4, aR: [-1.0, -0.4], eR: -2.0, aL: [-0.6, 0.6], lL: 0.2, lR: -0.1 };
    else P = { ...cheer(t), x: 0.3, z: 0.0, y: base, ry: Math.sin(t * 2) * 0.8 };
    pose(k, P);
    const rk = t > B.hit + 0.2 && t < cnt[2] + 0.3;
    pose(ref, rk ? { x: -0.4, z: 1.4, y: base - 0.15 + 0.1, rx: 1.3, ry: Math.PI / 2, aR: [t > cnt[0] - 0.15 && (((t - B.hit) * 2.2) % 1) < 0.5 ? -2.6 : -1.2, -0.2], eR: -0.1 }
      : { ...idle(t), x: -1.6, z: -1.6, y: base, ry: 0.6, aR: t > cnt[2] ? [-2.9, -0.2] : [0, -0.1] });
    crowdA.forEach((f) => { f.position.y = (f.userData.by ?? (f.userData.by = f.position.y)) + Math.max(0, Math.sin(t * 9 + f.userData.ph)) * (t > B.hit ? 0.35 : 0.1); });
    updConfetti(t, cnt[2]);
    let n = 0; cnt.forEach((x) => { if (t >= x) n++; });
    uiPop = n > 0 && t < cnt[2] + 0.4 ? [String(n), cnt[n - 1]] : t >= cnt[2] + 0.4 ? [X.pop || 'RODZILLA WINS', cnt[2] + 0.4] : null; };
} else if (BEAT === 'northkorea') {
  // exhibition game in a giant arena with a card-section mosaic; he sings on the mic, then plays (no leaders depicted)
  timeOfDay('indoor'); gymSet({ paint: '#2d4a8a', crowd: '#d7262e' });
  const mos = new THREE.Mesh(new THREE.PlaneGeometry(26, 7), new THREE.MeshBasicMaterial({ map: canvasTex(260, 70, (g) => {
    for (let y = 0; y < 70; y++) for (let x = 0; x < 260; x++) { const dx = (x - 130) / 30, dy = (y - 35) / 30, r = Math.hypot(dx, dy);
      g.fillStyle = r < 1 ? (Math.abs(dx) < 0.06 || Math.abs(dy) < 0.06 || Math.abs(r - 0.7) < 0.05 ? '#1b1b28' : '#e8721f') : ((x + y) % 2 ? '#d7262e' : '#c21d2a');
      if (r >= 1 && (y < 6 || y > 64)) g.fillStyle = '#ffffff'; g.fillRect(x, y, 1, 1); } }, true) }));
  mos.position.set(-3, 6.8, -12.3); scene.add(mos);
  const k = hero({ shirt: '#1b1b28', pants: '#1b1b28', trim: '#ffd23f', number: null, sleeves: true, shorts: false });
  const mic = new THREE.Group(); const mh = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.03, 0.26, 12), mat('#1d1f26', 0.3)); mh.position.y = -0.1;
  const mb = new THREE.Mesh(new THREE.SphereGeometry(0.07, 14, 10), mat('#9aa3b5', 0.3)); mb.position.y = 0.06; mic.add(mh, mb); scene.add(mic);
  const players = [0, 1, 2, 3].map((i) => makeChar({ scale: 1.0, skin: ['#c99a74', '#8a5a3c', '#e0b48a', '#5a3a28'][i], shirt: i % 2 ? '#ffffff' : '#d7262e', pants: i % 2 ? '#ffffff' : '#d7262e', trim: '#1b1b28', hair: '#15100c' }));
  const notes = []; for (let i = 0; i < 6; i++) { const nm = new THREE.Mesh(new THREE.PlaneGeometry(0.35, 0.35), new THREE.MeshBasicMaterial({ map: canvasTex(64, 64, (g) => { g.fillStyle = '#ffd23f'; g.font = '900 54px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('♪', 32, 34); }), transparent: true })); scene.add(nm); notes.push(nm); }
  ball.visible = true; B.game = 0.55 * DUR;
  ev(0.1, 'crowd', -6); ev(B.game, 'whoosh', -6); ev(B.game + 1.0, 'swish', 0); ev(B.game + 1.05, 'crowd', -2);
  CAMF = (t) => t < 0.18 * DUR ? { p: [0.5, 1.4, 11.5], l: [-2, 4.2, -8], fov: 52 }
    : t < B.game ? cutCam(t, headOf(k).add(V3(0, -0.4, 0)), [{ at: 0.18, ang: 0.4, dist: 4.2, h: 0.2 }, { at: 0.36, ang: -0.6, dist: 3.4, h: -0.7, look: 0.4, fov: 48 }])
    : cutCam(t, headOf(k).lerp(HOOP, 0.4), [{ at: 0, ang: 0.5, dist: 5.4, h: 0.6 }]);
  render = (t) => { const singing = t < B.game;
    if (singing) { pose(k, { ...idle(t), aR: [-1.35, -0.25], eR: -1.75, aL: [-1.0 + Math.sin(t * 2) * 0.3, 0.9], eL: -0.3, hx: -0.15 + Math.sin(t * 5) * 0.05, hy: Math.sin(t * 0.8) * 0.3 });
      mic.visible = true; mic.position.copy(handPos(k)).add(V3(0, 0.18, 0)); ball.visible = false;
      players.forEach((p, i) => pose(p, { ...idle(t + i), x: -3 + i * 1.6 + (i > 1 ? 1.4 : 0), z: -1.8, ry: 0 }));
      notes.forEach((nm, i) => { const q = ((t * 0.7 + i / 6) % 1); nm.visible = true; nm.position.copy(headOf(k)).add(V3(0.3 + q * 1.2 * (i % 2 ? 1 : -1), q * 1.4, 0.2)); nm.lookAt(camera.position); nm.material.opacity = 1 - q; }); }
    else { mic.visible = false; notes.forEach((nm) => { nm.visible = false; }); ball.visible = true; const j = clamp01((t - B.game) / 0.9);
      pose(k, { ...shootPose(j), x: 1.8, z: 1.2, ry: Math.atan2(HOOP.x - 1.8, -1.2) });
      const rel = B.game + 0.3, hit = B.game + 1.0; ball.position.copy(t < rel ? handPos(k) : t < hit ? arc(handPos(k), HOOP.clone().add(V3(0, 0.1, 0)), rel, hit - rel, t) : V3(HOOP.x, Math.max(0.16, HOOP.y - 4.9 * (t - hit) ** 2), 0));
      players.forEach((p, i) => pose(p, { ...(i === 1 ? shootPose(clamp01((t - B.game - 0.1) / 0.9)) : idle(t + i)), x: [3.0, 2.6, 0.5, 4.0][i], z: [-0.8, 1.9, -1.5, 1.2][i], ry: -Math.PI / 2 + i * 0.3 })); }
    crowdJump(t, singing ? 0.2 : (t > B.game + 1 ? 1 : 0.3)); setScore(...(X.sb || ['EXHIBITION', 'JAN 2014'])); };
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
} else if (BEAT === 'athens') {
  // Athens street hustle: whitewashed blocks, a temple on the hill, tourists, scooters, pigeons, a stall of shades / watches / DVDs
  timeOfDay('day'); const S = athensSet(); const mode = X.mode || 'hook';
  const k = hero({ shirt: '#f2f2f2', pants: '#3b5b8f', trim: '#f2f2f2', number: null, trimLines: false, scale: mode === 'hook' ? 1 : 0.9 });
  const bro = mode === 'hustle' ? realChar(0, { shirt: '#e8721f', pants: '#2b2e36', trim: '#e8721f', number: null, trimLines: false, hair: '#15100c', scale: 0.95 }) : null;
  const held = shades('#e8721f'); scene.add(held); const onHead = shades('#111111'); k.head.add(onHead); onHead.position.set(0, 0.69, 0.06); onHead.rotation.x = -1.1; onHead.visible = false;
  const coin = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.02, 20), new THREE.MeshStandardMaterial({ color: 0xf2c14e, metalness: 0.9, roughness: 0.2 })); coin.castShadow = true; scene.add(coin);
  const buyer = makeChar({ skin: '#f0c8a0', shirt: '#7fd1ff', pants: '#e9e2cf', trim: '#7fd1ff', hair: '#c9a46a', scale: 0.98, trimLines: false });
  const hat = box(0.7, 0.08, 0.7, '#f4e3b5', 0.03); hat.position.y = 0.68; buyer.head.add(hat); const hatTop = box(0.42, 0.18, 0.42, '#f4e3b5', 0.05); hatTop.position.y = 0.78; buyer.head.add(hatTop);
  const cam2 = box(0.22, 0.14, 0.1, '#1d1f26', 0.03); scene.add(cam2);
  if (mode === 'hook') {
    B.show = 0.12 * DUR; B.on = 0.55 * DUR;
    ev(0.05, 'whoosh', -4); ev(B.show, 'pop', -2); ev(B.on, 'ding', -2); KICKS = [B.on];
    buyer.root.visible = false; cam2.visible = false;
    CAMF = (t) => t < B.show ? { p: [1.2 - t * 0.8, 1.7, 2.6 + t * 0.8], l: [0.9, 1.35, -1.3], fov: 36 }
      : cutCam(t, headOf(k).add(V3(0, -0.45, 0)), [{ at: B.show / DUR, ang: 0.35, dist: 3.0, h: 0.1, spin: -0.1 }, { at: (B.on - 0.1) / DUR, ang: -0.55, dist: 2.6, h: -0.35, look: 0.2, fov: 40, spin: 0.12 }, { at: 0.8, ang: 0.2, dist: 4.6, h: 0.5, spin: 0.08 }]);
    render = (t) => { const up = smooth((t - B.show) / 0.35), put = smooth((t - B.on + 0.35) / 0.35);
      pose(k, { ...idle(t), z: -1.75, aR: [lerp(-0.4, -1.55, up) - put * 1.3, -0.25 + put * 0.15], eR: lerp(-0.6, -0.2, up) - put * 1.0, aL: [-0.5, 0.3], eL: -0.9, hy: Math.sin(t * 0.9) * 0.2, hx: -0.05 });
      if (t < B.on) { held.visible = true; held.position.copy(handPos(k)).add(V3(0, 0.12, 0.08)); held.rotation.set(0, Math.sin(t * 3) * 0.3, 0); onHead.visible = false; }
      else { held.visible = false; onHead.visible = true; }
      coin.visible = false;
      uiPop = t > B.on + 0.15 ? [X.pop || 'SHADES? WATCHES?', B.on + 0.15] : null; };
  } else {
    // hustle: Giannis sells to a tourist (coin flips), big bro works the crowd with watches; hard cuts between the brothers
    B.sales = [0.18, 0.46, 0.72].map((u) => u * DUR); const watch = new THREE.Mesh(new THREE.TorusGeometry(0.09, 0.025, 8, 20), new THREE.MeshStandardMaterial({ color: 0xf2c14e, metalness: 0.9, roughness: 0.25 })); scene.add(watch);
    B.sales.forEach((s) => { ev(s, 'whoosh', -8); ev(s + 0.45, 'ding', -2); }); KICKS = B.sales.map((s) => s + 0.45);
    CAMF = (t) => { const g = headOf(k).add(V3(0, -0.5, 0)), b = bro ? headOf(bro).add(V3(0, -0.5, 0)) : g;
      const u = t / DUR; return u < 0.3 ? cutCam(t, g.clone().lerp(headOf(buyer), 0.5), [{ at: 0, ang: -0.1, dist: 4.4, h: 0.5, spin: 0.08 }])
        : u < 0.56 ? cutCam(t, b, [{ at: 0.3, ang: 0.5, dist: 3.4, h: -0.2, look: 0.2, fov: 42, spin: 0.12 }])
        : u < 0.8 ? cutCam(t, g, [{ at: 0.56, ang: -0.45, dist: 3.0, h: -0.2, look: 0.15, fov: 42, spin: -0.1 }])
        : { p: [0.6 + (t - 0.8 * DUR) * 0.6, 3.6, 7.5], l: [0, 1.1, -1.2], fov: 44 }; };
    render = (t) => { let i = 0; while (i < 2 && t >= B.sales[i + 1]) i++; const s = B.sales[i], q = clamp01((t - s) / 0.45);
      pose(k, { ...idle(t), z: -1.75, x: -0.5, aR: [lerp(-0.4, -1.5, Math.sin(Math.PI * q)), -0.2], eR: -0.4, aL: [-0.5, 0.3], eL: -0.9, ry: 0.6 });
      held.visible = q < 0.55; held.position.copy(handPos(k)).add(V3(0, 0.1, 0.1));
      pose(buyer, { ...idle(t + 1), x: 1.0, z: -0.1, ry: -2.42, aR: [-1.2 * Math.sin(Math.PI * q), -0.1], eR: -0.5 }); cam2.position.copy(handPos(buyer, 0)).add(V3(0, 0.05, 0.1));
      coin.visible = q > 0.25 && q < 1; coin.position.copy(arc(handPos(buyer), handPos(k).add(V3(0, 0.1, 0)), s + 0.12, 0.33, t)); coin.rotation.x = t * 20;
      if (bro) { pose(bro, { ...walk(t, 0.4), x: 2.0 + Math.sin(t * 0.9) * 1.1, z: -0.6, ry: Math.PI / 2 * Math.sign(Math.cos(t * 0.9)) * 0.6, aR: [-1.4 + Math.sin(t * 7) * 0.25, -0.5], eR: -0.3, aL: [-0.6, 0.3] });
        watch.position.copy(handPos(bro)).add(V3(0, 0.1, 0.05)); watch.rotation.set(t * 3, t * 2, 0); }
      uiPop = t > s + 0.45 ? [`SOLD x${i + 1}`, s + 0.45] : null; if (t > 0.8 * DUR) uiPop = [X.pop || 'SIDEWALK CEOs', 0.8 * DUR]; };
  }
} else if (BEAT === 'papers') {
  // a government office: no papers (he grows up in the waiting chair while the calendar flips) ... or the APPROVED stamp + passport
  timeOfDay('indoor'); ground('#3a3d4a'); const yes = X.mode === 'yes';
  const ft = canvasTex(512, 512, (g) => { for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) { g.fillStyle = (x + y) % 2 ? '#c9cdd6' : '#b7bcc8'; g.fillRect(x * 64, y * 64, 64, 64); } });
  ft.wrapS = ft.wrapT = THREE.RepeatWrapping; ft.repeat.set(4, 3);
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(18, 12), new THREE.MeshStandardMaterial({ map: ft, roughness: 0.3 })); fl.rotation.x = -Math.PI / 2; fl.position.y = 0.01; fl.receiveShadow = true; scene.add(fl);
  const wall = box(18, 6, 0.3, '#e9e3d3', 0.04); wall.position.set(0, 3, -4.2); scene.add(wall);
  const win = box(3, 2, 0.1, '#bfe6ff', 0.03); win.material.emissive = col('#7fb7ff'); win.material.emissiveIntensity = 0.4; win.position.set(-4.5, 3.2, -4.0); scene.add(win);
  for (let i = 0; i < 9; i++) { const sl = box(3.1, 0.06, 0.12, '#f4f4f4', 0.02); sl.position.set(-4.5, 2.3 + i * 0.22, -3.92); scene.add(sl); TICK.push((t) => { sl.rotation.x = 0.6 + Math.sin(t * 0.8 + i) * 0.05; }); }
  const desk = box(2.8, 0.95, 1.2, '#7a5a3c', 0.05); desk.position.set(1.4, 0.48, -1.7); scene.add(desk);
  const clerk = makeChar({ skin: '#e0b48a', shirt: '#f4f4f4', pants: '#2b2e36', trim: '#f4f4f4', hair: '#5a4632', sleeves: true, shorts: false, trimLines: false });
  const tie = box(0.1, 0.42, 0.03, '#2d4a8a', 0.02); tie.position.set(0, 0.5, 0.215); clerk.torso.add(tie);
  for (let i = 0; i < 6; i++) { const st = box(0.42, 0.12 + (i % 3) * 0.25, 0.32, '#fbfbff', 0.01); st.position.set(0.4 + i * 0.36, 0.98 + (0.12 + (i % 3) * 0.25) / 2, -1.8 + (i % 2) * 0.25); scene.add(st); }
  const papers = []; for (let i = 0; i < 26; i++) { const p = new THREE.Mesh(new THREE.PlaneGeometry(0.3, 0.4), new THREE.MeshStandardMaterial({ color: 0xffffff, side: THREE.DoubleSide, roughness: 0.8 }));
    const ph = rnd() * 10, r = 1.5 + rnd() * 2.5; scene.add(p); papers.push(p); TICK.push((t) => { const a = t * 0.9 + ph; p.position.set(1.4 + Math.cos(a) * r, 1.2 + ((t * 0.35 + ph) % 3), -1.5 + Math.sin(a) * r * 0.6); p.rotation.set(t * 2 + ph, t * 1.3, ph); }); }
  // wall clock with spinning hands + flip calendar
  const clock = new THREE.Mesh(new THREE.CircleGeometry(0.55, 40), mat('#ffffff', 0.4)); clock.position.set(3.5, 4.3, -4.02); scene.add(clock);
  const rimC = new THREE.Mesh(new THREE.TorusGeometry(0.56, 0.05, 8, 40), mat('#2b2e36')); rimC.position.copy(clock.position); scene.add(rimC);
  const hands = [0.42, 0.3].map((L, i) => { const h = box(0.04, L, 0.02, '#1b1b28', 0.01); h.geometry.translate(0, L / 2, 0); h.position.set(3.5, 4.3, -3.98); scene.add(h); return h; });
  TICK.push((t) => { const sp = yes ? 1 : 14; hands[0].rotation.z = -t * sp; hands[1].rotation.z = -t * sp / 12; });
  const calTex = canvasTex(256, 320, () => {}); const cal = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 1.4), new THREE.MeshBasicMaterial({ map: calTex })); cal.position.set(-1.3, 3.6, -4.02); scene.add(cal);
  const drawCal = (top, big) => { const g = calTex.image.getContext('2d'); g.fillStyle = '#ffffff'; g.fillRect(0, 0, 256, 320); g.fillStyle = '#d7262e'; g.fillRect(0, 0, 256, 80);
    g.fillStyle = '#fff'; g.font = '900 52px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(top, 128, 42);
    g.fillStyle = '#1b1b28'; g.font = '900 96px "DejaVu Sans", sans-serif'; g.fillText(big, 128, 200); calTex.needsUpdate = true; };
  // the big rubber stamp + the stamped sheet
  const stamp = new THREE.Group(); const sb = box(0.5, 0.14, 0.34, yes ? '#2f9e44' : '#c21d2a', 0.03); stamp.add(sb);
  const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.08, 0.35, 14), mat('#5a3a28')); sh.position.y = 0.24; stamp.add(sh);
  const knob = new THREE.Mesh(new THREE.SphereGeometry(0.12, 14, 10), mat('#5a3a28')); knob.position.y = 0.45; stamp.add(knob); scene.add(stamp);
  const mark = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 0.55), new THREE.MeshBasicMaterial({ transparent: true, map: canvasTex(512, 176, (g) => {
    g.strokeStyle = yes ? '#2f9e44' : '#c21d2a'; g.lineWidth = 14; g.strokeRect(10, 10, 492, 156); g.fillStyle = yes ? '#2f9e44' : '#c21d2a';
    g.font = '900 96px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(yes ? 'APPROVED' : 'NO PAPERS', 256, 92); }) }));
  mark.position.set(1.0, 1.0, -1.25); mark.rotation.set(-Math.PI / 2, 0, 0.12); scene.add(mark);
  const sheet = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 1.0), mat('#fbfbff', 0.8)); sheet.rotation.x = -Math.PI / 2; sheet.position.set(1.0, 0.975, -1.3); scene.add(sheet);
  const passport = new THREE.Group(); const cover = box(0.32, 0.44, 0.05, '#1d3f8a', 0.02); passport.add(cover);
  const crest = box(0.14, 0.14, 0.01, '#f2c14e', 0.01); crest.position.set(0, 0.05, 0.03); passport.add(crest); scene.add(passport); passport.visible = false;
  const k = hero({ shirt: '#f2f2f2', pants: '#3b5b8f', trim: '#f2f2f2', number: null, trimLines: false });
  const chairs = []; for (let i = 0; i < 4; i++) { const c = new THREE.Group(); const seat = box(0.7, 0.12, 0.7, '#2d6cdf', 0.04); seat.position.y = 0.48; c.add(seat);
    const back = box(0.7, 0.7, 0.1, '#2d6cdf', 0.04); back.position.set(0, 0.85, -0.32); c.add(back); for (const [lx, lz] of [[-0.3, -0.3], [0.3, -0.3], [-0.3, 0.3], [0.3, 0.3]]) { const l = box(0.06, 0.45, 0.06, '#9aa3b5', 0.02); l.position.set(lx, 0.22, lz); c.add(l); }
    c.position.set(-3.6 + i * 0.85, 0, -0.6); scene.add(c); chairs.push(c); }
  addConfetti(yes ? 110 : 0, V3(0, 0, -1));
  B.stamp = (yes ? 0.4 : 0.62) * DUR; KICKS = [B.stamp]; ev(B.stamp, 'boom', 0); ev(B.stamp + 0.05, yes ? 'ding' : 'pop', -2); if (yes) ev(B.stamp + 0.4, 'crowd', -6); else ev(0.1, 'whoosh', -10);
  const top = { p: [1.05, 3.7, 0.55], l: [1.0, 1.0, -1.25], fov: 42 };
  CAMF = yes ? (t) => shotCam(t, [{ at: 0, p: [1.4, 1.9, 3.8], l: [0.3, 1.3, -0.9], fov: 46, drift: [-0.25, 0, -0.1] }, { at: (B.stamp - 0.45) / DUR, ...top },
      { at: (B.stamp + 0.35) / DUR, p: [-0.7, 1.45, 2.7], l: [-0.4, 1.75, -0.4], fov: 42, drift: [0.3, 0.05, -0.1] }, { at: 0.82, p: [2.9, 2.5, 4.6], l: [0, 1.5, -1], fov: 46, drift: [-0.3, 0, 0] }])
    : (t) => shotCam(t, [{ at: 0, p: [-1.9, 1.7, 2.8], l: [-2.75, 1.1, -0.6], fov: 44, drift: [-0.15, 0, -0.15] }, { at: 0.32, p: [-4.4, 1.35, 1.9], l: [-2.6, 1.2, -0.7], fov: 42, drift: [0.15, 0, -0.1] },
      { at: (B.stamp - 0.4) / DUR, ...top }, { at: (B.stamp + 0.8) / DUR, p: [-0.6, 2.8, 5.8], l: [-0.8, 1.2, -1.2], fov: 50, drift: [0.3, 0, 0] }]);
  render = (t) => { const ss = clamp01((t - B.stamp + 0.35) / 0.35), up = clamp01((t - B.stamp) / 0.4);
    stamp.position.set(1.0, 1.08 + (1 - Math.sin(Math.PI * Math.min(1, ss + up * 0.5))) * 0.9 * (t < B.stamp ? 1 : up), -1.25); stamp.rotation.z = 0.12;
    mark.visible = t >= B.stamp; mark.scale.setScalar(t >= B.stamp ? 1 + Math.max(0, 0.4 - (t - B.stamp)) : 1);
    pose(clerk, { ...idle(t), x: 1.4, z: -2.6, aR: [-1.2 + (t < B.stamp + 0.2 ? Math.sin(Math.PI * ss) * -0.6 : 0), -0.2], eR: -0.8, aL: [-0.8, 0.2], eL: -1.0 });
    if (!yes) { const grow = smooth(t / (B.stamp)); k.root.scale.setScalar(lerp(0.45, 1.0, grow));
      pose(k, { ...sitPose(), x: -3.6 + 0.85, z: -0.55, y: -0.4 + 0.0, hx: 0.2 + Math.sin(t * 2) * 0.1, aL: [-0.6, 0.2], aR: [-0.6, -0.2], eL: -1.2, eR: -1.2, hy: Math.sin(t * 0.7) * 0.4 });
      k.root.position.y = 0.57 - 0.63 * k.root.scale.x;   // thighs rest on the seat top (0.54) at every age drawCal('YEAR', String(Math.min(2012, 1994 + Math.floor(18 * clamp01(t / B.stamp)))));
      uiPop = t > B.stamp + 0.15 ? [X.pop || 'STATELESS', B.stamp + 0.15] : null; }
    else { const got = t > B.stamp + 0.25; drawCal('MAY 9', '2013');
      pose(k, got ? { ...cheer(t), x: -0.4, z: -0.4, ry: 0.3, aL: [-2.8, 0.5], aR: [-2.9, -0.2], eR: -0.1 } : { ...idle(t), x: -0.4, z: -0.4, ry: 0.5, aR: [-0.6, -0.2], eR: -0.9 });
      passport.visible = t > B.stamp + 0.05; if (passport.visible) { const a = clamp01((t - B.stamp - 0.05) / 0.3); passport.position.copy(V3(1.0, 1.1, -1.25).lerp(handPos(k).add(V3(0, 0.25, 0)), smooth(a))); passport.rotation.set(0, t * (got ? 2 : 9), 0); }
      updConfetti(t, B.stamp + 0.2); uiPop = t > B.stamp + 0.3 ? [X.pop || 'CITIZEN!', B.stamp + 0.3] : null; }
    };
} else if (BEAT === 'sepolia') {
  // the Sepolia courts: kids chase each other, a coach spots the skinny one... dunk... then the walk to practice as the bus flies past
  timeOfDay('day'); const S = athensSet({ noStall: true });
  const ct = (x, c) => { const pl = new THREE.Mesh(new THREE.PlaneGeometry(9, 6.5), mat(c, 0.85)); pl.rotation.x = -Math.PI / 2; pl.position.set(x, 0.02, 1.2); pl.receiveShadow = true; scene.add(pl);
    const ln = new THREE.Mesh(new THREE.RingGeometry(0.9, 0.98, 40), new THREE.MeshBasicMaterial({ color: 0xffffff })); ln.rotation.x = -Math.PI / 2; ln.position.set(x, 0.03, 1.2); scene.add(ln); };
  ct(-5.6, '#3f7a52'); ct(3.6, '#b2523a');
  const fm = mat('#9aa3b5', 0.4); for (let i = 0; i < 12; i++) { const p = box(0.08, 2.4, 0.08, fm, 0.02); p.position.set(-10 + i * 1.8, 1.2, -1.9); scene.add(p); }
  const fence = new THREE.Mesh(new THREE.PlaneGeometry(20, 2.3), new THREE.MeshStandardMaterial({ map: canvasTex(256, 64, (g) => { g.strokeStyle = '#c9d0db'; g.lineWidth = 1.5; for (let i = -64; i < 256; i += 8) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i + 64, 64); g.moveTo(i + 64, 0); g.lineTo(i, 64); g.stroke(); } }), transparent: true, side: THREE.DoubleSide }));
  fence.material.map.wrapS = THREE.RepeatWrapping; fence.material.map.repeat.set(6, 1); fence.position.set(0, 1.2, -1.9); scene.add(fence);
  const steel = mat('#5f6b7a', 0.4); const pole = box(0.22, 3.6, 0.22, steel, 0.04); pole.position.set(HOOP.x + 1.4, 1.8, 0); scene.add(pole);
  const bb = box(0.1, 1.1, 1.8, '#ffffff', 0.03); bb.position.set(HOOP.x + 0.42, 3.45, 0); scene.add(bb);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.025, 10, 40), mat('#ff5a1f', 0.4)); rim.rotation.x = Math.PI / 2; rim.position.copy(HOOP); scene.add(rim);
  const kids = [0, 1, 2].map((i) => makeChar({ scale: 0.62, skin: ['#5a3a28', '#c99a74', '#8a5a3c'][i], shirt: ['#ffd23f', '#2d6cdf', '#e94e77'][i], pants: '#3b5b8f', trim: '#ffffff', hair: '#15100c', trimLines: false }));
  const k = hero({ scale: 0.82, shirt: '#f2f2f2', pants: '#3b5b8f', trim: '#f2f2f2', number: null, trimLines: false });
  const coach = makeChar({ skin: '#e0b48a', shirt: '#2d4a8a', pants: '#2b2e36', trim: '#ffffff', hair: '#8a8a8a', sleeves: true, shorts: false, trimLines: false });
  const cap = box(0.64, 0.12, 0.7, '#d7262e', 0.04); cap.position.set(0, 0.63, 0.05); coach.head.add(cap);
  const whistle = box(0.08, 0.06, 0.12, '#c9d0db', 0.02); scene.add(whistle);
  const bag = box(0.55, 0.32, 0.3, '#d7262e', 0.08); scene.add(bag);
  const bus = new THREE.Group(); const bbody = box(7.5, 2.4, 2.3, '#2d6cdf', 0.25); bbody.position.y = 1.5; bus.add(bbody);
  for (let i = 0; i < 6; i++) { const w = box(0.9, 0.8, 2.34, '#bfe6ff', 0.05); w.position.set(-2.8 + i * 1.15, 1.9, 0); bus.add(w); }
  for (const wx of [-2.5, 2.5]) for (const wz of [-1.1, 1.1]) { const wh = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.45, 0.3, 18), mat('#1d1f26')); wh.rotation.x = Math.PI / 2; wh.position.set(wx, 0.45, wz); bus.add(wh); }
  const bsign = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 0.6), new THREE.MeshBasicMaterial({ map: canvasTex(256, 64, (g) => { g.fillStyle = '#111'; g.fillRect(0, 0, 256, 64); g.fillStyle = '#ffd23f'; g.font = '900 44px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('BUS', 128, 34); }) }));
  bsign.position.set(0, 2.45, 1.17); bus.add(bsign); scene.add(bus);
  ball.visible = true; B.spot = 0.2 * DUR; B.drive = 0.36 * DUR; B.dunk = B.drive + 1.0; B.walk = 0.72 * DUR;
  KICKS = [B.dunk]; ev(B.spot, 'ding', -2); ev(B.spot + 0.05, 'pop', -4); ev(B.dunk, 'rim', 0); ev(B.dunk + 0.05, 'boom', -2); ev(B.walk + 0.4, 'whoosh', 0);
  CAMF = (t) => shotCam(t, [{ at: 0, p: [-2.4, 1.7, 6.4], l: [-4.6, 0.9, 1.2], fov: 46, drift: [0.4, 0, -0.2] }, { at: B.spot / DUR, p: [-0.4, 1.5, 6.2], l: [-1.4, 1.1, 1.8], fov: 44, drift: [-0.15, 0, -0.2] },
    { at: B.drive / DUR, p: [0.4, 1.4, 5.8], l: [2.2, 1.2, 0.8], fov: 46, drift: [0.6, 0, -0.2] }, { at: (B.dunk - 0.35) / DUR, p: [3.1, 1.1, 4.0], l: [4.6, 2.5, 0], fov: 48, drift: [0.1, 0.05, -0.1] },
    { at: B.walk / DUR, p: [4.6, 1.5, -4.5], l: [-0.5, 1.0, -3.0], fov: 48, drift: [0, 0, 0] }]);
  render = (t) => { kids.forEach((c, i) => { const a = t * 1.6 + i * 2.1; pose(c, { ...walk(t + i, 1.2), x: -5.6 + Math.cos(a) * 2.4, z: 1.2 + Math.sin(a) * 1.6, ry: -a }); });
    if (t < B.drive) { const a = t * 1.6 + 6.3; pose(k, t < B.spot ? { ...walk(t, 1.2), x: -5.6 + Math.cos(a) * 2.4, z: 1.2 + Math.sin(a) * 1.6, ry: -a } : { ...idle(t), x: -2.8, z: 1.4, ry: -0.6, hy: -0.4 });
      ball.position.set(-1.2, 0.16, 2.4); pose(coach, t < B.spot ? { ...walk(t, 0.6), x: lerp(-1.0, 0.0, t / B.spot), z: 2.6, ry: -Math.PI / 2 } : { ...idle(t), x: 0.0, z: 2.6, ry: -Math.PI / 2 - 0.3, aR: [-1.55, -0.3], eR: -0.05, wR: 0.2 });
      uiPop = t > B.spot ? [X.pop || 'SPOTTED!', B.spot] : null; }
    else if (t < B.walk) { const j = clamp01((t - B.drive) / 0.75), hang = t > B.dunk && t < B.dunk + 0.55;
      if (t < B.dunk - 0.5) { const x = lerp(-0.5, 4.2, smooth(j)); pose(k, { ...dribble(t, { sp: 1.1 }), x, z: lerp(1.2, 0.2, j), ry: Math.PI / 2 }); ball.position.copy(ballAtDribble(k, t)); }
      else { const jj = clamp01((t - B.dunk + 0.5) / 0.5); pose(k, { x: lerp(4.2, 4.8, jj), z: 0.2, ry: Math.PI / 2, y: hang ? 1.3 : (t < B.dunk ? jj * 1.3 : Math.max(0, 1.3 - (t - B.dunk - 0.55) * 4)), aR: [-3.0, -0.1], eR: -0.1, aL: [-1.6, 0.3], kL: 1.2, kR: 0.5, lL: -0.6, hx: -0.3 });
        ball.position.copy(t < B.dunk ? handPos(k) : V3(HOOP.x, Math.max(0.16, HOOP.y - 0.25 - 4.9 * (t - B.dunk) ** 2), 0.05)); }
      pose(coach, { ...cheer(t), x: 0.0, z: 2.6, ry: Math.PI / 2 }); whistle.visible = false;
      uiPop = t > B.dunk ? [X.pop2 || 'FILATHLITIKOS', B.dunk] : null; }
    else { const w = t - B.walk; pose(k, { ...walk(t, 0.75), x: lerp(-6, 1.5, w / (DUR - B.walk)), z: -3.0, ry: Math.PI / 2, aR: [-0.3, -0.5], eR: -1.2 }); ball.position.set(-1.2, 0.16, 2.4);
      bag.position.copy(handPos(k)).add(V3(0, -0.1, 0.25)); pose(coach, { ...idle(t), x: 0.0, z: 2.6 }); uiPop = t > B.walk + 0.6 ? [X.pop3 || 'NO BUS FARE', B.walk + 0.6] : null; }
    bag.visible = t >= B.walk; whistle.position.copy(handPos(coach)).add(V3(0, 0.1, 0.05));
    bus.position.set(t < B.walk ? -40 : lerp(-26, 30, clamp01((t - B.walk) / 2.0)), 0, -6.6); };
} else if (BEAT === 'snowrun') {
  // rookie year: wires his money home, no cab fare, runs to the arena through the snow; a fan pulls over and gives him a ride
  timeOfDay('snow'); ground('#eef3fb'); const snow = particles(1600, 'snow', { x: 26, y: 10, z: 16, c: V3(2, 0, -2) });
  const road = new THREE.Mesh(new THREE.PlaneGeometry(160, 5), mat('#c9d2e0', 0.9)); road.rotation.x = -Math.PI / 2; road.position.set(0, 0.01, -1.5); road.receiveShadow = true; scene.add(road);
  const sw = new THREE.Mesh(new THREE.PlaneGeometry(160, 3), mat('#f6f9ff', 0.9)); sw.rotation.x = -Math.PI / 2; sw.position.set(0, 0.015, -5.5); scene.add(sw);
  const shopC = ['#7a2232', '#3d5a80', '#5a3d2b', '#2f5d4a', '#6b4a8a'];
  for (let i = 0; i < 14; i++) { const h = 3.4 + (i % 3) * 1.2, s = box(4.6, h, 3, shopC[i % 5], 0.06); s.position.set(-24 + i * 4.8, h / 2, -8.6); scene.add(s);
    const win = box(2.2, 1.3, 0.1, '#ffe0a0', 0.03); win.material.emissive = col('#ffb347'); win.material.emissiveIntensity = 0.6; win.position.set(-24 + i * 4.8 - 0.6, 1.4, -7.08); scene.add(win);
    const roofS = box(4.7, 0.25, 3.1, '#f4f7fc', 0.08); roofS.position.set(-24 + i * 4.8, h + 0.1, -8.6); scene.add(roofS); }
  const mt = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 0.8), new THREE.MeshBasicMaterial({ map: canvasTex(512, 112, (g) => { g.fillStyle = '#ffd23f'; g.fillRect(0, 0, 512, 112); g.fillStyle = '#111'; g.font = '900 62px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('MONEY TRANSFER', 256, 60); }) }));
  mt.position.set(-4.8, 3.0, -7.05); scene.add(mt); TICK.push((t) => { mt.material.color.setScalar(0.8 + 0.2 * Math.abs(Math.sin(t * 5))); });
  for (let i = 0; i < 8; i++) { const lp = box(0.12, 3.4, 0.12, '#2b2e36', 0.03); lp.position.set(-14 + i * 5, 1.7, -6.9); scene.add(lp); const bulb = box(0.4, 0.2, 0.4, '#fff6dd', 0.05); bulb.material.emissive = col('#ffd59a'); bulb.position.set(-14 + i * 5, 3.45, -6.9); scene.add(bulb);
    const pl = new THREE.PointLight(0xffd59a, 10, 8, 1.6); pl.position.set(-14 + i * 5, 3.2, -6.2); scene.add(pl); }
  for (let i = 0; i < 10; i++) { const bank = box(2.4 + rnd(), 0.5, 1.1, '#ffffff', 0.25); bank.position.set(-20 + i * 4.6, 0.2, 1.4); scene.add(bank); }
  const arena = box(12, 6, 6, '#2b2e36', 0.1); arena.position.set(26, 3, -10); scene.add(arena);
  const asign = new THREE.Mesh(new THREE.PlaneGeometry(6, 1.2), new THREE.MeshBasicMaterial({ map: canvasTex(512, 100, (g) => { g.fillStyle = '#00471b'; g.fillRect(0, 0, 512, 100); g.fillStyle = '#eee1c6'; g.font = '900 64px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('ARENA', 256, 54); }) }));
  asign.position.set(26, 5, -6.95); scene.add(asign);
  const k = hero({ shirt: '#7fb7ff', pants: '#2b2e36', trim: '#7fb7ff', number: null, sleeves: true, shorts: false, trimLines: false });
  const bills = []; for (let i = 0; i < 14; i++) { const b = new THREE.Mesh(new THREE.PlaneGeometry(0.3, 0.14), new THREE.MeshBasicMaterial({ color: 0x5fbf6a, side: THREE.DoubleSide })); scene.add(b); bills.push(b); }
  const suv = car(-30, -2.6, '#c9302c'); suv.scale.setScalar(1.05);
  B.send = 0.04 * DUR; B.run = 0.28 * DUR; B.stop = 0.68 * DUR; B.in = B.stop + 0.7;
  const xRun = (t) => t < B.run ? -4.6 : -4.6 + (t - B.run) * 4.2;
  ev(B.send, 'whoosh', -6); ev(B.run, 'squeak', -6); ev(B.stop - 0.6, 'whoosh', -4); ev(B.stop, 'ding', -2); ev(B.in, 'pop', -2);
  const xs = xRun(B.stop);
  CAMF = (t) => { const h = headOf(k).add(V3(0, -0.5, 0));
    if (t > B.stop - 0.6) return shotCam(t, [{ at: (B.stop - 0.6) / DUR, p: [xs + 3.6, 4.4, 1.8], l: [xs, 0.8, -3.6], fov: 46, drift: [-0.3, 0, 0] }, { at: (B.in + 0.1) / DUR, p: [xs - 3, 2.6, 5.5], l: [xs + 3, 1.0, -2.6], fov: 50, drift: [0.6, 0, 0] }]);
    return cutCam(t, t < B.run ? h.clone().lerp(V3(-4.8, 2.6, -7), 0.3) : h, [{ at: 0, ang: 0.25, dist: 4.4, h: 0.3, spin: 0.08 }, { at: B.run / DUR, ang: 1.25, dist: 3.4, h: -0.2, spin: -0.1 },
      { at: 0.46, ang: -1.1, dist: 2.8, h: -0.4, look: 0.25, fov: 46, spin: 0.08 }]); };
  render = (t) => { updParticles(snow, t); const x = Math.min(xRun(t), xRun(B.stop));
    if (t < B.run) pose(k, { ...idle(t), x, z: -5.6, ry: 0.2, aR: [-0.3 - Math.sin(t * 3) * 0.2, -0.3], eR: -0.9, hx: -0.4 + Math.sin(t * 2) * 0.1 });
    else if (t < B.stop) pose(k, { ...walk(t, 1.7), x, z: -5.3, ry: Math.PI / 2, lean: 0.35 });
    else if (t < B.in) pose(k, { ...idle(t), x, z: lerp(-5.3, -3.8, smooth((t - B.stop) / 0.6)), ry: Math.PI, aR: [-1.2, -0.3], eR: -0.3 });
    k.root.visible = t < B.in;
    bills.forEach((b, i) => { const q = (t - B.send - i * 0.12); b.visible = q > 0 && q < 2.2; b.position.set(-4.6 - q * (1.5 + i * 0.1), 1.4 + q * (1.2 + (i % 3) * 0.3), -6 - q * 0.6 + Math.sin(q * 3 + i) * 0.3); b.rotation.set(q * 4 + i, q * 3, i); });
    const sx = t < B.stop - 1.2 ? -30 : t < B.stop ? lerp(-22, x - 0.4, smooth((t - B.stop + 1.2) / 1.2)) : t < B.in + 0.3 ? x - 0.4 : x - 0.4 + (t - B.in - 0.3) ** 2 * 6;
    suv.position.set(sx, 0, -2.6);
    uiPop = t > B.in ? [X.pop3 || 'FREE RIDE', B.in] : t > B.stop ? [X.pop2 || 'NEED A RIDE?', B.stop] : t > B.run ? [X.pop || 'NO CAB FARE', B.run] : null; };
} else if (BEAT === 'finals') {
  // 2021 Finals: down 0-2 to Booker's Suns; spin past the defender, rim-rattling dunk, the series flips to 4-2
  timeOfDay('indoor'); gymSet({ paint: TEAM[0], crowd: TEAM[0] });
  const k = hero(); const opp = realChar(0, { shirt: X.oppShirt || '#1d1160', pants: X.oppShirt || '#1d1160', trim: X.oppTrim || '#e56020', number: X.oppNum ?? null, numFg: '#ffffff', numBg: X.oppTrim || '#e56020', hair: '#15100c' });
  const helpers = [0, 1].map((i) => makeChar({ skin: ['#c99a74', '#5a3a28'][i], shirt: X.oppShirt || '#1d1160', pants: X.oppShirt || '#1d1160', trim: X.oppTrim || '#e56020', hair: '#15100c' }));
  addConfetti(130, V3(2, 0, 0)); ball.visible = true; const pfB = poof(V3(1.6, 0.3, 0.6));
  B.spin = 0.24 * DUR; B.fall = B.spin + 0.35; B.dunk = B.spin + 1.25; B.flip = B.dunk + 0.5;
  KICKS = [B.spin + 0.2, B.dunk]; ev(0.1, 'crowd', -10); ev(B.spin, 'squeak', -2); ev(B.fall, 'thud', -2); ev(B.fall + 0.05, 'ooh', -2); ev(B.dunk, 'rim', 0); ev(B.dunk + 0.03, 'boom', 0); ev(B.dunk + 0.1, 'crowd', 0);
  [0, 1, 2, 3].forEach((i) => ev(B.flip + i * 0.4, 'ding', -4)); ev(B.flip + 1.7, 'airhorn', -2);
  CAMF = (t) => shotCam(t, [{ at: 0, p: [3.8, 1.6, 3.8], l: [-0.4, 1.3, 1.3], fov: 40, drift: [-0.15, 0, 0] },
    { at: B.spin / DUR, p: [-2.6, 0.9, 3.8], l: [0.6, 0.9, 1.2], fov: 48, drift: [0.3, 0, 0] },
    { at: (B.dunk - 0.5) / DUR, p: [6.7, 0.9, 3.3], l: [4.6, 2.4, 0.1], fov: 50, drift: [0, 0.05, 0] },
    { at: (B.flip + 0.3) / DUR, p: [-2.0, 2.0, 0.8], l: [-2.0, 4.6, -10.5], fov: 50, drift: [0, 0, -0.15] }]);
  render = (t) => { const start = V3(-0.8, 0, 1.4);
    if (t < B.spin) { pose(k, { ...dribble(t, { sp: 0.3 }), x: start.x + Math.sin(t * 2) * 0.3, z: start.z, ry: Math.PI / 2 }); ball.position.copy(ballAtDribble(k, t)); }
    else if (t < B.dunk - 0.45) { const q = clamp01((t - B.spin) / (B.dunk - 0.45 - B.spin)); pose(k, { ...dribble(t, { sp: 1.3 }), x: lerp(start.x, 4.2, smooth(q)), z: lerp(start.z, 0.2, q), ry: Math.PI / 2 + (q < 0.35 ? q / 0.35 * Math.PI * 2 : 0) }); ball.position.copy(ballAtDribble(k, t)); }
    else { const jj = clamp01((t - B.dunk + 0.45) / 0.45), hang = t >= B.dunk && t < B.dunk + 0.6;
      pose(k, { x: lerp(4.2, 4.85, jj), z: 0.2, ry: Math.PI / 2, y: hang ? 1.3 : t < B.dunk ? jj * 1.3 : Math.max(0, 1.3 - (t - B.dunk - 0.6) * 4), aR: [-3.0, -0.1], eR: -0.1, aL: [hang ? -3.0 : -1.6, 0.25], eL: -0.2, kL: 1.3, kR: hang ? 1.1 : 0.5, lL: -0.7, hx: -0.3 });
      ball.position.copy(t < B.dunk ? handPos(k) : V3(HOOP.x, Math.max(0.16, HOOP.y - 0.25 - 4.9 * (t - B.dunk) ** 2), 0.05)); }
    // the defender: crouched D, bites on the spin, spins himself around and ends up seated on the floor
    const f = clamp01((t - B.spin) / 0.35), down = clamp01((t - B.fall) / 0.25);
    pose(opp, t < B.spin ? { x: start.x + 1.3, z: start.z - 0.1, ry: -Math.PI / 2, dip: -0.25, kL: 0.85, kR: 0.85, lL: -0.35, lR: -0.35, lean: 0.25, lLz: 0.3, lRz: -0.3, aL: [-0.6, 1.1 + Math.sin(t * 6) * 0.15], aR: [-0.6, -1.1], eL: -0.4, eR: -0.4 }
      : t < B.fall ? { x: start.x + 1.3, z: start.z - 0.1, ry: -Math.PI / 2 + f * Math.PI * 1.6, dip: -0.2, kL: 0.7, kR: 0.4, lean: -0.2 * f, aL: [-1.2, 1.4], aR: [-1.0, -1.6] }
      : { ...sitPose(), x: start.x + 1.3 - down * 0.3, z: start.z, y: -0.4 * down, ry: -Math.PI * 0.3, rx: -0.25 * down, lean: -0.15, hx: -0.3 + Math.sin(t * 3) * 0.1, hy: Math.sin(t * 4) * 0.4, aL: [-0.3, 0.9], aR: [-0.3, -0.9], eL: -0.2, eR: -0.2 });
    helpers.forEach((h, i) => pose(h, { ...walk(t + i, 0.5), x: lerp(1.6 + i * 1.4, 3.2 + i * 0.6, clamp01((t - B.spin) / 1.4)), z: -1.2 + i * 2.4, ry: Math.PI / 2 }));
    const n = t < B.flip ? 0 : Math.min(4, 1 + Math.floor((t - B.flip) / 0.4)); setScore(X.l1 || 'FINALS 2021', t >= B.flip + 1.6 ? 'BUCKS 4-2' : `${n}-2`);
    updConfetti(t, B.flip + 1.6); crowdJump(t, t > B.dunk ? 1 : 0.2);
    uiPop = t > B.flip + 1.6 ? [X.pop2 || '4 STRAIGHT!', B.flip + 1.6] : t > B.fall ? [X.pop || 'ANKLES?!', B.fall] : null; };
} else if (BEAT === 'brothers') {
  // the brothers: slow-motion walk in a line, name tags, three of them lift championship rings, then a group celebration
  timeOfDay('indoor'); gymSet({ paint: TEAM[0], crowd: TEAM[0] }); setScore(...(X.sb || ['3 BROTHERS', '3 RINGS']));
  const team = X.kits || [['#00471b', '#eee1c6'], ['#00471b', '#eee1c6'], ['#552583', '#fdb927'], ['#00471b', '#eee1c6']];
  const names = X.names || ['THANASIS', 'GIANNIS', 'KOSTAS', 'ALEX'];
  const k = hero({ shirt: team[1][0], pants: team[1][0], trim: team[1][1], number: null });
  const others = [0, 1, 2].map((i) => realChar(i, { shirt: team[[0, 2, 3][i]][0], pants: team[[0, 2, 3][i]][0], trim: team[[0, 2, 3][i]][1], number: null, hair: '#15100c', scale: [1.0, 0.98, 0.95][i] }));
  const crew = [others[0], k, others[1], others[2]];
  const tags = crew.map((c, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 0.3), new THREE.MeshBasicMaterial({ transparent: true, depthTest: false, map: canvasTex(384, 104, (g) => {
      g.fillStyle = 'rgba(17,17,28,0.85)'; g.beginPath(); g.roundRect(4, 4, 376, 96, 24); g.fill(); g.fillStyle = i === 3 ? '#7fd1ff' : '#ffd23f'; g.font = '900 60px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(names[i], 192, 56); }) }));
    m.renderOrder = 10; scene.add(m); return m; });
  const gold = new THREE.MeshStandardMaterial({ color: 0xf2c14e, metalness: 0.95, roughness: 0.15 });
  const rings = [0, 1, 2].map(() => { const g = new THREE.Group(); const band = new THREE.Mesh(new THREE.TorusGeometry(0.1, 0.035, 10, 24), gold); g.add(band);
    const gem = new THREE.Mesh(new THREE.OctahedronGeometry(0.06), new THREE.MeshStandardMaterial({ color: 0xffffff, metalness: 0.2, roughness: 0.05, emissive: 0x8fd0ff, emissiveIntensity: 0.6 })); gem.position.y = 0.12; g.add(gem); scene.add(g); return g; });
  const sparkles = []; for (let i = 0; i < 30; i++) { const s = new THREE.Mesh(new THREE.OctahedronGeometry(0.04), new THREE.MeshBasicMaterial({ color: 0xfff3b0 })); scene.add(s); sparkles.push(s); }
  addConfetti(120, V3(0, 0, 0)); B.ring = 0.38 * DUR; B.alex = 0.62 * DUR; B.party = 0.8 * DUR;
  ev(0.1, 'riser', -6); ev(B.ring, 'ding', -2); ev(B.ring + 0.05, 'crowd', -6); ev(B.alex, 'pop', -2); ev(B.party, 'airhorn', -2); ev(B.party + 0.05, 'crowd', -2); KICKS = [B.ring, B.party];
  CAMF = (t) => { const u = t / DUR; const mid = headOf(k).lerp(headOf(others[1]), 0.5).add(V3(0, -0.4, 0));
    if (u < 0.38) return { p: [mid.x + Math.sin(t * 0.2) * 0.6, 1.0, mid.z + 6.2 - t * 0.35], l: [mid.x, 1.55, mid.z], fov: 46 };
    if (u < 0.62) { const who = crew[Math.min(2, Math.floor((t - B.ring) / ((B.alex - B.ring) / 3)))]; return cutCam(t, headOf(who).add(V3(0, -0.8, 0)), [{ at: 0.38, ang: 0.3, dist: 3.3, h: -0.1, fov: 42, spin: -0.1 }]); }
    if (u < 0.8) return cutCam(t, headOf(others[2]).add(V3(0, -0.8, 0)), [{ at: 0.62, ang: -0.35, dist: 3.3, h: -0.1, fov: 42, spin: 0.1 }]);
    return cutCam(t, mid, [{ at: 0.8, ang: 0.0, dist: 6.2, h: 0.6, spin: 0.3, fov: 46 }]); };
  render = (t) => { const walkIn = t < B.ring, zz = walkIn ? lerp(-3.0, 1.2, t / B.ring) : 1.2;
    crew.forEach((c, i) => { const x = -2.25 + i * 1.5, party = t > B.party, holds = !walkIn && i !== 3, alex = i === 3 && t > B.alex;
      if (party) pose(c, { ...cheer(t + i * 0.3), x, z: zz, ry: Math.sin(t * 2 + i) * 0.3, hx: 0.05 });
      else if (walkIn) pose(c, { ...walk(t * 0.55 + i * 0.2, 0.5), x, z: zz });
      else pose(c, { ...idle(t + i), x, z: zz, ...(holds ? { aR: [-2.2, -0.35], eR: -1.2, wR: 0.4, hx: -0.15 } : alex ? { aL: [-2.9, 0.3], aR: [-2.9, -0.3], eL: -0.2, eR: -0.2, y: Math.abs(Math.sin(t * 8)) * 0.25 } : {}) });
      tags[i].position.copy(headOf(c)).add(V3(0, 0.55, 0)); tags[i].lookAt(camera.position); tags[i].visible = t < B.ring; });
    [0, 1, 2].forEach((j) => { const c = crew[j === 2 ? 2 : j], show = t > B.ring - 0.2; rings[j].visible = show; if (show) { rings[j].position.copy(handPos(c)).add(V3(0, 0.18, 0.1)); rings[j].rotation.set(0.3, t * 3 + j, 0); } });
    sparkles.forEach((s, i) => { const r = rings[i % 3]; s.visible = r.visible && t < B.party; if (s.visible) { const a = t * 3 + i; s.position.copy(r.position).add(V3(Math.cos(a) * 0.3, Math.sin(a * 1.3) * 0.3, Math.sin(a) * 0.3)); s.scale.setScalar(0.5 + Math.abs(Math.sin(t * 9 + i))); } });
    updConfetti(t, B.party); crowdJump(t, t > B.ring ? 0.8 : 0.2);
    uiPop = t > B.party ? [X.pop3 || 'FAMILY BUSINESS', B.party] : t > B.alex ? [X.pop2 || 'ALEX: NBA DEBUT', B.alex] : t > B.ring ? [X.pop || '3 BROTHERS, 3 RINGS', B.ring] : null; };
} else if (BEAT === 'miami') {
  // a new chapter: South Beach. Moving truck from Milwaukee rolls in, he hops out in the new colours, shades on, plane banner overhead
  timeOfDay('day'); ground('#f2dfb0');
  const sea = new THREE.Mesh(new THREE.PlaneGeometry(200, 60, 60, 20), new THREE.MeshStandardMaterial({ color: 0x1fa3c9, roughness: 0.15, metalness: 0.1 })); sea.rotation.x = -Math.PI / 2; sea.position.set(0, -0.02, -38); scene.add(sea);
  const sp = sea.geometry.attributes.position; const sp0 = Float32Array.from(sp.array);
  TICK.push((t) => { for (let i = 0; i < sp.count; i++) sp.setZ(i, Math.sin(sp0[i * 3] * 0.3 + t * 1.6) * 0.15 + Math.cos(sp0[i * 3 + 1] * 0.4 + t) * 0.1); sp.needsUpdate = true; });
  for (let i = 0; i < 8; i++) { const fo = box(6 + rnd() * 4, 0.06, 0.3, '#ffffff', 0.02); fo.material.transparent = true; scene.add(fo); const ph = rnd() * 6, x0 = -24 + i * 7;
    TICK.push((t) => { const q = ((t * 0.35 + ph) % 1); fo.position.set(x0, 0.03, -9.5 + q * 2.2); fo.material.opacity = 1 - q; }); }
  const road = new THREE.Mesh(new THREE.PlaneGeometry(160, 4.5), mat('#5b5f6b', 0.9)); road.rotation.x = -Math.PI / 2; road.position.set(0, 0.01, 4.2); scene.add(road);
  const walkw = new THREE.Mesh(new THREE.PlaneGeometry(160, 2.4), mat('#f4d7e0', 0.7)); walkw.rotation.x = -Math.PI / 2; walkw.position.set(0, 0.015, 1.4); scene.add(walkw);
  const deco = [['#ffb3c1', '#ff3fa4'], ['#a0f0e0', '#00d0ff'], ['#fff1a8', '#ff9e3d'], ['#c9b3ff', '#7a3eff'], ['#ffffff', '#ff3fa4']];
  for (let i = 0; i < 10; i++) { const [c, n] = deco[i % 5], h = 5 + (i % 3) * 2; const g = new THREE.Group(); const b = box(4.4, h, 3.2, c, 0.15); b.position.y = h / 2; g.add(b);
    const neon = box(4.5, 0.12, 0.12, n, 0.04); neon.material.emissive = col(n); neon.material.emissiveIntensity = 1.2; neon.position.set(0, h - 0.6, 1.62); g.add(neon);
    for (let w = 0; w < 3; w++) { const wn = box(0.9, 0.7, 0.06, '#bfe6ff', 0.03); wn.position.set(-1.3 + w * 1.3, h * 0.55, 1.61); g.add(wn); }
    g.position.set(-28 + i * 6.2, 0, 9.5); g.rotation.y = Math.PI; scene.add(g); TICK.push((t) => { neon.material.emissiveIntensity = 0.8 + 0.6 * Math.abs(Math.sin(t * 3 + i)); }); }
  for (let i = 0; i < 9; i++) palm(-22 + i * 5.4, -0.9 - (i % 2) * 0.5, 5.5 + (i % 3));
  for (let i = 0; i < 4; i++) { const um = new THREE.Mesh(new THREE.ConeGeometry(1.3, 0.6, 12), mat(['#ff3fa4', '#ffd23f', '#00d0ff', '#ff6b3d'][i])); um.position.set(-9 + i * 6, 2.1, -4.5); scene.add(um);
    const st = box(0.06, 2.1, 0.06, '#ffffff', 0.02); st.position.set(-9 + i * 6, 1.05, -4.5); scene.add(st); const tw = box(1.6, 0.04, 0.8, ['#ffffff', '#00d0ff', '#ff3fa4', '#ffd23f'][i], 0.02); tw.position.set(-9 + i * 6 + 1.0, 0.03, -3.6); scene.add(tw); }
  const ski = new THREE.Group(); const sk = box(1.5, 0.35, 0.6, '#ffd23f', 0.15); sk.position.y = 0.2; ski.add(sk); const rider = box(0.35, 0.6, 0.35, '#ff3fa4', 0.08); rider.position.set(-0.2, 0.65, 0); ski.add(rider); scene.add(ski);
  const spray = particles(120, 'snow', { x: 1.2, y: 1.2, z: 0.8, c: V3(0, 0, 0) });
  TICK.push((t) => { ski.position.set(((t * 6) % 60) - 30, 0.05 + Math.sin(t * 6) * 0.08, -16); ski.rotation.z = Math.sin(t * 6) * 0.06; spray.position.set(ski.position.x - 1.2, 0, -16); });
  const plane = new THREE.Group(); const fu = new THREE.Mesh(new THREE.CapsuleGeometry(0.35, 2.2, 6, 12), mat('#ffffff', 0.4)); fu.rotation.z = Math.PI / 2; plane.add(fu);
  const wg = box(0.7, 0.08, 3.4, '#ff3fa4', 0.03); plane.add(wg);
  const banner = new THREE.Mesh(new THREE.PlaneGeometry(6, 1.1), new THREE.MeshBasicMaterial({ side: THREE.DoubleSide, map: canvasTex(640, 120, (g) => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, 640, 120); g.fillStyle = '#98002e'; g.font = '900 78px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(X.banner || 'NEW ERA', 320, 64); }) }));
  banner.position.set(-5.2, -0.2, 0); plane.add(banner); scene.add(plane); TICK.push((t) => { plane.position.set(-16 + t * 3.2, 9 + Math.sin(t) * 0.3, -6); banner.rotation.x = Math.sin(t * 6) * 0.1; });
  const gulls = []; for (let i = 0; i < 6; i++) { const g = new THREE.Group(); for (const sd of [-1, 1]) { const w = box(0.5, 0.04, 0.16, '#ffffff', 0.02); w.position.x = 0.25 * sd; g.add(w); } scene.add(g); gulls.push(g);
    const ph = rnd() * 6; TICK.push((t) => { g.position.set(Math.cos(t * 0.4 + ph) * 8, 7 + Math.sin(t + ph) * 0.6, -8 + Math.sin(t * 0.4 + ph) * 4); g.children.forEach((w, j) => { w.rotation.z = (j ? -1 : 1) * Math.sin(t * 10 + ph) * 0.5; }); g.rotation.y = -t * 0.4 - ph; }); }
  // the moving truck
  const truck = new THREE.Group(); const cargo = box(4.6, 2.6, 2.3, '#ffffff', 0.12); cargo.position.set(-0.7, 1.75, 0); truck.add(cargo);
  const cabT = box(1.7, 1.9, 2.2, '#d7262e', 0.15); cabT.position.set(2.4, 1.35, 0); truck.add(cabT);
  const sideT = new THREE.Mesh(new THREE.PlaneGeometry(4.3, 1.2), new THREE.MeshBasicMaterial({ map: canvasTex(640, 180, (g) => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, 640, 180); g.fillStyle = '#1b1b28'; g.font = '900 62px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('MILWAUKEE', 320, 52); g.fillStyle = '#d7262e'; g.fillText('→ MIAMI', 320, 128); }) }));
  sideT.position.set(-0.7, 1.85, 1.16); truck.add(sideT);
  for (const wx of [-2.2, 0.6, 2.5]) for (const wz of [-1.05, 1.05]) { const wh = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 0.3, 18), mat('#1d1f26')); wh.rotation.x = Math.PI / 2; wh.position.set(wx, 0.42, wz); truck.add(wh); }
  scene.add(truck);
  const k = hero(); const onHead = shades('#111111'); k.head.add(onHead); onHead.position.set(0, 0.66, 0.12); onHead.rotation.x = -0.5;
  const pfT = poof(V3(-3.6, 1.0, 4.2));
  B.park = 0.3 * DUR; B.out = B.park + 0.35; B.flex = 0.62 * DUR;
  ev(0.05, 'whoosh', -6); ev(B.park, 'squeak', -4); ev(B.out, 'boom', -2); ev(B.out + 0.05, 'pop', 0); ev(B.flex, 'airhorn', -4); ev(B.flex + 0.05, 'crowd', -6); KICKS = [B.out, B.flex];
  CAMF = (t) => t < B.park ? cutCam(t, truck.position.clone().add(V3(0, 1.4, 0)), [{ at: 0, ang: 0.95, dist: 9, h: 2.2, spin: -0.15, fov: 48 }])
    : shotCam(t, [{ at: B.park / DUR, p: [-6.8, 1.8, -0.8], l: [-3.8, 1.3, 3.6], fov: 46, drift: [0.1, 0, 0.1] }, { at: (B.flex - 0.1) / DUR, p: [-4.0, 1.75, 5.2], l: [-4.6, 1.75, 2.2], fov: 40, drift: [0.15, 0, -0.1] },
      { at: 0.84, p: [-1.0, 3.0, 7.0], l: [-4.6, 1.8, 1.0], fov: 50, drift: [-0.3, 0, 0] }]);
  render = (t) => { const tx = t < B.park ? lerp(-22, -0.8, smooth(t / B.park)) : -0.8; truck.position.set(tx, 0, 4.2);
    const o = clamp01((t - B.out) / 0.55);
    if (t < B.out) { k.root.visible = false; pose(k, { x: tx - 3.2, z: 4.2 }); }
    else { k.root.visible = true; const flex = t > B.flex;
      pose(k, flex ? { ...idle(t), x: -4.6 + 0.0, z: 2.2, ry: 0.35, aL: [-1.6, 1.45], aR: [-1.6, -1.45], eL: -2.1 + Math.sin(t * 8) * 0.1, eR: -2.1 - Math.sin(t * 8) * 0.1, dip: -0.15, kL: 0.4, kR: 0.4, hx: -0.15 }
        : { ...walk(t, 0.7), x: lerp(-3.9, -4.6, o), z: lerp(4.2, 2.2, o), y: Math.sin(Math.PI * Math.min(1, o * 1.6)) * 0.8, ry: 0.4 }); }
    updPoof(pfT, t, B.out); uiPop = t > B.flex ? [X.pop || 'MIAMI ERA', B.flex] : null; };
}
let uiPop = null;
window.renderAt = (t) => {
  uiPop = null; render(t); camAt(t); for (const f of TICK) f(t); uiAt(t, uiPop ? uiPop[0] : '', !!uiPop, uiPop ? uiPop[1] : 0);
  renderer.render(scene, camera);
};
window.ready = Promise.resolve(true);
