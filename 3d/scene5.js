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


// ================================================================ data-driven 3D stickman (any move from stickman.py)
const JOB = new URLSearchParams(location.search).get('job') || 'job';
const D = await (await fetch(`${JOB}/data.json`)).json();
const C = D.consts;
const KX = 0.0075, KY = 0.0039, KA = 0.0032, KL = 0.0041;
const Xw = (x) => HOOP.x + (x - C.RIM[0]) * KX;            // 2D px -> metres
const Yw = (y) => (C.G - y) * KY;
const V = (x, y) => new THREE.Vector2(x, y);
const smooth = (k) => { k = Math.min(1, Math.max(0, k)); return k * k * (3 - 2 * k); };
const hexColor = (h) => new THREE.Color(h);
addFloor(D.team[0]);
hoop.visible = D.hoop !== false;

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
function uniformsFor(colors, cloth = null, number = null) {
  // cloth = athlete uniform colours: [skin, jersey, shorts, shoe upper, socks, trim, sole, accent]
  const cl = cloth || [0x5a3a28, 0xffffff, 0xffffff, 0x2b2e36, 0xf5f5f5, 0xcccccc, 0xf4f4f4, 0x888888];
  const m = ATHLETE_META || { cx: 0, num_y: 1.88, front_z: 0.22, back_z: -0.12, num_h: 0.255 };
  return { uSolid: { value: [1, 1, 1, 1, 1] }, uReveal: { value: 1 }, uRevealPart: { value: -1 },
           uColors: { value: colors.map((c) => new THREE.Color(c)) }, uTime: { value: 0 },
           uCloth: { value: cl.map((c) => new THREE.Color(c)) },
           uNum: { value: number || BLANK_TEX }, uNumOn: { value: number ? 1 : 0 },
           uDecal: { value: new THREE.Vector4(m.cx, m.num_y, m.front_z, m.back_z) }, uNumH: { value: m.num_h } };
}
// cel-shading ramp for the stylized ("realistic cartoony") athlete look
const TOON_RAMP = (() => { const t = new THREE.DataTexture(new Uint8Array([78, 78, 78, 255, 138, 138, 138, 255, 192, 192, 192, 255, 230, 230, 230, 255]), 4, 1);
  t.minFilter = t.magFilter = THREE.NearestFilter; t.generateMipmaps = false; t.needsUpdate = true; return t; })();
