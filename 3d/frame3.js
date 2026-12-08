
// ---------------------------------------------------------------- per-frame update (rigged body)
let bob = V(0, 0), bobV = V(0, 0), neckHist = [];
const Z_AXIS = new THREE.Vector3(0, 0, 1);
function poseRig(t) {
  const { B, model, wp } = rig;
  for (const k in rig.rest) B[k].quaternion.copy(rig.rest[k]);
  B.Head.scale.setScalar(0.001);
  const p = pelvis(t), dy = rig.hips0.y - 0.98;           // our pelvis heights were authored for a 0.98 m hip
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
  // ball
  const b = ballPos(t);
  ball.position.set(b.x, b.y, t < 1.5 ? 0.22 : t < SWISH ? 0.1 : 0);
  ball.rotation.z = t < REL ? -t * 6 : -REL * 6 + (t - REL) * 9;
  return { sh: SHW.n, b };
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
  const st = poseRig(t);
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
  const chk = () => (faceTex.image && holoTex.image && rig.ready ? res(true) : setTimeout(chk, 50));
  chk();
});
