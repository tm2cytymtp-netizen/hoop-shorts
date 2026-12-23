import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { FBXLoader } from 'three/addons/loaders/FBXLoader.js';
export { THREE, RoundedBoxGeometry };
export const W = 1080, H = 1920;
export const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export const clamp01 = (k) => Math.min(1, Math.max(0, k)), lerp = (a, b, k) => a + (b - a) * k;
export const smooth = (k) => { k = clamp01(k); return k * k * (3 - 2 * k); }, seg = (t, a, b) => clamp01((t - a) / (b - a));
export const easeOut = (k) => 1 - (1 - clamp01(k)) ** 3, easeIn = (k) => clamp01(k) ** 3, back = (k) => { k = clamp01(k) - 1; return 1 + 2.7 * k ** 3 + 1.7 * k * k; };
export function rng(s = 7) { return () => (s = (s * 16807) % 2147483647) / 2147483647; }
// ---------------------------------------------------------------- renderer: every frame is an average of N sub-frames, each with its own
// time (motion blur), pixel offset (AA), lens position (depth of field), sun position (soft shadow) and sky-light direction (ambient occlusion)
export const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE[new URLSearchParams(location.search).get('sm') || 'BasicShadowMap']; renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
renderer.autoClear = true; document.body.appendChild(renderer.domElement);
const RT = (w, h, depth) => new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, depthBuffer: depth, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter });
const SC = +(new URLSearchParams(location.search).get('sc') || 0.75), LW = Math.round(W * SC), LH = Math.round(H * SC);
const hdr = RT(LW, LH, true), acc = new THREE.WebGLRenderTarget(W, H, { type: THREE.FloatType, depthBuffer: false, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
const q1 = RT(W / 4, H / 4), q2 = RT(W / 4, H / 4), e1 = RT(W / 12 | 0, H / 12 | 0), e2 = RT(W / 12 | 0, H / 12 | 0);
const ocam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)), qs = new THREE.Scene(); quad.frustumCulled = false; qs.add(quad);
const VS = 'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }';
const sh = (fs, u, o = {}) => new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: 'varying vec2 v;' + fs, uniforms: u, depthTest: false, depthWrite: false, ...o });
const add = sh('uniform sampler2D t; uniform float k; uniform vec2 o; void main(){ gl_FragColor=vec4(min(texture2D(t,v+o).rgb,vec3(24.))*k,1.); }', { o: { value: new THREE.Vector2() }, t: { value: null }, k: { value: 1 } }, { blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor });
const bright = sh('uniform sampler2D t; uniform vec2 px; void main(){ vec3 c=vec3(0.); for(int i=0;i<4;i++)for(int j=0;j<4;j++) c+=texture2D(t,v+px*(vec2(i,j)-1.5)).rgb; c/=16.; float l=max(c.r,max(c.g,c.b)); gl_FragColor=vec4(c*smoothstep(.85,1.9,l),1.); }', { t: { value: null }, px: { value: new THREE.Vector2(1 / W, 1 / H) } });
const blur = sh('uniform sampler2D t; uniform vec2 d; void main(){ vec3 c=vec3(0.); float s=0.; for(int i=-7;i<=7;i++){ float w=exp(-float(i*i)/20.); c+=texture2D(t,v+d*float(i)).rgb*w; s+=w; } gl_FragColor=vec4(c/s,1.); }', { t: { value: null }, d: { value: new THREE.Vector2() } });
export const grade = { exposure: 1, bloom: 0.55, sat: 1.12, vig: 0.34, lift: [0.0, 0.0, 0.006], gain: [1, 1, 1], flash: 0, fade: 0 };
const fin = sh(`uniform sampler2D t,b,c; uniform float ex,bl,sat,vig,seed,flash,fade; uniform vec3 lift,gain;
 vec3 aces(vec3 x){ mat3 A=mat3(.59719,.076,.0284,.35458,.90834,.13383,.04823,.01566,.83777), B=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602); x=A*x; x=(x*(x+.0245786)-.000090537)/(x*(.983729*x+.4329510)+.238081); return clamp(B*x,0.,1.); }
 void main(){ vec2 p=vec2(1./1080.,1./1920.); vec3 x0=texture2D(t,v).rgb, s1=texture2D(t,v+vec2(p.x,0.)).rgb,s2=texture2D(t,v-vec2(p.x,0.)).rgb,s3=texture2D(t,v+vec2(0.,p.y)).rgb,s4=texture2D(t,v-vec2(0.,p.y)).rgb; vec3 mn=min(x0,min(min(s1,s2),min(s3,s4))),mx=max(x0,max(max(s1,s2),max(s3,s4))); x0=clamp(x0+(x0*4.-s1-s2-s3-s4)*.32,mn*.8,mx*1.2); vec3 x=x0 + (texture2D(b,v).rgb*.55+texture2D(c,v).rgb*.75)*bl; x*=ex*gain; vec2 q=(v-.5)*vec2(.8,1.); x*=1.-vig*smoothstep(.12,.62,dot(q,q)*2.2); x+=flash; x=aces(x*1.35)+lift; float l=dot(x,vec3(.2126,.7152,.0722)); x=mix(vec3(l),x,sat);
 x=pow(clamp(x,0.,1.),vec3(1./2.2)); float n=fract(sin(dot(gl_FragCoord.xy+seed,vec2(12.9898,78.233)))*43758.5453)-.5; gl_FragColor=vec4((x+n*.014)*(1.-fade),1.); }`,
 { t: { value: null }, b: { value: null }, c: { value: null }, ex: { value: 1 }, bl: { value: 1 }, sat: { value: 1 }, vig: { value: 0 }, seed: { value: 0 }, flash: { value: 0 }, fade: { value: 0 }, lift: { value: V3() }, gain: { value: V3(1, 1, 1) } });
