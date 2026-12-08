// World-space retargeting between two Mixamo-named skeletons that share a T-pose rest but not bone axes.
import * as THREE from 'three';
const _q = new THREE.Quaternion();
export function makeRetargeter(srcRoot, dstRoot, dstHipsHeight) {
  const src = {}, dst = {};
  srcRoot.traverse((o) => { if (o.isBone) src[o.name.replace(/^mixamorig:?/, '')] = o; });
  dstRoot.traverse((o) => { if (o.isBone) dst[o.name.replace(/^mixamorig:?/, '')] = o; });
  srcRoot.updateMatrixWorld(true); dstRoot.updateMatrixWorld(true);
  const rel = (root, b) => { const rq = root.getWorldQuaternion(new THREE.Quaternion()).invert(); return rq.multiply(b.getWorldQuaternion(new THREE.Quaternion())); };
  const names = Object.keys(dst).filter((n) => src[n]);
  const srcRest = {}, dstRest = {};
  for (const n of names) { srcRest[n] = rel(srcRoot, src[n]); dstRest[n] = rel(dstRoot, dst[n]); }
  const srcHip0 = srcRoot.worldToLocal(src.Hips.getWorldPosition(new THREE.Vector3()));
  const dstHip0 = dst.Hips.position.clone();
  const k = dstHipsHeight / srcHip0.y;
  // order parents before children
  const ordered = []; dstRoot.traverse((o) => { if (o.isBone) { const n = o.name.replace(/^mixamorig:?/, ''); if (src[n]) ordered.push(n); } });
  return {
    names,
    // after the source mixer has been evaluated: write the pose into the destination bones (root-relative)
    apply(weight = 1, inPlace = true) {
      srcRoot.updateMatrixWorld(true);
      const dRootQ = dstRoot.getWorldQuaternion(new THREE.Quaternion());
      for (const n of ordered) {
        const sq = rel(srcRoot, src[n]);
        const delta = sq.multiply(srcRest[n].clone().invert());           // rotation from rest, in root space
        const want = delta.multiply(dstRest[n]);                          // root-relative target rotation
        const b = dst[n];
        const parentRel = b.parent.isBone ? rel(dstRoot, b.parent) : (() => { const pq = b.parent.getWorldQuaternion(new THREE.Quaternion()); return dRootQ.clone().invert().multiply(pq); })();
        const local = parentRel.invert().multiply(want);
        if (weight >= 1) b.quaternion.copy(local); else b.quaternion.slerp(local, weight);
        b.updateMatrixWorld(true);
      }
      // hips translation: source displacement from rest, scaled to the destination body
      const sp = srcRoot.worldToLocal(src.Hips.getWorldPosition(new THREE.Vector3())).sub(srcHip0).multiplyScalar(k);
      if (inPlace) { sp.x = 0; sp.z = 0; }
      // convert root-space displacement into the hips' parent space
      const parent = dst.Hips.parent;
      const rootToParent = new THREE.Matrix4().copy(parent.matrixWorld).invert().multiply(dstRoot.matrixWorld);
      const v = sp.clone().applyMatrix4(new THREE.Matrix4().extractRotation(rootToParent));
      const s = new THREE.Vector3(); rootToParent.decompose(new THREE.Vector3(), new THREE.Quaternion(), s);
      const target = dstHip0.clone().add(v.multiply(s));
      if (weight >= 1) dst.Hips.position.copy(target); else dst.Hips.position.lerp(target, weight);
      dstRoot.updateMatrixWorld(true);
    },
  };
}
