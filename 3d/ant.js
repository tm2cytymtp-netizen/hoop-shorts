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
function pixelTex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.magFilter = THREE.NearestFilter; t.minFilter = THREE.NearestFilter; t.generateMipmaps = false; return t; }
scene.background = pixelTex(108, 192, (g, w, h) => {                 // retro sky + chunky pixel clouds
  for (let y = 0; y < h; y++) { const k = y / h; g.fillStyle = `rgb(${40 + 60 * k | 0},${120 + 70 * k | 0},${235 + 15 * k | 0})`; g.fillRect(0, y, w, 1); }
  const cloud = (x, y, n) => { g.fillStyle = '#ffffff'; for (let i = 0; i < n; i++) g.fillRect(x + i * 3, y - (i % 3 === 1 ? 3 : 0), 7, 4);
    g.fillRect(x + 2, y + 3, n * 3 + 2, 3); g.fillStyle = '#d6e6ff'; g.fillRect(x + 2, y + 6, n * 3 + 2, 1); };
  cloud(6, 14, 5); cloud(60, 9, 6); cloud(30, 34, 4); cloud(78, 48, 5); cloud(8, 62, 3);
});
scene.fog = new THREE.Fog(0x9cc9ff, 26, 60);
const camera = new THREE.PerspectiveCamera(40, W / H, 0.05, 80);

// ---------------------------------------------------------------- lights
scene.add(new THREE.HemisphereLight(0xcfe6ff, 0x6b4a2a, 1.35));
const sun = new THREE.DirectionalLight(0xfff4e0, 2.2); sun.position.set(-4, 12, 8); sun.target.position.set(2, 0, 0);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.camera.left = -9; sun.shadow.camera.right = 9; sun.shadow.camera.top = 9; sun.shadow.camera.bottom = -9; sun.shadow.bias = -0.0004;
scene.add(sun, sun.target);
const key = new THREE.SpotLight(0xffe7c4, 90, 22, Math.PI / 5, 0.5, 1.4);
key.position.set(0.5, 9, 3.5); key.target.position.set(1.2, 0, 0);
key.castShadow = false; key.shadow.mapSize.set(1024, 1024); key.shadow.bias = -0.0004;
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
  const apron = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.MeshLambertMaterial({ color: 0x2c2440 }));
  apron.rotation.x = -Math.PI / 2; apron.position.set(2, -0.005, 0); apron.receiveShadow = true; scene.add(apron);
}