const pass = (m, tgt) => { quad.material = m; renderer.setRenderTarget(tgt); renderer.render(qs, ocam); };
const hal = (i, b) => { let f = 1, r = 0; while (i > 0) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; };
export function renderShot(S, t, N, shutter = 0.6 / 30) {
  const { scene, camera, sun, dome } = S; renderer.setRenderTarget(acc); renderer.setClearColor(0, 1); renderer.clear();
  for (let i = 0; i < N; i++) {
    const a = hal(i + 1, 2), b = hal(i + 1, 3), c = hal(i + 1, 5); S.update(t + ((i + 0.5) / N - 0.5) * shutter);
    camera.updateMatrixWorld(true); const cp = camera.position.clone(), cq = camera.quaternion.clone();
    if (S.aperture) { const r = Math.sqrt(a) * S.aperture, th = b * Math.PI * 2, off = V3(Math.cos(th) * r, Math.sin(th) * r, 0).applyQuaternion(cq), fd = S.focus ? Math.max(0.3, S.focus.clone().sub(cp).dot(V3(0, 0, -1).applyQuaternion(cq))) : 6;
      const fp = cp.clone().add(V3(0, 0, -fd).applyQuaternion(cq)); const roll = V3(0, 1, 0).applyQuaternion(cq); camera.position.add(off); camera.up.copy(roll); camera.lookAt(fp); camera.up.set(0, 1, 0); }
    camera.setViewOffset(LW, LH, b - 0.5, c - 0.5, LW, LH); add.uniforms.o.value.set((0.5 - b) / LW, (c - 0.5) / LH); camera.updateMatrixWorld(true);
    if (sun) { sun.position.copy(S.sunPos).add(V3(a - 0.5, c - 0.5, b - 0.5).multiplyScalar(S.sunSize ?? 1.6)).add(sun.target.position); }
    if (dome) { const th = (i + 0.35) / N * Math.PI * 2 * 0.618 * N, el = lerp(0.25, 0.95, (i + 0.5) / N), rr = Math.sqrt(1 - el * el); dome.position.set(Math.cos(th) * rr, el, Math.sin(th) * rr).multiplyScalar(14).add(dome.target.position); }
    renderer.setRenderTarget(hdr); renderer.setClearColor(S.clear ?? 0, 1); renderer.clear(); renderer.render(scene, camera); camera.position.copy(cp); camera.quaternion.copy(cq);
    add.uniforms.t.value = hdr.texture; add.uniforms.k.value = 1 / N; renderer.autoClear = false; pass(add, acc); renderer.autoClear = true;
  }
  bright.uniforms.t.value = acc.texture; pass(bright, q1);
  for (let k = 0; k < 2; k++) { blur.uniforms.t.value = q1.texture; blur.uniforms.d.value.set(4 / W, 0); pass(blur, q2); blur.uniforms.t.value = q2.texture; blur.uniforms.d.value.set(0, 4 / H); pass(blur, q1); }
  blur.uniforms.t.value = q1.texture; blur.uniforms.d.value.set(12 / W, 0); pass(blur, e1); blur.uniforms.t.value = e1.texture; blur.uniforms.d.value.set(0, 12 / H); pass(blur, e2); blur.uniforms.t.value = e2.texture; blur.uniforms.d.value.set(12 / W, 0); pass(blur, e1);
  const u = fin.uniforms, g = { ...grade, ...(S.grade || {}) }; u.t.value = acc.texture; u.b.value = q1.texture; u.c.value = e1.texture; u.ex.value = g.exposure; u.bl.value = g.bloom; u.sat.value = g.sat; u.vig.value = g.vig; u.seed.value = (t * 977) % 311; u.lift.value.set(...g.lift); u.gain.value.set(...g.gain); u.flash.value = g.flash; u.fade.value = g.fade; pass(fin, null);
}
// ---------------------------------------------------------------- materials, props
export const col = (c) => new THREE.Color(c);
export const mat = (c, r = 0.55, m = 0, o = {}) => new THREE.MeshStandardMaterial({ color: col(c), roughness: r, metalness: m, ...o });
export const glow = (c, k = 3) => new THREE.MeshBasicMaterial({ color: col(c).multiplyScalar(k) });
export const M = (g, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o; };
export const rbox = (w, h, d, m, r = 0.03, s = 3) => M(new RoundedBoxGeometry(w, h, d, s, Math.min(r, w / 2.01, h / 2.01, d / 2.01)), typeof m === 'string' ? mat(m) : m);
export function ctex(w, h, draw, rep) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); } return t; }
export function envFrom(stops, cards = []) { const s = new THREE.Scene(), g = new THREE.SphereGeometry(20, 32, 16); const m = new THREE.MeshBasicMaterial({ side: THREE.BackSide, map: ctex(16, 256, (x) => { const l = x.createLinearGradient(0, 0, 0, 256); stops.forEach(([k, c]) => l.addColorStop(k, c)); x.fillStyle = l; x.fillRect(0, 0, 16, 256); }) }); s.add(new THREE.Mesh(g, m));
  for (const [p, sz, c, k] of cards) { const o = new THREE.Mesh(new THREE.PlaneGeometry(...sz), new THREE.MeshBasicMaterial({ color: col(c).multiplyScalar(k), side: THREE.DoubleSide })); o.position.set(...p); o.lookAt(0, 0, 0); s.add(o); }
  const p = new THREE.PMREMGenerator(renderer), r = p.fromScene(s, 0.03); return r.texture; }