function patch(mat, ghost, U, cloth = false, outline = false) {
  mat.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = 'attribute float partId;\nvarying float vPart;\nvarying vec3 vW;\n' + (cloth ? 'attribute vec4 cloth;\nvarying float vCls;\nvarying vec3 vBind;\nvarying vec3 vBindN;\n' : '') + sh.vertexShader.replace(
      '#include <skinning_vertex>', '#include <skinning_vertex>\n vPart = partId;\n vW = (modelMatrix * vec4(transformed, 1.0)).xyz;' + (cloth ? '\n vCls = cloth.r * 8.0; vBind = position; vBindN = normal;' : '')
      + (outline ? '\n transformed += normalize(objectNormal) * 0.012;' : ''));   // inverted-hull outline, ~1 cm
    const head = `varying float vPart; varying vec3 vW; uniform float uSolid[5]; uniform float uReveal; uniform float uRevealPart;
      uniform vec3 uColors[5]; uniform float uTime;
      float hsh(vec3 p){ p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
      float solidness(){ int i = int(vPart + 0.5); float s = uSolid[i];
        if (abs(vPart - uRevealPart) < 0.5) { float n = hsh(floor(vW * 40.0)); s = step(n, uReveal); } return s; }\n`;
    sh.fragmentShader = (cloth ? `varying float vCls; varying vec3 vBind; varying vec3 vBindN; uniform vec3 uCloth[8];
      uniform sampler2D uNum; uniform float uNumOn; uniform vec4 uDecal; uniform float uNumH;
      vec3 uniformColor() {
        int ci = int(vCls + 0.5); vec3 c = uCloth[ci];
        if (ci == 1 && abs(vBindN.x) > 0.93 && vBind.y < uDecal.y) c = uCloth[5];       // jersey side panels
        if (ci == 2 && vBindN.x * (vBind.x - uDecal.x) > 0.0 && abs(vBindN.x) > 0.9) c = uCloth[5];   // shorts outer side stripes
        if (ci == 1 && uNumOn > 0.5 && abs(vBindN.z) > 0.25) {                           // numbers front + back
          float side = vBindN.z > 0.0 ? 1.0 : -1.0;
          float h = side > 0.0 ? uNumH : uNumH * 1.25;
          float cy = side > 0.0 ? uDecal.y : uDecal.y + uNumH * 0.12;
          vec2 q = vec2((vBind.x - uDecal.x) * side, vBind.y - cy) / h + 0.5;
          if (q.x > 0.0 && q.x < 1.0 && q.y > 0.0 && q.y < 1.0) { vec4 t = texture2D(uNum, q); c = mix(c, t.rgb, t.a); }
        }
        return c;
      }\n` : '') + head + sh.fragmentShader;
    if (ghost) {
      sh.fragmentShader = sh.fragmentShader.replace('#include <dithering_fragment>',
        `#include <dithering_fragment>\n if (solidness() > 0.5) discard;
         float scan = 0.65 + 0.35 * step(0.5, fract(vW.y * 40.0 - uTime * 2.0));
         gl_FragColor = vec4(0.38, 0.77, 1.0, 0.55 * scan);`);
    } else {
      sh.fragmentShader = sh.fragmentShader.replace('#include <color_fragment>',
        `#include <color_fragment>\n if (solidness() < 0.5) discard;
         int pi = int(vPart + 0.5); diffuseColor.rgb = uColors[pi];${cloth ? ' diffuseColor.rgb = uniformColor();' : ''}${outline ? ' diffuseColor.rgb = vec3(0.06, 0.065, 0.08);' : ''}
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
const HAS_ATHLETE = (await fetch('models/athlete.glb', { method: 'HEAD' })).ok;   // MPFB/MakeHuman body (3d/tools/make_body.py)
// jersey number anchor (bind-space glTF coords) written by make_body.py
const ATHLETE_META = HAS_ATHLETE ? await fetch('models/athlete.json').then((r) => r.ok ? r.json() : null).catch(() => null) : null;
function numberTexture(num, fill, stroke) {
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d');
  g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = `900 ${String(num).length > 1 ? 150 : 190}px "Arial Black", "DejaVu Sans", Impact, sans-serif`;
  g.lineJoin = 'round'; g.lineWidth = 26; g.strokeStyle = stroke; g.strokeText(String(num), 128, 136);
  g.fillStyle = fill; g.fillText(String(num), 128, 136);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
const BLANK_TEX = new THREE.DataTexture(new Uint8Array([0, 0, 0, 0]), 1, 1); BLANK_TEX.needsUpdate = true;
async function loadBody(kind) {
  if (kind === 'athlete' && HAS_ATHLETE) {             // realistic athlete in a uniform, metres, Mixamo bone names
    const g = (await new GLTFLoader().loadAsync('models/athlete.glb')).scene; g.userData.athlete = true; return g;
  }
  if (HAS_YBOT) {                                     // Mixamo Y Bot (male), FBX in centimetres
    const { FBXLoader } = await import('three/addons/loaders/FBXLoader.js');
    const f = await new FBXLoader().loadAsync('models/Ybot.fbx');
    const g = new THREE.Group(); f.scale.setScalar(0.01); g.add(f); return g;
  }
  return (await new GLTFLoader().loadAsync('models/Xbot.glb')).scene;
}
// ---------------------------------------------------------------- real-body proportions (combine measurements)
// Scales the rigged body to the player's measured height, then lengthens/shortens both arms so the T-pose
// fingertip-to-fingertip span equals the measured wingspan, and widens the torso/limbs a little with weight.
function fitBody(model, B, wp, body) {
  model.updateMatrixWorld(true);
  const top = B.HeadTop_End || B.Head;
  const foot = Math.min(wp(B.LeftToe_End || B.LeftToeBase || B.LeftFoot).y, wp(B.RightToe_End || B.RightToeBase || B.RightFoot).y);
  const tip = (s) => B[s + 'HandMiddle4'] || B[s + 'HandMiddle3'] || B[s + 'Hand'];
  const box = B.HeadTop_End ? null : new THREE.Box3().setFromObject(model, true);
  const h0 = box ? box.max.y - box.min.y : wp(top).y - Math.min(0, foot) + 0.012;   // + scalp above the head-top joint
  // fingertip-to-fingertip along the arm chains (pose-independent: works for T- and A-pose rest poses)
  const span = () => { let d = wp(B.LeftArm).distanceTo(wp(B.RightArm));
    for (const sd of ['Left', 'Right']) { d += wp(B[sd + 'Arm']).distanceTo(wp(B[sd + 'ForeArm'])) + wp(B[sd + 'ForeArm']).distanceTo(wp(B[sd + 'Hand']))
      + wp(B[sd + 'Hand']).distanceTo(wp(tip(sd))) + (B[sd + 'HandMiddle4'] ? 0 : 1.6 * wp(B[sd + 'HandMiddle2']).distanceTo(wp(B[sd + 'HandMiddle3']))); }
    return d; };
  const w0 = span();
  const s = body.height_m / h0;
  model.scale.multiplyScalar(s); model.updateMatrixWorld(true);
  if (body.weight_kg) {                                          // girth vs. the mannequin's build (BMI ~23.5)
    const g = Math.min(1.18, Math.max(0.9, Math.sqrt((body.weight_kg / (body.height_m ** 2)) / 23.5)));
    for (const n of ['Spine', 'LeftUpLeg', 'RightUpLeg']) if (B[n]) B[n].scale.set(g, 1, g);
    for (const n of ['Neck', 'LeftShoulder', 'RightShoulder', 'LeftLeg', 'RightLeg']) if (B[n]) B[n].scale.set(1 / g, 1, 1 / g);
    model.updateMatrixWorld(true);
  }
  let k = 1;
  if (body.wingspan_m) {
    const sp = span();
    const arm = (sp - wp(B.LeftArm).distanceTo(wp(B.RightArm))) / 2;
    k = (arm + (body.wingspan_m - sp) / 2) / arm;
    for (const side of ['Left', 'Right']) B[side + 'Arm'].scale.setScalar(k);
    model.updateMatrixWorld(true);
  }
  const bx = box ? new THREE.Box3().setFromObject(model, true) : null;
  const out = { scale: s, armK: k, h0, w0, span: span(), height: bx ? bx.max.y - bx.min.y : wp(top).y + 0.012 - Math.min(0, foot) * s };
  console.log('BODYFIT ' + JSON.stringify(out));
  return out;
}

async function makeRig(colors, ghostable, body = null, kind = null, cloth = null, number = null) {
  let R_fit = null;
  const model = await loadBody(kind);
  const U = uniformsFor(colors, cloth, number);
  const isAthlete = !!model.userData.athlete;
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
    if (isAthlete && geo.attributes.color) { geo.setAttribute('cloth', geo.attributes.color); geo.deleteAttribute('color'); }
    m.material = isAthlete
      ? patch(new THREE.MeshToonMaterial({ color: 0xffffff, gradientMap: TOON_RAMP, side: THREE.DoubleSide }), false, U, true)
      : patch(new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: isJoint ? 0.3 : 0.45, metalness: isJoint ? 0.5 : 0.08 }), false, U);
    if (isAthlete) {                                   // dark ink outline (stylized look)
      const ol = new THREE.SkinnedMesh(geo, patch(new THREE.MeshBasicMaterial({ color: 0x111111, side: THREE.BackSide }), false, U, true, true));
      ol.bind(m.skeleton, m.bindMatrix); ol.frustumCulled = false; m.parent.add(ol);
    }
    m.castShadow = true; m.frustumCulled = false;
    if (ghostable) {
      const gh = new THREE.SkinnedMesh(geo, patch(new THREE.MeshBasicMaterial({ wireframe: true, transparent: true, depthWrite: false }), true, U));
      gh.bind(m.skeleton, m.bindMatrix); gh.frustumCulled = false; m.parent.add(gh);
    }
  }
  scene.add(model);
  const B = {}; model.traverse((o) => { if (o.isBone && !(o.parent && o.parent.name === o.name)) B[o.name.replace('mixamorig', '')] = o; });  // skip Y Bot's zero-offset twin bones
  const wp = (b) => b.getWorldPosition(new THREE.Vector3());
  if (body && body.height_m) R_fit = fitBody(model, B, wp, body);
  B.Head.scale.setScalar(0.001);
  model.rotation.y = Math.PI / 2; model.updateMatrixWorld(true);
  const len = (a, b) => wp(B[a]).distanceTo(wp(B[b]));
  const rest = {}; for (const k in B) rest[k] = B[k].quaternion.clone();
  return { model, B, U, wp, rest, hips0: wp(B.Hips).sub(model.position), restHips: B.Hips.position.clone(),
           L: { th: len('RightUpLeg', 'RightLeg'), sh: len('RightLeg', 'RightFoot'), ua: len('RightArm', 'RightForeArm'), fa: len('RightForeArm', 'RightHand') },
           ankleY: wp(B.RightFoot).y, bob: V(0, 0), bobV: V(0, 0), hist: [], fit: R_fit, isAthlete,
           // rest foot vector (ankle -> ball), used to aim athlete feet: horizontal length + drop
           foot: (() => { const d = wp(B.RightToeBase).sub(wp(B.RightFoot)); return { h: Math.hypot(d.x, d.z), vy: d.y }; })() };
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
    if (R.isAthlete) {                          // aim the foot: flat when planted, toes dip when airborne
      const a = air * 0.55, fp = wp(fb);
      const dir = new THREE.Vector3(f * R.foot.h * Math.cos(a), R.foot.vy - R.foot.h * Math.sin(a), 0);
      aim(fb, B[side + 'ToeBase'], fp.add(dir));
      continue;
    }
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

const hero = await makeRig([0xeef0f6, hexColor(D.team[1]), 0xeef0f6, hexColor(D.team[0]), 0xeef0f6], true, D.body, D.model,
  [hexColor(D.skin || '#5a3a28'), hexColor(D.team[0]), hexColor(D.team[0]), hexColor(D.team[1]), 0xf6f6f6, hexColor(D.team[1]), 0xf4f4f4, hexColor(D.team[0])],
  D.number != null && D.number !== '' ? numberTexture(D.number, '#ffffff', D.team[1]) : null);
window.__bodyFit = hero.fit;
// defender: same realistic athlete body when the hero uses it (generic, faceless, neutral away uniform, 6'6" build)
const opp = D.frames[0].o ? (D.model === 'athlete'
  ? await makeRig([0x9aa0ad, 0x50545f, 0x9aa0ad, 0x464a57, 0x9aa0ad], false, { height_m: 1.98, wingspan_m: 2.08, weight_kg: 95 }, 'athlete',
      [0x7a4b33, 0xe8eaef, 0xe8eaef, 0x2b2e36, 0xf4f4f4, 0x50545f, 0xf4f4f4, 0x50545f])
  : await makeRig([0x9aa0ad, 0x50545f, 0x9aa0ad, 0x464a57, 0x9aa0ad], false)) : null;
const faceTex = await loaderT.loadAsync(`${JOB}/face_disc.png`), holoTex = await loaderT.loadAsync(`${JOB}/face_holo.png`);
faceTex.colorSpace = holoTex.colorSpace = THREE.SRGBColorSpace;
const heroHead = discMesh(faceTex, 0.72);
const oppHead = opp ? discMesh(greyDiscTex(), 0.6) : null;

// ball, sparks, rings, confetti
const ballTex = (() => {
  const c = document.createElement('canvas'); c.width = 512; c.height = 256; const g = c.getContext('2d');
  g.fillStyle = '#e2701f'; g.fillRect(0, 0, 512, 256);
  g.strokeStyle = '#2a1206'; g.lineWidth = 7;
  g.beginPath(); g.moveTo(0, 128); g.lineTo(512, 128); g.stroke();
  for (const x of [128, 384]) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 256); g.stroke(); }
  g.beginPath(); g.ellipse(256, 128, 90, 128, 0, 0, Math.PI * 2); g.stroke();
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
})();
const ball = new THREE.Mesh(new THREE.SphereGeometry(0.12, 32, 24), new THREE.MeshStandardMaterial({ map: ballTex, roughness: 0.65 }));
ball.castShadow = true; ball.visible = !!D.frames[0].b; scene.add(ball);
const SPARKN = 60, sparkGeo = new THREE.BufferGeometry();
sparkGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(SPARKN * 3), 3));
const sparks = new THREE.Points(sparkGeo, new THREE.PointsMaterial({ color: 0xffd75a, size: 0.05, transparent: true }));
scene.add(sparks);
const sparkVel = Array.from({ length: SPARKN }, (_, i) => new THREE.Vector3(Math.cos(i * 2.4) * (1 + (i * 0.618 % 1) * 2), 1 + (i % 7) * 0.4, Math.sin(i * 2.4) * (1 + (i * 0.618 % 1) * 2)));
const ringMesh = new THREE.Mesh(new THREE.RingGeometry(0.2, 0.26, 48), new THREE.MeshBasicMaterial({ color: 0xffd75a, transparent: true, side: THREE.DoubleSide }));
scene.add(ringMesh);
const CONF = 160, confGeo = new THREE.BufferGeometry();
confGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(CONF * 3), 3));
confGeo.setAttribute('color', new THREE.BufferAttribute(new Float32Array(CONF * 3), 3));
{ const col = confGeo.attributes.color, pal = [new THREE.Color(0xffd75a), hexColor(D.team[0]), hexColor(D.team[1]), new THREE.Color(0xffffff)];
  for (let i = 0; i < CONF; i++) { const c = pal[i % 4]; col.setXYZ(i, c.r, c.g, c.b); } }
const confetti = new THREE.Points(confGeo, new THREE.PointsMaterial({ size: 0.07, vertexColors: true }));
confetti.visible = !!D.confetti; scene.add(confetti);


// ---------------------------------------------------------------- extra effects: ball trail, dust, crowd flashes
const TRAIL = 6, trail = [];
for (let i = 0; i < TRAIL; i++) {
  const m = new THREE.Mesh(new THREE.SphereGeometry(0.12 * (0.55 + 0.07 * i), 16, 12),
    new THREE.MeshBasicMaterial({ color: 0xffb070, transparent: true, opacity: 0, depthWrite: false }));
  scene.add(m); trail.push(m);
}
const ballHist = [];
const dustTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d');
  const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(235,225,210,0.9)'); gr.addColorStop(1, 'rgba(235,225,210,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
const DUSTN = 14, dustSprites = [];
for (let i = 0; i < DUSTN * 4; i++) { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: dustTex, transparent: true, depthWrite: false })); sp.visible = false; scene.add(sp); dustSprites.push(sp); }
const FLASHN = 40, flashGeo = new THREE.BufferGeometry();
flashGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(FLASHN * 3), 3));
const flashes = new THREE.Points(flashGeo, new THREE.PointsMaterial({ color: 0xffffff, size: 0.22, transparent: true, depthWrite: false }));
scene.add(flashes);
{ const fp = flashGeo.attributes.position; for (let i = 0; i < FLASHN; i++) fp.setXYZ(i, -7 + (i * 7.3) % 18, 1.2 + (i * 1.7) % 3.0, -8.6 - (i % 6) * 0.7); }
const keyBase = key.intensity;

// ---------------------------------------------------------------- camera + UI
const ui = { pill: document.getElementById('pill'), title: document.getElementById('title'), stat: document.getElementById('stat'),
  pass: document.getElementById('pass'), cap: document.getElementById('cap') };
const Bd = D.build;
if (Bd) {
  ui.pill.textContent = Bd.step ? `STEP ${Bd.step} / ${Bd.total}` : 'BUILD COMPLETE';
  ui.title.textContent = (Bd.label || '').toUpperCase(); ui.stat.textContent = Bd.stat || '';
  ui.pass.textContent = 'TEST PASSED';
} else {
  ui.pill.style.display = D.kicker ? 'block' : 'none'; ui.pill.textContent = (D.kicker || '').toUpperCase();
  ui.pill.style.background = '#f5c542';
  ui.title.textContent = ''; ui.stat.textContent = ''; ui.pass.textContent = '';
  ui.title.style.color = '#f5c542'; ui.title.style.top = '220px';
}
const focus3 = new THREE.Vector3(Xw(D.focus[0]), Math.max(1.2, Yw(D.focus[1])), 0);
const PAY = D.payoff;
let heroCenterS = null, lastBall = null;

window.renderAt = (t) => {
  const fi = Math.min(D.frames.length - 1, Math.round(t * D.fps)), fr = D.frames[fi];
  // build state
  const U = hero.U; U.uTime.value = t;
  if (Bd) {
    const idx = { arms: [0], legs: [1, 2], torso: [3], head: [4] };
    const s = [0, 0, 0, 0, 0];
    for (const p of Bd.installed || []) for (const i of idx[p] || []) s[i] = 1;
    const cur = idx[Bd.part] || [];
    if (t >= C.SNAP_T) for (const i of cur) s[i] = 1;
    U.uSolid.value = s;
    // dissolve-in for the part being installed (legs = thighs then shins share the same reveal)
    U.uRevealPart.value = cur.length === 1 ? cur[0] : -1;
    if (cur.length > 1 && t > C.FLY_T && t < C.SNAP_T) { for (const i of cur) s[i] = t > C.FLY_T + (C.SNAP_T - C.FLY_T) * (i === 1 ? 0.3 : 0.7) ? 1 : 0; }
    U.uReveal.value = Math.min(1, Math.max(0, (t - C.FLY_T) / (C.SNAP_T - C.FLY_T)));
    const headSolid = s[4] === 1;
    heroHead.material.map = headSolid ? faceTex : holoTex; heroHead.material.needsUpdate = true;
  }
  const H = poseRig(hero, fr.h);
  const O = opp && fr.o ? poseRig(opp, fr.o) : null;
  // ball: held -> stick to the 3D hand; loose -> world mapping
  if (fr.b) {
    const bw = new THREE.Vector3(Xw(fr.b[0]), Math.max(0.12, Yw(fr.b[1])), fr.bb ? -0.05 : 0.12);
    let best = null, bd = 1e9;
    for (const [rig2, frm] of [[H, fr.h], [O, fr.o]]) {
      if (!rig2) continue;
      for (const k of ['n', 'f']) {
        const h2 = k === 'n' ? frm.hn : frm.hf, d = Math.hypot(fr.b[0] - h2[0], fr.b[1] - h2[1]);
        if (d < bd) { bd = d; best = rig2[k].clone().add(new THREE.Vector3((fr.b[0] - h2[0]) * KA, -(fr.b[1] - h2[1]) * KA, 0)); }
      }
    }
    const w = best ? 1 - smooth((bd - 45) / 45) : 0;
    ball.position.copy(best ? bw.clone().lerp(best, w) : bw);
    ball.rotation.z = -t * 7;
    lastBall = ball.position.clone();
  }
  heroHead.position.copy(H.headPos);
  if (oppHead) oppHead.position.copy(O.headPos);
  // camera: 3/4 front during the build, swinging toward the action at the payoff, then back
  const hc = new THREE.Vector3(H.headPos.x, Math.max(1.35, H.headPos.y - 0.55), 0);
  if (O) { hc.x = (H.headPos.x + O.headPos.x) / 2; hc.y = Math.max(1.35, (H.headPos.y + O.headPos.y) / 2 - 0.55); }
  heroCenterS = heroCenterS ? heroCenterS.lerp(hc, 0.12) : hc;
  const wPay = smooth((t - (PAY - 0.9)) / 0.9) * (1 - smooth((t - PAY - 0.7) / 0.9));
  const target = heroCenterS.clone().lerp(focus3, wPay * (O ? 0.4 : 0.5));   // keep the player AND the rim in frame
  let th, r;
  if (O) {                       // two players: look down the line from behind the shooter
    th = -1.05 + 0.25 * Math.sin(t * 0.35); r = 5.6 - 0.5 * Math.exp(-Math.pow((t - PAY) / 0.4, 2));
  } else {
    th = -0.35 - 0.55 * smooth(t / Math.max(1, PAY)) + 0.35 * smooth((t - PAY - 0.5) / 1.5);
    r = 5.0 + 1.3 * wPay - 0.5 * Math.exp(-Math.pow((t - PAY) / 0.4, 2));
  }
  if (Bd) r -= 0.6 * Math.exp(-Math.pow((t - C.SNAP_T) / 0.45, 2));
  let lift = 0.25;
  if (D.dynamic && !O) {         // dynamic camera: wide orbit sweep, low hero angle + push-in on the payoff
    const sweep = smooth(t / D.duration);
    th = 0.9 - 2.1 * sweep + 0.5 * smooth((t - PAY + 0.3) / 0.9);
    const hit = Math.exp(-Math.pow((t - PAY) / 0.55, 2));
    r = 4.9 + 0.9 * wPay - 1.0 * hit;
    if (Bd) r -= 0.8 * Math.exp(-Math.pow((t - C.SNAP_T) / 0.4, 2));
    lift = 0.6 - 1.05 * hit;       // drops below the player at the big moment (hero low angle)
  }
  const facingBack = 0;
  let shake = D.shake != null && t > D.shake && t < D.shake + 0.3 ? 0.05 * (1 - (t - D.shake) / 0.3) : 0;
  if (Bd && t > C.SNAP_T && t < C.SNAP_T + 0.25) shake = Math.max(shake, 0.04 * (1 - (t - C.SNAP_T) / 0.25));
  camera.position.set(target.x + Math.sin(th + facingBack) * r + Math.sin(t * 90) * shake,
                      target.y + lift + Math.cos(t * 70) * shake, Math.cos(th + facingBack) * r);
  camera.lookAt(target);
  heroHead.quaternion.copy(camera.quaternion); heroHead.rotateZ(-hero.bob.x * 2.2);
  if (oppHead) { oppHead.quaternion.copy(camera.quaternion); }
  // sparks on the snap
  const s = t - C.SNAP_T, pos = sparkGeo.attributes.position, sh3 = H.sh.clone().add(new THREE.Vector3(0, -0.1, 0.25));
  sparks.visible = !!Bd && s > 0 && s < 0.6;
  for (let i = 0; i < SPARKN; i++) { const v = sparkVel[i]; pos.setXYZ(i, sh3.x + v.x * s * 0.8, sh3.y + v.y * s - 4.9 * s * s, sh3.z + v.z * s * 0.8); }
  pos.needsUpdate = true; sparks.material.opacity = Math.max(0, 1 - s / 0.6);
  // impact rings (2D ring list + the build snap)
  ringMesh.visible = false;
  const rings = D.rings.slice(); if (Bd) rings.push([C.SNAP_T, null]);
  for (const [te, p] of rings) {
    const k = (t - te) / 0.35;
    if (k >= 0 && k <= 1) {
      ringMesh.visible = true;
      ringMesh.position.copy(p ? new THREE.Vector3(Xw(p[0]), Yw(p[1]), 0) : sh3);
      ringMesh.scale.setScalar(1 + k * 9); ringMesh.material.opacity = 1 - k;
    }
  }
  ringMesh.quaternion.copy(camera.quaternion);
  let wig = 0; for (const [te, st] of D.rim_hits) if (t >= te) wig += st * Math.exp(-(t - te) * 4.5);
  updateNet(Math.min(1, wig));
  if (confetti.visible) {
    const cp = confGeo.attributes.position;
    for (let i = 0; i < CONF; i++) {
      const x0 = hc.x + ((i * 37) % 100 - 50) / 25, z0 = ((i * 53) % 100 - 50) / 30, y0 = 4.5 + (i % 17) * 0.15;
      cp.setXYZ(i, x0 + Math.sin(t * 2 + i) * 0.2, Math.max(0.02, y0 - t * 1.4 - (i % 5) * 0.2), z0);
    }
    cp.needsUpdate = true;
  }

  // ball trail when the ball is flying fast
  if (fr.b) {
    ballHist.push(ball.position.clone()); if (ballHist.length > TRAIL + 1) ballHist.shift();
    const v = ballHist.length > 1 ? ballHist[ballHist.length - 1].distanceTo(ballHist[ballHist.length - 2]) * D.fps : 0;
    for (let i = 0; i < TRAIL; i++) {
      const p = ballHist[ballHist.length - 2 - i];
      trail[TRAIL - 1 - i].visible = !!p && v > 4.5;
      if (p) { trail[TRAIL - 1 - i].position.copy(p); trail[TRAIL - 1 - i].material.opacity = 0.22 * (1 - i / TRAIL); }
    }
  }
  // dust kicks on landings
  let di = 0;
  for (const [te, xpx] of D.dust || []) {
    const k = (t - te) / 0.55;
    for (let j = 0; j < 4; j++) {
      const sp = dustSprites[di++]; if (!sp) break;
      sp.visible = k >= 0 && k <= 1;
      if (sp.visible) {
        const dir = j < 2 ? -1 : 1, spread = (0.25 + 0.6 * smooth(k)) * (1 + (j % 2) * 0.4);
        sp.position.set(Xw(xpx) + dir * spread, 0.08 + 0.12 * k, (j % 2 ? 0.25 : -0.2));
        sp.scale.setScalar(0.25 + 0.5 * k); sp.material.opacity = 0.7 * (1 - k);
      }
    }
  }
  // crowd camera flashes + a light pulse on the payoff
  const pk = t - PAY;
  flashes.visible = pk > 0 && pk < 1.4;
  flashes.material.opacity = flashes.visible ? (Math.sin(t * 47) > 0.2 ? 1 : 0.15) * (1 - pk / 1.4) : 0;
  key.intensity = keyBase * (1 + 0.6 * Math.exp(-Math.pow(pk / 0.25, 2)));
  // overlay text
  if (Bd) {
    ui.title.style.transform = `translateX(${-400 * (1 - smooth(t / 0.35))}px)`;
    ui.stat.style.opacity = t > C.SNAP_T ? Math.min(1, (t - C.SNAP_T) / 0.2) : 0;
    ui.stat.style.fontSize = `${30 + 14 * smooth((t - C.SNAP_T) / 0.25)}px`;
    ui.pass.style.opacity = t >= PAY && Bd.step ? 1 : 0;
    ui.pass.style.fontSize = `${80 - 22 * smooth((t - PAY) / 0.2)}px`;
  } else if (D.text) {
    ui.title.textContent = t >= (D.title_from != null ? D.title_from : PAY) ? D.text.toUpperCase() : '';
    ui.title.style.fontSize = `${160 - 48 * smooth((t - PAY) / 0.18)}px`;
  }
  ui.cap.innerHTML = '';
  renderer.render(scene, camera);
};
window.ready = Promise.resolve(true);
