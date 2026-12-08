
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