export function sky(stops, k = 1) { const m = new THREE.Mesh(new THREE.SphereGeometry(140, 48, 24), new THREE.MeshBasicMaterial({ side: THREE.BackSide, fog: false, depthWrite: false, map: ctex(16, 512, (x) => { const l = x.createLinearGradient(0, 0, 0, 512); stops.forEach(([a, c]) => l.addColorStop(a, c)); x.fillStyle = l; x.fillRect(0, 0, 16, 512); }) })); m.material.color.setScalar(k); m.renderOrder = -10; return m; }
export function lights(scene, { sun = '#ffd9a8', sunK = 3, pos = [6, 9, 5], dome = '#bcd6ff', domeK = 1.2, ext = 7, res = 1536 } = {}) {
  const mk = (c, k, r, e) => { const l = new THREE.DirectionalLight(c, k); l.castShadow = true; l.shadow.mapSize.set(r, r); Object.assign(l.shadow.camera, { left: -e, right: e, top: e, bottom: -e, near: 0.5, far: 60 }); l.shadow.bias = -0.0006; l.shadow.normalBias = 0.02; l.shadow.radius = 3; scene.add(l, l.target); return l; };
  return { sun: mk(sun, sunK, res, ext), dome: mk(dome, domeK, 640, ext), sunPos: V3(...pos) }; }