// crowd: pixel-art stands (FOOTY-style retro stadium) + LED board
const crowd = new THREE.Group();
{
  const pal = ['#5a2d81', '#e9eef8', '#2b2b38', '#c4ced4', '#7d3fb0', '#e8c49a', '#8a5a3c', '#ffd23f', '#d7262e', '#3d2a5c'];
  let seed = 5; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const crowdTex = pixelTex(420, 90, (g, w, h) => { g.fillStyle = '#3a2f45'; g.fillRect(0, 0, w, h);
    for (let y = 1; y < h; y += 3) for (let x = (y / 3 % 2); x < w; x += 2) { g.fillStyle = pal[(rnd() * pal.length) | 0]; g.fillRect(x, y, 1, 2); } });
  const stand = new THREE.Mesh(new THREE.PlaneGeometry(46, 7), new THREE.MeshLambertMaterial({ map: crowdTex }));
  stand.position.set(1, 3.4, -15); stand.rotation.x = -0.45; crowd.add(stand);
  const side = stand.clone(); side.position.set(16, 3.4, 0); side.rotation.set(0, -Math.PI / 2, 0); side.rotateX(-0.45); crowd.add(side);
  const back = stand.clone(); back.position.set(-15, 3.4, 0); back.rotation.set(0, Math.PI / 2, 0); back.rotateX(-0.45); crowd.add(back);
  const led = pixelTex(512, 12, (g, w, h) => { g.fillStyle = '#0b0b12'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#ffd23f'; g.font = '8px monospace'; g.textBaseline = 'middle';
    g.fillText('ANT NATION  *  KINGS PLAYOFFS: NEXT YEAR  *  ROW Z  *  ANT NATION  *  DYING BUT DUNKING', 2, 6.5); });
  led.wrapS = THREE.RepeatWrapping; led.repeat.x = 2; crowd.userData.led = led;
  const board = new THREE.Mesh(new THREE.BoxGeometry(46, 0.45, 0.1), new THREE.MeshBasicMaterial({ map: led }));
  board.position.set(1, 0.24, -11.5); crowd.add(board);
  const b2 = board.clone(); b2.position.set(12.5, 0.24, 0); b2.rotation.y = -Math.PI / 2; crowd.add(b2);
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
  out.neckPos = neck.clone(); out.upDir = up.clone().normalize();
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
  // six legs: femur -> knee -> tibia -> ankle -> foot, all connected (animated: pedalling twitch)
  ant.userData.legs = [];
  const jointM = new THREE.MeshStandardMaterial({ color: 0x3a2418, roughness: 0.4, metalness: 0.15 });
  const seg = (len, r0, r1) => { const g = new THREE.Group();
    const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r0, len, 10), leg); m.position.y = -len / 2; g.add(m);
    const b = new THREE.Mesh(new THREE.SphereGeometry(r0 * 1.25, 10, 8), jointM); g.add(b); return g; };
  for (let i = 0; i < 6; i++) {
    const side = i < 3 ? 1 : -1, slot = i % 3;
    const hip = seg(0.2, 0.022, 0.019); hip.position.set(0.1 - slot * 0.1, -0.05, 0.07 * side);
    const knee = seg(0.22, 0.018, 0.012); knee.position.y = -0.2; hip.add(knee);
    const ankle = seg(0.09, 0.011, 0.007); ankle.position.y = -0.22; knee.add(ankle);
    const foot = new THREE.Mesh(new THREE.SphereGeometry(0.014, 8, 6), jointM); foot.position.y = -0.09; ankle.add(foot);
    hip.rotation.order = 'YXZ';
    ant.add(hip); ant.userData.legs.push({ hip, knee, ankle, side, slot });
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
  ant.scale.setScalar(1);
  if (mode.cough != null) {                                  // death-rattle cough: little hop + squash
    for (const c0 of [mode.cough, mode.cough + 0.22]) {
      const c = t - c0; if (c > -0.05 && c < 0.35) { const k = Math.exp(-Math.pow(c / 0.09, 2));
        ant.position.y += 0.16 * k; ant.scale.set(1 + 0.15 * k, 1 - 0.12 * k, 1 + 0.15 * k); }
    }
  }
  for (const { hip, knee, ankle, side, slot } of L) {
    const w = (mode.weak ?? 1), ph = t * (7 + slot * 1.7) + slot * 2.1 + (side > 0 ? 0 : 1.3);
    const ped = Math.sin(ph) * 0.35 * w * (1 - flipK);                         // weak bicycle kick while dying
    const party = mode.party ? Math.sin(t * 16 + slot + side) * 0.6 : 0;
    hip.rotation.y = (slot - 1) * 0.55 + ped * 0.6;                            // front legs forward, back legs back
    hip.rotation.x = side * (1.25 + ped * 0.5) + party;                        // splayed out sideways
    hip.rotation.z = (slot - 1) * -0.75 + ped * 0.5;                          // fan out: front legs tip forward, back legs back
    knee.rotation.x = -side * (0.7 + 0.2 * Math.sin(ph + 1.2) * w);
    knee.rotation.z = (slot === 1 ? side * 0.5 : (slot - 1) * 1.25) * (1 + 0.25 * Math.sin(ph + 1.2) * w);   // zig-zag bug knee
    ankle.rotation.x = -side * 0.3; ankle.rotation.z = (slot === 1 ? 0.4 : (slot - 1) * -0.7) + 0.2 * Math.sin(ph + 2.0) * w;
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
const KBODY = { height_m: 1.98, wingspan_m: 2.08, weight_kg: 98 };
// generic, faceless Kings: real team colours, no names/logos/numbers; three different skin tones
const kings = [];
for (const skin of [0x5a3a28, 0x8a5a3c, 0xc99a74])
  kings.push(await makeRig([0xe7e9ef, SILVER, 0xe7e9ef, PURPLE, 0xe7e9ef], false, KBODY, 'athlete',
    [skin, PURPLE, PURPLE, 0x1d1f26, 0xf4f4f4, SILVER, 0xf4f4f4, SILVER]));
function kingsDisc() {
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d');
  g.fillStyle = '#5a2d81'; g.beginPath(); g.arc(128, 128, 112, 0, Math.PI * 2); g.fill();
  g.lineWidth = 12; g.strokeStyle = '#c4ced4'; g.stroke();
  g.fillStyle = '#e8ecf0'; g.font = 'bold 84px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('SAC', 128, 134);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
// toy-figure heads (faceless, generic): skin sphere + dark hair cap, like little game figurines
const kHeads = [0x5a3a28, 0x8a5a3c, 0xc99a74].map((skin) => {
  const g = new THREE.Group();
  const head = new THREE.Mesh(new THREE.SphereGeometry(0.15, 28, 20), new THREE.MeshToonMaterial({ color: skin, gradientMap: TOON_RAMP }));
  head.scale.set(0.92, 1.08, 0.95); head.castShadow = true;
  const hair = new THREE.Mesh(new THREE.SphereGeometry(0.156, 28, 12, 0, Math.PI * 2, 0, Math.PI * 0.42), new THREE.MeshToonMaterial({ color: 0x15100c, gradientMap: TOON_RAMP }));
  hair.scale.copy(head.scale); hair.rotation.x = -0.25;
  const band = new THREE.Mesh(new THREE.TorusGeometry(0.142, 0.018, 8, 28), new THREE.MeshToonMaterial({ color: 0x5a2d81, gradientMap: TOON_RAMP }));
  band.rotation.x = Math.PI / 2 - 0.25; band.position.y = 0.05;
  const neck = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.07, 0.16, 14), new THREE.MeshToonMaterial({ color: skin, gradientMap: TOON_RAMP })); neck.position.y = -0.14;
  g.add(head, hair, band, neck); scene.add(g); return g; });

// 2D frame builder in the same px space the rig expects (x right, y down, FY = floor)
function frame(px, py, lean, f, hn, hf, fn, ff) {
  const a = THREE.MathUtils.degToRad(lean) * f;
  const sh = [px + Math.sin(a) * 175, py - Math.cos(a) * 175];
  const rel = (o) => [sh[0] + o[0] * f, sh[1] + o[1]];
  return { p: [px, py], lean, f, sh, hn: rel(hn), hf: rel(hf), fn, ff };
}
const REST_N = [24, 168], REST_F = [-12, 170];
function standing(px, f, t, opts = {}) {
  const bob = Math.sin(t * 2.2 + px) * 6 + Math.abs(Math.sin(t * 4.1 + px * 0.01)) * 10;   // bouncy, never still
  const sway = Math.sin(t * 1.7 + px * 0.013) * 18;                                        // weight shift over planted feet
  const py = C.PY + 22 + bob + (opts.crouch || 0);
  const fr = frame(px + sway, py, (opts.lean ?? 8) + Math.sin(t * 1.3 + px) * 4, f, opts.hn || [REST_N[0] + Math.sin(t * 2.6 + px) * 14, REST_N[1] - 20],
                   opts.hf || [REST_F[0], REST_F[1] - 15 + Math.sin(t * 2.9 + px) * 12], [px + 40 * f, C.FY], [px - 32 * f, C.FY]);
  fr.st = !opts.hn && !opts.hf; return fr;
}
function lying(px, f, t = 0, twitch = 0) {                       // collapsed on the floor, face-up (twitch: legs + arms up like the ant)
  const w = (o) => Math.sin(t * 13 + o) * 22 * twitch;
  return { p: [px, C.G - 60], lean: -82, f, sh: [px - 175 * f, C.G - 50],
           hn: twitch ? [px - 150 * f, C.G - 210 + w(0)] : [px - 300 * f, C.G - 20], hf: twitch ? [px - 120 * f, C.G - 190 + w(2)] : [px - 260 * f, C.G - 10],
           fn: twitch ? [px + 130 * f, C.FY - 150 + w(1)] : [px + 210 * f, C.FY], ff: twitch ? [px + 170 * f, C.FY - 120 + w(3)] : [px + 230 * f, C.FY] };
}
function running(x0, x1, t0, t1, t, f) {                          // simple run: pelvis moves, feet alternate
  const k = smooth((t - t0) / (t1 - t0)), px = lerp(x0, x1, k);
  const ph = (t - t0) * 7;
  const step = (o) => { const s = Math.sin(ph * Math.PI + o); return [px + (34 + s * 70) * f, C.FY - Math.max(0, Math.cos(ph * Math.PI + o)) * 45]; };
  return frame(px, C.PY + 20 + Math.abs(Math.sin(ph * Math.PI)) * 8, 16, f, [50, 120], [-40, 140], step(0), step(Math.PI));
}
function mixF(a, b, k) {                                          // blend two frame records (same facing)
  k = smooth(k); if (k <= 0) return a; if (k >= 1) return b;
  const m = (u, v) => [lerp(u[0], v[0], k), lerp(u[1], v[1], k)];
  return { p: m(a.p, b.p), lean: lerp(a.lean, b.lean, k), f: b.f, sh: m(a.sh, b.sh), hn: m(a.hn, b.hn), hf: m(a.hf, b.hf), fn: m(a.fn, b.fn), ff: m(a.ff, b.ff) };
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
const GLASS = V(HOOP.x + 0.32, HOOP.y + 0.5);
const $ = (id) => document.getElementById(id);
const ui = { kick: $('kicker'), big: $('big'), sk: $('sk'), sa: $('sa'), clk: $('clk'), hpf: $('hpf'), hpv: $('hpv'), card: $('card'),
  tagAnt: $('tagAnt'), tagK: $('tagK') };
{ // lineup card: 3 Kings figurines v 1 ant (pixel icons)
  const g = $('cardc').getContext('2d'); g.imageSmoothingEnabled = false;
  const fig = (x, skin) => { g.fillStyle = skin; g.fillRect(x + 22, 10, 36, 36); g.fillStyle = '#15100c'; g.fillRect(x + 22, 10, 36, 10);
    g.fillStyle = '#5a2d81'; g.fillRect(x + 14, 50, 52, 50); g.fillStyle = '#c4ced4'; g.fillRect(x + 14, 50, 8, 50); g.fillRect(x + 58, 50, 8, 50);
    g.fillStyle = '#5a2d81'; g.fillRect(x + 18, 100, 44, 22); g.fillStyle = skin; g.fillRect(x + 22, 122, 12, 18); g.fillRect(x + 46, 122, 12, 18); };
  fig(40, '#5a3a28'); fig(150, '#8a5a3c'); fig(260, '#c99a74');
  g.fillStyle = '#fff'; g.font = '64px Pix'; g.fillText('v', 400, 110);
  const ax = 560; g.fillStyle = '#3a2418';                      // the ant, belly up, legs in the air
  g.fillRect(ax, 80, 80, 44); g.fillRect(ax + 84, 88, 44, 34); g.fillRect(ax + 132, 82, 46, 40);
  g.fillStyle = '#f4efe6'; g.fillRect(ax + 28, 78, 14, 48);
  g.fillStyle = '#1c120c'; for (let i = 0; i < 6; i++) { g.fillRect(ax + 86 + i * 7, 40 + (i % 2) * 8, 4, 48); }
  g.fillStyle = '#fff'; g.fillRect(ax + 150, 92, 14, 14); g.fillStyle = '#111'; g.fillRect(ax + 152, 94, 4, 4); g.fillRect(ax + 158, 100, 4, 4); g.fillRect(ax + 158, 94, 4, 4); g.fillRect(ax + 152, 100, 4, 4);
}
const CLOCK0 = { play: 462, q2: 318, q3: 570, final: 4.0 }[new URLSearchParams(location.search).get('beat') || 'intro'];
const fmtClock = (s) => s < 10 ? s.toFixed(1) : `${(s / 60) | 0}:${String((s % 60) | 0).padStart(2, '0')}`;
function tagAt(el, p, on) { if (!on) { el.style.opacity = 0; return; } const v = p.clone().project(camera);
  if (v.z > 1 || Math.abs(v.x) > 1.1 || Math.abs(v.y) > 1.1) { el.style.opacity = 0; return; }
  el.style.left = `${(v.x + 1) / 2 * W}px`; el.style.top = `${(1 - v.y) / 2 * H}px`; el.style.opacity = 1; }
const events = [];
const ev = (t, sfx, g = 0) => events.push({ t: +t.toFixed(3), sfx, gain_db: g });
const B = {};                                                    // per-beat timing
// ant's score going INTO each beat (it scores 2 per quarter, Kings never score)
const BASE = { intro: 0, play: 0, q2: 2, q3: 4, final: 6 }[BEAT] ?? 0;
const QLAB = { play: 'Q1', q2: 'Q2', q3: 'Q3', final: 'Q4' }[BEAT] || '';
if (BEAT === 'intro') {
  ev(0.2, 'crowd', -12); ev(DUR * 0.55, 'scratch', -4); ev(DUR * 0.7, 'ooh', -4);
} else if (BEAT === 'play') {
  B.drive0 = 0.6; B.jump = DUR * 0.32; B.clank = B.jump + 0.45; B.land = B.clank + 0.75; B.kick = B.land + 0.55; B.swish = B.kick + 1.25;
  ev(B.jump - 0.3, 'squeak', -4); ev(B.clank, 'rim', 0); ev(B.clank + 0.05, 'ooh', -4); ev(B.land, 'bounce', -2); ev(B.land + 0.25, 'bounce', -8);
  ev(B.kick, 'pop', 0); ev(B.kick, 'whoosh', -4); ev(B.swish, 'swish', 3); ev(B.swish + 0.05, 'airhorn', -6); ev(B.swish + 0.1, 'crowd', 0);
} else if (BEAT === 'q2') {
  // 3-on-0 fast break -> pass to the back of a teammate's head -> he lies down next to the ant -> ant twitch-kicks it off the glass
  B.run0 = 0.3; B.pass = DUR * 0.3; B.bonk = B.pass + 0.45; B.down = B.bonk + 0.5; B.land = B.bonk + 0.8; B.kick = B.land + 0.9;
  B.glass = B.kick + 0.95; B.swish = B.glass + 0.35;
  for (let k = 0; k < 6; k++) ev(B.run0 + 0.25 + k * 0.3, 'bounce', -10);
  ev(B.pass, 'whoosh', -6); ev(B.bonk, 'bonk', 2); ev(B.bonk + 0.1, 'ooh', -3); ev(B.down, 'thud', 0); ev(B.land, 'bounce', -3);
  ev(B.kick, 'pop', 0); ev(B.glass, 'thud', -6); ev(B.swish, 'swish', 3); ev(B.swish + 0.05, 'airhorn', -6); ev(B.swish + 0.1, 'crowd', 0);
} else if (BEAT === 'q3') {
  // free throw straight up -> lands on his own head -> ball rolls to the ant -> the ant coughs it in
  B.shot = DUR * 0.22; B.bonk = B.shot + 1.35; B.roll = B.bonk + 1.5; B.cough = B.roll + 0.55; B.swish = B.cough + 1.1;
  for (let k = 0; k < 3; k++) ev(0.35 + k * 0.45, 'bounce', -6);
  ev(B.shot, 'whoosh', -6); ev(B.bonk, 'bonk', 3); ev(B.bonk + 0.45, 'thud', 0); ev(B.bonk + 0.6, 'bounce', -4); ev(B.bonk + 0.9, 'bounce', -10);
  ev(B.cough, 'cough', 2); ev(B.cough + 0.05, 'pop', -6); ev(B.swish, 'swish', 3); ev(B.swish + 0.05, 'airhorn', -6); ev(B.swish + 0.1, 'crowd', 0);
} else {
  B.shot = DUR * 0.18; B.air = B.shot + 0.95; B.buzz = B.air + 0.6; B.fall = B.buzz + 0.25; B.flip = B.buzz + 0.9;
  ev(B.shot, 'whoosh', -6); ev(B.air, 'bounce', -4); ev(B.air + 0.05, 'scratch', -2); ev(B.buzz, 'airhorn', 0);
  ev(B.fall + 0.35, 'thud', 0); ev(B.fall + 0.45, 'thud', -3); ev(B.flip, 'boom', -2); ev(B.flip + 0.1, 'crowd', 0);
}
window.events = events;
let bigT0 = -1, bigLast = '', bigOnT = -9;
const bigText = (txt, on, t) => { if (!on) { ui.big.style.opacity = 0; return; }
  if (txt !== bigLast || t - bigOnT > 0.12) { bigLast = txt; bigT0 = t; } bigOnT = t;
  const k = Math.min(1, (t - bigT0) / 0.18); const sc = k < 1 ? 0.3 + 0.95 * k : 1 + 0.04 * Math.sin((t - bigT0) * 9);
  ui.big.textContent = txt; ui.big.style.opacity = 1; ui.big.style.transform = `rotate(-4deg) scale(${sc})`; };

window.renderAt = (t) => {
  let scoreA = BASE;
  const K = [];
  let ball = null, camT, camTh, camR, camH = 0.3;
  bigText('', false, t);
  if (BEAT === 'intro') {
    poseAnt(t, { weak: 1 - t / DUR * 0.5 });
    K.push(standing(Pw(0.9), 1, t, { hn: t > DUR * 0.45 ? [60, -100] : REST_N, hf: t > DUR * 0.45 ? [-50, -100] : REST_F }));
    K.push(standing(Pw(-0.1), 1, t + 1, { lean: -4 }));
    K.push(standing(Pw(3.6), -1, t + 2, { hn: [30, 20], hf: [-20, 30] }));
    ball = V(Xw(Pw(-0.1)) + 0.4, 0.12 + Math.abs(Math.cos(t * 4.5)) * 0.8);
    const k = smooth(t / (DUR * 0.6));
    camT = new THREE.Vector3(lerp(ANTX, 1.6, k), lerp(0.25, 1.1, k), 0);
    camTh = lerp(0.15, -0.6, k) + 0.05 * Math.sin(t * 0.5); camR = lerp(1.6, 7.5, k); camH = lerp(0.15, 0.6, k);
    ui.kick.textContent = t < DUR * 0.5 ? 'THE ANT · ON LIFE SUPPORT' : (REC ? `THE KINGS · ${REC}` : 'THE KINGS');
  } else if (BEAT === 'play') {
    poseAnt(t, { weak: 0.6, kick: B.kick });
    let k1;
    if (t < B.jump) k1 = running(Pw(-1.8), Pw(3.3), B.drive0, B.jump, t, 1);
    else {
      const u = Math.min(1, (t - B.jump) / 0.75), py = C.PY - 6 - Math.sin(u * Math.PI) * 230;
      k1 = frame(Pw(3.3) + u * 60, py, 4, 1, [60, -175], [30, -150], [Pw(3.3) + 60, C.FY - Math.sin(u * Math.PI) * 200], [Pw(3.3) + 10, C.FY - Math.sin(u * Math.PI) * 200]);
    }
    K.push(k1);
    K.push(standing(Pw(0.6), 1, t, { lean: 10, hn: t > B.swish ? [10, -40] : REST_N }));
    K.push(standing(Pw(5.4), -1, t + 2, { hn: t > B.swish ? [40, -150] : REST_N, hf: t > B.swish ? [-30, -150] : REST_F }));
    if (t < B.jump + 0.35) { const h = k1.hn; ball = t < B.jump ? V(Xw(k1.p[0]) + 0.45, 0.12 + Math.abs(Math.cos((t - B.drive0) * 7)) * 0.85) : V(Xw(h[0]), (C.G - h[1]) * KY + 0.1); }
    else if (t < B.clank) ball = V(lerp(Xw(Pw(3.6)), HOOP.x - 0.2, (t - B.jump - 0.35) / 0.1), HOOP.y + 0.05);
    else if (t < B.land) ball = arc(V(HOOP.x - 0.22, HOOP.y + 0.05), V(ANTX + 0.1, 0.12), B.clank, B.land - B.clank, t);
    else if (t < B.kick) { const s = t - B.land; ball = V(ANTX + 0.1 + s * 0.1, 0.12 + Math.abs(Math.sin(s * 9)) * 0.25 * Math.exp(-s * 4)); }
    else if (t < B.swish) ball = arc(V(ANTX + 0.15, 0.2), RIMV, B.kick, B.swish - B.kick, t);
    else { const s = t - B.swish; ball = V(HOOP.x - s * 0.3, Math.max(0.12, HOOP.y - 0.45 - 4.9 * s * s)); }
    if (t >= B.swish) scoreA += 2;
    const toAnt = smooth((t - B.clank) / 0.6), toRim = smooth((t - B.kick - 0.2) / 0.7);
    const drive = new THREE.Vector3(Xw(k1.p[0]) + 0.8, 1.5, 0);
    camT = drive.clone().lerp(new THREE.Vector3(ANTX + 0.2, 0.5, 0), toAnt).lerp(new THREE.Vector3(3.6, 2.6, 0), toRim);
    camTh = lerp(-0.5, -0.15, toAnt) + lerp(0, -0.9, toRim); camR = lerp(lerp(6.0, 2.6, toAnt), 5.0, toRim); camH = lerp(0.3, 0.2, toAnt);
    ui.kick.textContent = t < B.clank ? 'Q1 · KINGS BALL' : t < B.kick ? 'Q1 · CLANK' : 'Q1 · THE ANT HAS THE BALL';
  } else if (BEAT === 'q2') {
    poseAnt(t, { weak: 0.8, kick: B.kick });
    // A: ball handler, B: the target (ends lying next to the ant), C: trailing
    const A = t < B.pass ? running(Pw(-3.6), Pw(-0.9), B.run0, B.pass, t, 1)
      : mixF(running(Pw(-3.6), Pw(-0.9), B.run0, B.pass, B.pass, 1), standing(Pw(-0.7), 1, t, { hn: t > B.bonk ? [20, -40] : [90, -20], hf: t > B.bonk ? [-10, -40] : [70, 0] }), (t - B.pass) / 0.3);
    const runB = running(Pw(-2.4), Pw(0.9), B.run0, B.bonk, Math.min(t, B.bonk), 1);
    const Bk = t < B.bonk ? runB : mixF(runB, lying(Pw(0.9), 1, t, smooth((t - B.down) / 0.4)), (t - B.bonk) / 0.45);
    const Ck = t < B.swish - 0.2 ? running(Pw(-4.8), Pw(-1.8), B.run0 + 0.2, B.pass + 0.4, t, 1)
      : standing(Pw(-1.8), 1, t, { hn: [40, -150], hf: [-30, -150] });
    K.push(A, Bk, Ck);
    const headB = () => { const fr = runB; return V(Xw(fr.sh[0]) + 0.05, 2.05); };
    if (t < B.pass) ball = V(Xw(A.p[0]) + 0.45, 0.12 + Math.abs(Math.cos((t - B.run0) * 6.5)) * 0.85);
    else if (t < B.bonk) ball = arc(V(Xw(Pw(-0.9)) + 0.4, 1.4), headB(), B.pass, B.bonk - B.pass, t);
    else if (t < B.land) ball = arc(headB(), V(ANTX - 0.05, 0.12), B.bonk, B.land - B.bonk, t);
    else if (t < B.kick) { const s = t - B.land; ball = V(ANTX - 0.05 + s * 0.12, 0.12 + Math.abs(Math.sin(s * 10)) * 0.3 * Math.exp(-s * 4)); }
    else if (t < B.glass) ball = arc(V(ANTX + 0.1, 0.2), GLASS, B.kick, B.glass - B.kick, t);
    else if (t < B.swish) ball = arc(GLASS, RIMV, B.glass, B.swish - B.glass, t);
    else { const s = t - B.swish; ball = V(HOOP.x - s * 0.2, Math.max(0.12, HOOP.y - 0.45 - 4.9 * s * s)); }
    if (t >= B.swish) scoreA += 2;
    // camera: track the break, punch in on the bonk, hold on the two of them lying there, ride the bank shot
    const toLie = smooth((t - B.bonk - 0.2) / 0.7), toRim = smooth((t - B.kick - 0.1) / 0.8);
    const brk = new THREE.Vector3(Xw(lerp(A.p[0], runB.p[0], 0.5)), 1.4, 0);
    camT = brk.clone().lerp(new THREE.Vector3(1.1, 0.45, 0), toLie).lerp(new THREE.Vector3(3.5, 2.5, 0), toRim);
    camTh = lerp(-0.45, 0.05, toLie) + lerp(0, -0.95, toRim); camR = lerp(lerp(6.2, 4.3, toLie), 5.2, toRim); camH = lerp(0.4, 0.7, toLie);
    ui.kick.textContent = t < B.bonk ? 'Q2 · 3-ON-0 FAST BREAK' : t < B.kick ? "Q2 · HE'S DOING THE ANT" : 'Q2 · OFF THE GLASS';
    bigText('BONK!!!', t > B.bonk && t < B.bonk + 0.9, t);
  } else if (BEAT === 'q3') {
    poseAnt(t, { weak: 0.7, cough: B.cough });
    const ftx = Pw(-0.4);
    let A;
    if (t < B.shot - 0.35) A = standing(ftx, 1, t, { crouch: Math.abs(Math.sin(t * 7)) * 20, hn: [60, 60 + Math.abs(Math.cos(t * 7)) * 60] });
    else if (t < B.bonk) { const u = Math.min(1, (t - B.shot + 0.35) / 0.5); A = frame(ftx, C.PY + 10 - Math.sin(u * Math.PI) * 40, 0, 1, [10, -190], [-10, -180], [ftx + 34, C.FY], [ftx - 26, C.FY]); }
    else A = mixF(frame(ftx, C.PY + 10, 0, 1, [10, -190], [-10, -180], [ftx + 34, C.FY], [ftx - 26, C.FY]), lying(ftx, 1), (t - B.bonk - 0.1) / 0.4);
    K.push(A);
    K.push(standing(Pw(1.1), -1, t, { lean: 2, hn: t > B.bonk ? [60, -120] : REST_N }));
    K.push(standing(Pw(5.0), -1, t + 2, { hn: t > B.swish ? [40, -150] : REST_N, hf: t > B.swish ? [-30, -150] : REST_F }));
    const headA = V(Xw(ftx) + 0.03, 2.12);
    if (t < B.shot - 0.35) ball = V(Xw(ftx) + 0.4, 0.12 + Math.abs(Math.cos(t * 7)) * 0.75);
    else if (t < B.shot) ball = V(Xw(ftx) + 0.08, lerp(1.3, 2.35, (t - B.shot + 0.35) / 0.35));
    else if (t < B.bonk) ball = arc(V(Xw(ftx) + 0.08, 2.35), headA, B.shot, B.bonk - B.shot, t);     // straight up... and down
    else if (t < B.bonk + 0.6) ball = arc(headA, V(Xw(ftx) + 0.9, 0.12), B.bonk, 0.6, t);
    else if (t < B.roll) { const k = smooth((t - B.bonk - 0.6) / (B.roll - B.bonk - 0.6)); ball = V(lerp(Xw(ftx) + 0.9, ANTX - 0.32, k), 0.12 + Math.abs(Math.sin((t - B.bonk) * 9)) * 0.25 * Math.exp(-(t - B.bonk - 0.6) * 4)); }
    else if (t < B.cough) ball = V(ANTX - 0.32, 0.12);
    else if (t < B.swish) ball = arc(V(ANTX - 0.32, 0.15), RIMV, B.cough, B.swish - B.cough, t);
    else { const s = t - B.swish; ball = V(HOOP.x - s * 0.2, Math.max(0.12, HOOP.y - 0.45 - 4.9 * s * s)); }
    if (t >= B.swish) scoreA += 2;
    const up = Math.exp(-Math.pow((t - (B.shot + B.bonk) / 2) / 0.6, 2));
    const toAnt = smooth((t - B.bonk - 0.8) / 0.8), toRim = smooth((t - B.cough - 0.1) / 0.7);
    camT = new THREE.Vector3(Xw(ftx) + 0.4, 1.6 + up * 1.2, 0).lerp(new THREE.Vector3(ANTX - 0.45, 0.35, 0), toAnt).lerp(new THREE.Vector3(3.4, 2.4, 0), toRim);
    camTh = lerp(-0.35, 0.25, toAnt) + lerp(0, -1.0, toRim); camR = lerp(lerp(5.0, 3.0, toAnt), 5.2, toRim); camH = lerp(0.2, 0.35, toAnt);
    ui.kick.textContent = t < B.bonk ? 'Q3 · KINGS FREE THROW' : t < B.cough ? 'Q3 · 0 FOR 1 · SELF-BONK' : 'Q3 · *COUGH*';
    bigText(t < B.cough ? 'BONK!!!' : '*COUGH*', (t > B.bonk && t < B.bonk + 0.9) || (t > B.cough && t < B.cough + 0.9), t);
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
    const toAnt = smooth((t - B.buzz) / 0.8);
    camT = new THREE.Vector3(lerp(1.4, ANTX, toAnt), lerp(1.4, 0.45, toAnt), 0);
    camTh = lerp(-0.7, 0.2, toAnt) + 0.15 * Math.sin(t * 0.6); camR = lerp(6.5, 2.4, toAnt); camH = lerp(0.4, 0.25, toAnt);
    ui.kick.textContent = t < B.buzz ? 'Q4 · 0.4 LEFT' : 'FINAL';
    bigText(t > B.flip ? 'THE ANT WINS' : 'BUZZER!!!', t > B.buzz, t);
  }
  // reactions: any idle King grabs his head after the ant scores
  const scored = B.swish != null ? t - B.swish : B.flip != null ? t - B.flip : -1;
  if (scored > 0.15) K.forEach((fr) => { if (!fr.st) return; const j = Math.sin(t * 9 + fr.p[0]) * 8;
    fr.hn = [fr.sh[0] + 30 * fr.f, fr.sh[1] - 150 + j]; fr.hf = [fr.sh[0] - 10 * fr.f, fr.sh[1] - 145 - j]; });
  K.forEach((fr, i) => { const o = poseRig(kings[i], fr); // seated on the neck (no bobblehead float), tilted with the spine
    kHeads[i].position.copy(o.neckPos).addScaledVector(o.upDir, 0.19);
    kHeads[i].quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), o.upDir).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(0, fr.f > 0 ? 0.25 : -0.25, 0))); });
  if (ball) { ballM.position.set(ball.x, Math.max(0.12, ball.y), 0.05); ballM.rotation.z = -t * 8; }
  ui.sk.textContent = '0'; ui.sa.textContent = String(scoreA);
  ui.clk.textContent = BEAT === 'intro' ? 'PRE' : `${QLAB} ${fmtClock(Math.max(0, CLOCK0 - (BEAT === 'final' ? t * (CLOCK0 / Math.max(0.1, B.buzz)) : t)))}`;
  const hp = BEAT === 'final' && t > B.flip ? Math.min(100, 1 + (t - B.flip) * 160) : 1;
  ui.hpf.style.width = `max(8px, ${hp}%)`; ui.hpv.textContent = `${hp | 0}%`; ui.hpv.style.opacity = hp < 2 && Math.sin(t * 12) < 0 ? 0.25 : 1;
  ui.card.style.opacity = BEAT === 'intro' && t > DUR * 0.62 && t < DUR * 0.95 ? 1 : 0;
  if (B.swish != null && t > B.swish && t < B.swish + 1.1) bigText('BUCKET!!!', true, t);
  crowd.userData.led.offset.x = (t * 0.06) % 1;
  // ---- cinematic layer: slow orbit drift + handheld wobble + impact kicks (shake, dutch roll, FOV punch)
  let kick = 0, roll = 0;
  for (const e of events) {
    const w = { bonk: 1, rim: 0.6, thud: 0.5, boom: 1, swish: 0.45, airhorn: 0.3, cough: 0.5 }[e.sfx]; if (!w) continue;
    const d = t - e.t; if (d < 0 || d > 0.6) continue;
    const k = w * Math.exp(-d * 7); kick = Math.max(kick, k); roll += k * (e.t * 7 % 2 > 1 ? 1 : -1) * 0.07;
  }
  camTh += 0.12 * Math.sin(t * 0.37 + 1) ;
  camR *= 1 - 0.04 * Math.sin(t * 0.23);
  const hx = Math.sin(t * 1.7) * 0.025 + Math.sin(t * 3.1) * 0.012, hy = Math.cos(t * 1.3) * 0.02;
  const sh = kick * 0.09;
  camera.position.set(camT.x + Math.sin(camTh) * camR + hx + Math.sin(t * 83) * sh, camT.y + camH + hy + Math.cos(t * 71) * sh, Math.cos(camTh) * camR);
  camera.lookAt(camT);
  camera.rotateZ(roll + Math.sin(t * 0.5) * 0.015);
  camera.fov = 40 - 7 * kick; camera.updateProjectionMatrix();
  const swT = B.swish != null && t > B.swish ? Math.exp(-(t - B.swish) * 4) : 0;
  updateNet(BEAT === 'play' && t > B.clank && t < B.clank + 1 && t < B.swish ? 0.6 * Math.exp(-(t - B.clank) * 5) : swT);
  tagAt(ui.tagAnt, ant.position.clone().add(new THREE.Vector3(0, 0.75, 0)), true);
  const kb = K[0] && !K[0].st ? kHeads[0].position.clone().add(new THREE.Vector3(0, 0.32, 0)) : null;
  tagAt(ui.tagK, kb || new THREE.Vector3(), !!kb && BEAT !== 'intro');
  renderer.render(scene, camera);
};
window.ready = Promise.resolve(true);
