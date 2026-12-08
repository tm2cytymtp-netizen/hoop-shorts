# 3D prototype (three.js, rendered headless in Chrome with software WebGL)
- `index3.html` + `scene3.js`: rigged Mixamo X Bot (from the three.js examples) driven by two-bone IK, build-mode
  shader (blueprint wireframe -> dissolve-in solid per body part), procedural court/hoop/crowd, licensed face disc.
- Render: `npm install three@0.170.0` here, put face_disc.png / face_holo.png / fonts next to the html, then
  `python capture.py out.mp4 7.6 --page index3.html --captions caps.json`.
- ~130 s for 7.6 s of video on 2 CPUs.