// ---------------------------------------------------------------- toy characters
const meta = await fetch('toy.json').then((r) => r.json()), bin = await fetch('toy.bin').then((r) => r.arrayBuffer());
const arr = (C, [o, n]) => new C(bin, o, n); const GEO = {};
for (const [k, p] of Object.entries(meta.parts)) { const g = new THREE.BufferGeometry(); const pos = arr(Float32Array, p.pos); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(arr(Float32Array, p.nor), 3)); g.setAttribute('skinIndex', new THREE.BufferAttribute(arr(Uint16Array, p.si), 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(arr(Float32Array, p.sw), 4)); g.setIndex(new THREE.BufferAttribute(arr(Uint32Array, p.idx), 1)); GEO[k] = g; }
// decals and fabric are painted in bind-pose space, so they stay glued to the cloth while it bends
export function cloth(c, { r = 0.7, decal = null, rect = [0, 1.25, 0.3, 0.3], back = null, stripe = null, weave = 0, trim = null, rim = 0.12, rimc = '#ffffff' } = {}) {
  const m = mat(c, r); const u = { dT: { value: decal }, bT: { value: back }, rc: { value: new THREE.Vector4(...rect) }, sc: { value: col(stripe || '#fff') }, tc: { value: col(trim || '#fff') }, rm: { value: col(rimc).multiplyScalar(rim) } };
  m.onBeforeCompile = (s) => { Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 bP; varying vec3 bN;').replace('#include <begin_vertex>', '#include <begin_vertex>\nbP=position; bN=normal;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 bP; varying vec3 bN; uniform sampler2D dT,bT; uniform vec4 rc; uniform vec3 sc,tc,rm;')
      .replace('#include <color_fragment>', `#include <color_fragment>\n vec3 bn=normalize(bN); ${stripe ? 'float sd=smoothstep(.052,.046,abs(bP.z))*step(.6,abs(bn.x)); diffuseColor.rgb=mix(diffuseColor.rgb,sc,sd);' : ''}
      ${trim || ''}${decal || back ? `vec2 q=vec2((bP.x-rc.x)/rc.z+.5,(bP.y-rc.y)/rc.w+.5); if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.){ ${decal ? 'if(bn.z>.15){ vec4 d=texture2D(dT,q); diffuseColor.rgb=mix(diffuseColor.rgb,d.rgb,d.a); }' : ''} ${back ? 'if(bn.z<-.15){ vec4 d=texture2D(bT,vec2(1.-q.x,q.y)); diffuseColor.rgb=mix(diffuseColor.rgb,d.rgb,d.a); }' : ''} }` : ''}`.replace(trim || '\u0000', ''))
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>\n ${weave ? `vec3 wp=bP*${(weave * 1).toFixed(1)}; vec3 fo=bP*vec3(9.,13.,9.); float f1=sin(fo.y*1.7+fo.x*2.1+sin(fo.x*1.3+fo.z)*1.4), f2=sin(fo.y*2.9-fo.x*1.6+cos(fo.z*2.+fo.y)*1.2); normal=normalize(normal+vec3(.05*f2,.10*f1+.05*f2,0.)); normal=normalize(normal+.05*vec3(sin(wp.x*6.28)*cos(wp.y*3.14),sin(wp.y*6.28)*cos(wp.x*3.14),0.));` : ''}`)
      .replace('#include <opaque_fragment>', 'float fr=pow(1.-saturate(dot(normal,normalize(vViewPosition))),3.); outgoingLight+=rm*fr*(.35+.65*saturate(normal.y*.5+.5));\n#include <opaque_fragment>'); };
  m.customProgramCacheKey = () => [!!decal, !!back, !!stripe, weave].join(); return m; }
export const numTex = (n, fg, bg, word) => ctex(512, 512, (g) => { g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; const f = (s, y, z, l) => { g.font = `${z}px Anton`; g.lineWidth = l; g.strokeStyle = bg; g.strokeText(s, 256, y); g.fillStyle = fg; g.fillText(s, 256, y); }; if (word) f(word, 92, 118, 12); f(String(n), word ? 318 : 262, word ? 300 : 380, 26); });
const boxSurf = (w, h, d, r) => new RoundedBoxGeometry(w, h, d, 5, r);
export function hairCap(root, c, { hw = 0.27, hh = 0.29, hd = 0.265, cy = 0.29, len = 0.03, n = 520, fade = 0.12, big = 1 } = {}) {
  const base = M(boxSurf(hw * 2 + 0.02, hh * 0.86, hd * 2 - 0.02, 0.13), mat(c, 0.95), 0, cy + hh * 0.62, -0.03); root.add(base);
  const g = new THREE.IcosahedronGeometry(1, 1), im = new THREE.InstancedMesh(g, mat(c, 0.92), n), R = rng(5), m4 = new THREE.Matrix4(); im.receiveShadow = true; let k = 0;
  while (k < n) { const u = R() * 2 - 1, v = R(), w = R() * 2 - 1; let p = V3(u, lerp(-0.12, 1.2, v), w); const q = V3(Math.abs(p.x) ** 3.4, Math.abs(p.y) ** 3.4, Math.abs(p.z) ** 3.4); const s = (q.x + q.y + q.z) ** (1 / 3.4); p.divideScalar(s); const y = p.y; if (y < 0.36 || (p.z > 0.55 && y < 0.9)) continue;
    p.set(p.x * (hw + 0.012), p.y * (hh + 0.012) + cy, p.z * (hd + 0.012) - 0.006); const f = smooth((y - fade) / 0.6), z = lerp(0.017, 0.034 + len * 0.3, f) * (0.75 + R() * 0.5) * big; m4.compose(p.addScaledVector(V3(p.x, p.y - cy, p.z).normalize(), len * f * R()), new THREE.Quaternion().setFromEuler(new THREE.Euler(R() * 6, R() * 6, 0)), V3(z, z, z)); im.setMatrixAt(k++, m4); } root.add(im); return im; }
export class Toy {
  constructor(scene, o) { this.o = o; this.root = new THREE.Group(); scene.add(this.root); const B = this.b = {}; const list = [];
    for (const j of meta.joints) { const b = new THREE.Bone(); b.name = 'mixamorig' + j.name; const p = j.parent ? meta.joints.find((k) => k.name === j.parent).pos : [0, 0, 0]; b.position.set(j.pos[0] - p[0], j.pos[1] - p[1], j.pos[2] - p[2]); b.userData.rest = b.position.clone(); B[j.name] = b; list.push(b); (j.parent ? B[j.parent] : this.root).add(b); }
    this.root.updateMatrixWorld(true); const sk = new THREE.Skeleton(list); this.meshes = {};
    for (const [k, m] of Object.entries(o.parts)) { const s = new THREE.SkinnedMesh(GEO[k], m); s.castShadow = s.receiveShadow = true; s.frustumCulled = false; s.bind(sk, new THREE.Matrix4()); this.root.add(s); this.meshes[k] = s; }
    const h = this.head = new THREE.Group(); B.Head.add(h); h.position.y = 0.0; const skin = o.parts.skin; h.add(M(boxSurf(0.54, 0.58, 0.53, 0.17), skin.clone ? cloth(o.skin, { r: 0.5, rim: 0.1, rimc: '#ffb48a' }) : skin, 0, 0.29, 0));
    for (const s of [-1, 1]) { const e = M(new THREE.SphereGeometry(0.065, 20, 14), mat(o.skin, 0.55), 0.275 * s, 0.27, -0.01); e.scale.set(0.5, 1, 0.8); h.add(e); }
    if (o.face) { const g = new THREE.CircleGeometry(0.236, 64), P = g.attributes.position; const pg = new THREE.PlaneGeometry(0.472, 0.472, 40, 40), Q = pg.attributes.position; for (let i = 0; i < Q.count; i++) { const x = Q.getX(i), y = Q.getY(i), l = Math.hypot(x, y); const e = Math.max(0, l - 0.15); Q.setZ(i, -e * e * 3.2); } pg.computeVertexNormals();
      const fm = mat('#ffffff', 0.62, 0, { map: o.face, emissive: col('#ffffff'), emissiveMap: o.face, emissiveIntensity: o.faceGlow ?? 0.32, transparent: true, alphaMap: ctex(512, 512, (c) => { c.fillStyle = '#000'; c.fillRect(0, 0, 512, 512); c.fillStyle = '#fff'; c.beginPath(); c.arc(256, 256, 250, 0, 7); c.fill(); }) }); const f = M(pg, fm, 0, 0.285, 0.2695); f.castShadow = false; h.add(f); this.faceMat = fm;
      const ring = M(new THREE.TorusGeometry(0.237, 0.011, 12, 72), mat(o.ring || '#ffc93a', 0.25, 0.75), 0, 0.285, 0.2545); h.add(ring); }
    if (o.hair !== null) hairCap(h, o.hair || '#120d0a', o.hairOpt); if (o.scale) this.root.scale.setScalar(o.scale); this.q0 = {}; }
  reset() { for (const b of Object.values(this.b)) { b.quaternion.identity(); b.position.copy(b.userData.rest); } }
  // euler offsets in body axes: {Spine:[x,y,z], ...}; arms rest along +-x
  pose(P) { for (const [k, e] of Object.entries(P)) { if (k === 'hips') { this.b.Hips.position.copy(this.b.Hips.userData.rest).add(V3(...e)); continue; } this.b[k].quaternion.setFromEuler(new THREE.Euler(e[0], e[1], e[2], 'YXZ')); } }
  add(k, x, y, z) { this.b[k].quaternion.premultiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z, 'YXZ'))); }
  wpos(k, off) { this.root.updateMatrixWorld(true); return this.b[k].localToWorld(off ? off.clone() : V3()); }
  grip(side, k = 1) { const s = side === 'Left' ? 1 : -1; for (const n of ['HandMiddle1', 'HandMiddle2']) this.b[side + n].quaternion.setFromEuler(new THREE.Euler(0, 0, -s * 1.1 * k)); this.b[side + 'HandThumb1'].quaternion.setFromEuler(new THREE.Euler(0, s * 0.2 * k, -s * 0.5 * k)); }
  // two-bone IK in world space. side 'Left'/'Right', limb 'arm'/'leg'; pole = world direction the elbow/knee points to
  ik(side, limb, tgt, pole, w = 1, handQ = null) { const [A, Bn, C] = limb === 'arm' ? ['Arm', 'ForeArm', 'Hand'] : ['UpLeg', 'Leg', 'Foot'], a = this.b[side + A], b = this.b[side + Bn], c = this.b[side + C]; const qa = a.quaternion.clone(), qb = b.quaternion.clone(), qc = c.quaternion.clone(); this.root.updateMatrixWorld(true);
    const sc = this.root.scale.x, pa = a.getWorldPosition(V3()), l1 = b.position.length() * sc, l2 = c.position.length() * sc, d = tgt.clone().sub(pa), D = Math.min(Math.max(d.length(), Math.abs(l1 - l2) + 0.01), (l1 + l2) * 0.999); d.normalize(); const pn = pole.clone().addScaledVector(d, -pole.dot(d)).normalize(), ca = (l1 * l1 + D * D - l2 * l2) / (2 * l1 * D), sa = Math.sqrt(Math.max(0, 1 - ca * ca)); const el = pa.clone().addScaledVector(d, ca * l1).addScaledVector(pn, sa * l1), en = pa.clone().addScaledVector(d, D);
    const aim = (bn, child, from, to, up) => { const pq = bn.parent.getWorldQuaternion(new THREE.Quaternion()); const y1 = child.position.clone().normalize(), zr = limb === 'arm' ? V3(0, 0, 1) : V3(0, 0, 1); const basis = (u, v) => { const x = u.clone().normalize(), z = v.clone().addScaledVector(x, -v.dot(x)).normalize(), y = z.clone().cross(x); return new THREE.Matrix4().makeBasis(x, y, z); }; const R0 = basis(y1, zr), R1 = basis(to.clone().sub(from), up); const wq = new THREE.Quaternion().setFromRotationMatrix(R1.multiply(R0.invert())); bn.quaternion.copy(pq.invert().multiply(wq)); bn.updateMatrixWorld(true); };
    const bendUp = limb === 'arm' ? pn.clone().negate() : pn; aim(a, b, pa, el, bendUp); aim(b, c, el, en, bendUp); if (handQ) { const pq = c.parent.getWorldQuaternion(new THREE.Quaternion()); c.quaternion.copy(pq.invert().multiply(handQ)); } if (w < 1) { a.quaternion.slerpQuaternions(qa, a.quaternion.clone(), w); b.quaternion.slerpQuaternions(qb, b.quaternion.clone(), w); c.quaternion.slerpQuaternions(qc, c.quaternion.clone(), w); } this.root.updateMatrixWorld(true); }
}
// ---------------------------------------------------------------- motion capture clips retargeted onto the toy
const CL = {};
export async function clip(name) { if (CL[name]) return CL[name]; const f = await new FBXLoader().loadAsync(`../anims/${name}.fbx`); const src = {}; f.traverse((o) => { if (o.isBone && !src[o.name.replace(/^mixamorig\d*:?/, '')]) src[o.name.replace(/^mixamorig\d*:?/, '')] = o; }); f.updateMatrixWorld(true);
  const rq = f.getWorldQuaternion(new THREE.Quaternion()).invert(), rel = (b) => rq.clone().multiply(b.getWorldQuaternion(new THREE.Quaternion())); const rest = {}; for (const j of meta.joints) if (src[j.name]) rest[j.name] = rel(src[j.name]).invert(); const hip0 = f.worldToLocal(src.Hips.getWorldPosition(V3())); const mx = new THREE.AnimationMixer(f), a = f.animations[0]; mx.clipAction(a).play();
  return CL[name] = { dur: a.duration, hip0, apply(toy, t, { inPlace = true, w = 1, skip = [] } = {}) { mx.setTime(((t % a.duration) + a.duration) % a.duration); f.updateMatrixWorld(true); const wq = {}; for (const j of meta.joints) { const n = j.name, pq = j.parent ? wq[j.parent] : new THREE.Quaternion(); wq[n] = rest[n] ? rel(src[n]).multiply(rest[n]) : pq.clone(); if (skip.includes(n)) continue; const l = pq.clone().invert().multiply(wq[n]); if (w >= 1) toy.b[n].quaternion.copy(l); else toy.b[n].quaternion.slerp(l, w); }
      const k = 0.92 / hip0.y, p = f.worldToLocal(src.Hips.getWorldPosition(V3())).sub(hip0).multiplyScalar(k); this.root = p.clone(); if (inPlace) { p.x = 0; p.z = 0; } const T = toy.b.Hips.userData.rest.clone().add(p); if (w >= 1) toy.b.Hips.position.copy(T); else toy.b.Hips.position.lerp(T, w); } }; }
export const loadTex = async (u) => { const t = await new THREE.TextureLoader().loadAsync(u); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
await document.fonts.load('40px Anton');
