"""Render the three.js scene frame by frame in headless Chrome (software WebGL) and pipe frames to ffmpeg.
usage: python capture.py out.mp4 DURATION [--frames t1,t2,...] [--captions captions.json]"""
import functools
import os
import http.server
import json
import subprocess
import sys
import threading
import time

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = 8765


JOB = None


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        if JOB and path.split("?")[0].startswith("/job/"):
            return os.path.join(JOB, path.split("?")[0][len("/job/"):])
        return super().translate_path(path)


def serve():
    h = functools.partial(Handler, directory=ROOT)
    h.log_message = lambda *a, **k: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def caption_at(caps, t):
    for c in caps:
        if c["start"] <= t < c["end"]:
            return c["html"]
    return ""


def main():
    out, dur = sys.argv[1], float(sys.argv[2])
    stills = None
    caps = []
    if "--frames" in sys.argv:
        stills = [float(x) for x in sys.argv[sys.argv.index("--frames") + 1].split(",")]
    if "--captions" in sys.argv:
        caps = json.load(open(sys.argv[sys.argv.index("--captions") + 1]))
    global JOB, PORT
    if "--job" in sys.argv:
        JOB = sys.argv[sys.argv.index("--job") + 1]
    PORT = 8800 + os.getpid() % 150
    srv = serve()
    fps = 30
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True,
                               args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist",
                                     "--enable-webgl"])
        pg = br.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        logs = []
        pg.on("console", lambda m: logs.append(m.text))
        pg.on("pageerror", lambda e: logs.append("PAGEERROR " + str(e)))
        pg.goto(f"http://127.0.0.1:{PORT}/" + (sys.argv[sys.argv.index("--page") + 1] if "--page" in sys.argv else "index.html") + "?job=job" + ("&" + sys.argv[sys.argv.index("--query") + 1] if "--query" in sys.argv else ""))
        pg.wait_for_function("typeof window.renderAt === 'function'", timeout=180000)
        pg.evaluate("window.ready")
        pg.wait_for_timeout(300)
        pg.wait_for_timeout(400)
        if stills is not None:
            for t in stills:
                pg.evaluate("([t, c]) => window.renderAt(t, c)", [t, caption_at(caps, t)])
                pg.screenshot(path=f"{out}_{t:.2f}.png")
            print("\n".join([l for l in logs if "GL Driver" not in l][-10:]))
            br.close()
            return
        ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg",
                               "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out],
                              stdin=subprocess.PIPE)
        t0 = time.time()
        n = int(dur * fps)
        for i in range(n):
            t = i / fps
            pg.evaluate("([t, c]) => window.renderAt(t, c)", [t, caption_at(caps, t)])
            ff.stdin.write(pg.screenshot(type="jpeg", quality=93))
        ff.stdin.close()
        ff.wait()
        if "--events" in sys.argv:
            ev = pg.evaluate("window.events || []")
            open(sys.argv[sys.argv.index("--events") + 1], "w").write(json.dumps(ev))
        print(f"{n} frames in {time.time() - t0:.0f}s")
        print("\n".join([l for l in logs if "GL Driver" not in l][-10:]))
        br.close()
    srv.shutdown()


if __name__ == "__main__":
    main()
