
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
/*RIGLIB*/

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
