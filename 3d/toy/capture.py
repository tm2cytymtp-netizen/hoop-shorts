"""Render one toy scene (3d/toy/scenes.js): python capture.py JOBDIR frames A B N   -> JOBDIR/f/%05d.jpg (skips frames that exist, so it resumes)
                                          python capture.py JOBDIR stills t1,t2 N  -> JOBDIR/still_<t>.jpg"""
import base64, functools, http.server, json, os, sys, threading, time
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOB = os.path.abspath(sys.argv[1])


class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = path.split("?")[0]
        return os.path.join(JOB, p[5:]) if p.startswith("/job/") else super().translate_path(path)

    def log_message(self, *a):
        pass


def main():
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("HOOP_CHROME", "/usr/bin/google-chrome"), headless=True,
                              args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--enable-webgl"])
        g = b.new_page(viewport={"width": 1080, "height": 1920})
        logs = []
        g.on("console", lambda m: logs.append(m.text) if "GL Driver" not in m.text and "FBXLoader" not in m.text and "404" not in m.text else None)
        sc = os.environ.get("HOOP_TOY_SCALE", "0.75")
        g.goto(f"http://127.0.0.1:{srv.server_port}/toy/index.html?sc={sc}")
        g.wait_for_function("window.ok||window.err", timeout=300000)
        if g.evaluate("window.err"):
            print("ERR", g.evaluate("window.err"), logs[-5:])
            sys.exit(1)
        json.dump(g.evaluate("window.sfx"), open(os.path.join(JOB, "events.json"), "w"))
        shot = lambda i, n: base64.b64decode(g.evaluate("([i,n])=>window.frame(i,n)", [i, n]).split(",")[1])
        t0 = time.time()
        if sys.argv[2] == "stills":
            for t in sys.argv[3].split(","):
                open(f"{JOB}/still_{t}.jpg", "wb").write(shot(round(float(t) * 30), int(sys.argv[4])))
        else:
            a, z, n = map(int, sys.argv[3:6])
            os.makedirs(f"{JOB}/f", exist_ok=True)
            for i in range(a, z):
                fn = f"{JOB}/f/{i:05d}.jpg"
                if not os.path.exists(fn):
                    open(fn + ".tmp", "wb").write(shot(i, n))
                    os.replace(fn + ".tmp", fn)
        print(f"{time.time() - t0:.0f}s", *logs[-4:], sep=" | ")
        b.close()


if __name__ == "__main__":
    main()
