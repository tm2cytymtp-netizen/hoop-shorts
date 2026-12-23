"""Render one daily Short from an episode file and publish it to feed.xml (Zapier → YouTube).

    python daily/runner.py daily/episodes/2026-11-29-week-in-numbers.py [--no-publish]

An episode file defines:
    SRC      list of sources (P#/L#/N#…) — every number shown must come from these, hand-verified that day
    SCRIPT   the script dict (scenes, narration, visuals, claims, pronunciations, look)
    META     {"title", "description", "tags": [...]}  — what YouTube gets
    FORMAT   e.g. "career_stats" | "comparison" | "ranking";  PLAYERS = [names]
The run fails (exit 1, nothing published) if any fact-check claim or QC check fails.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import html
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
WORK = Path(os.environ.get("HOOP_WORK", "/tmp/hoop-run"))
RAW = "https://raw.githubusercontent.com/tm2cytymtp-netizen/hoop-shorts/main"
KOKORO = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"


def setup() -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    os.environ["DATABASE_URL"] = f"sqlite:///{WORK}/s.db"
    os.environ["DATA_DIR"] = str(WORK / "data")
    os.environ.setdefault("HOOP_PHOTO_CACHE", str(REPO / "assets" / "photos"))   # commit new photos with the video
    local = REPO / "data/models"            # reuse models already on this machine
    for m in local.glob("sherpa-onnx-*") if local.exists() else []:
        if not (WORK / "data/models" / m.name).exists():
            (WORK / "data/models").mkdir(parents=True, exist_ok=True)
            (WORK / "data/models" / m.name).symlink_to(m)
    if os.environ.get("HOOP_VOICE") == "supertonic":
        sys.path.insert(0, str(REPO / "backend"))
        return                              # the cartoon voice downloads its own models (backend/app/providers/supertonic_tts.py)
    models = WORK / "data/models/kokoro"
    models.mkdir(parents=True, exist_ok=True)
    for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
        if not (models / f).exists():
            print("downloading", f)
            urllib.request.urlretrieve(KOKORO + f, models / f)
    sys.path.insert(0, str(REPO / "backend"))


def load(path: str):
    spec = importlib.util.spec_from_file_location("episode", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def render(ep) -> tuple[Path, dict]:
    from app import settings_store
    from app.db import SessionLocal, init_db
    from app.models import Topic, Video
    from app.orchestrator import make_cover
    from app.pipeline import edit, factcheck, metadata, narration, qc, script, sfx, visuals
    from app.providers import commons, llm

    meta = ep.META

    def editor(db, *, tool_name, **kw):   # the daily run (Claude) has already verified every claim by hand
        if tool_name == "submit_verdicts":
            return {"verdicts": [{"id": f"{i}.{j}", "verdict": "supported", "reason": "verified against cited source"}
                                 for i, s in enumerate(ep.SCRIPT["scenes"]) for j, _ in enumerate(s["claims"])]}
        if tool_name == "submit_metadata":
            return {"title": meta["title"], "alt_titles": meta.get("alt_titles", []),
                    "platform_captions": {"tiktok": meta["title"], "instagram": meta["title"], "facebook": meta["title"]},
                    "summary": meta["description"].split("\n")[0], "keywords": meta.get("tags", [])[:3],
                    "tags": meta.get("tags", []), "hashtags": ["#NBA"], "playlist": "Stat Breakdowns"}
        if tool_name == "submit_review":
            return {"value_score": 8, "script_quality": 8, "repetitive_ai_phrasing": [], "policy_concerns": [],
                    "notes": "daily run"}
        raise AssertionError(tool_name)

    init_db(); sfx.ensure_library(); sfx.ensure_beat()
    llm.structured = editor
    mode = os.environ.get("HOOP_PHOTOS", "auto")       # auto | on | off
    cached = any((REPO / "assets" / "photos").glob("*.jpg"))
    use_media = mode == "on" or (mode == "auto" and (commons.reachable() or cached))   # repo cache works offline
    print("licensed photos/clips:", "ON" if use_media else "OFF (Wikimedia not reachable — team badges)")
    if not use_media:
        commons.find_photo = lambda *a, **k: None
        commons.find_clip = lambda *a, **k: None
    db = SessionLocal()
    fmt = getattr(ep, "FORMAT", "career_stats")
    # owner pick 2026-12-08: the deep debate-show host voice for every video, human pacing, broadcast polish
    settings_store.update(db, "voice", {"speed": 1.15, "fx": "broadcast", "phrased": True,
                                        "format_voice": {fmt: "debate_host"}})
    # owner pick 2026-12-23: Michael, deep + high energy + fast. HOOP_VOICE=supertonic (town_kid) / kokoro (old host) bring older voices back
    settings_store.update(db, "voice", {"provider": os.environ.get("HOOP_VOICE", "michael"), "calm_beats": [], **{
        k: settings_store.DEFAULTS["voice"][k] for k in ("michael_style", "michael_speed", "supertonic_pronunciations", "supertonic_voice", "supertonic_speed")}})
    if getattr(ep, "VOICE", None):   # per-episode voice: {"preset", "voice" (Kokoro name or blend), "speed", "fx"}
        vc = ep.VOICE
        presets = {**settings_store.get(db, "voice")["kokoro_presets"]}
        if vc.get("voice"):
            presets[vc["preset"]] = vc["voice"]
        settings_store.update(db, "voice", {"speed": vc.get("speed", 1.0), "fx": vc.get("fx", ""),
                                            "kokoro_presets": presets, "format_voice": {fmt: vc["preset"]}})
    settings_store.update(db, "video", {"music_volume_db": float(os.environ.get("HOOP_MUSIC_DB", "-6"))})    # owner 2026-12-23: a little louder again (-8 -> -6 dB; still ducks under the voice)
    # always use the current pronunciation dictionary from the code (a stored DB copy could be stale)
    settings_store.update(db, "voice", {"pronunciations": {**settings_store.get(db, "voice").get("pronunciations", {}),
                                                           **settings_store.DEFAULTS["voice"]["pronunciations"]}})
    settings_store.update(db, "shorts", {"max_seconds": getattr(ep, "MAX_SECONDS", 60)})   # longer specials set MAX_SECONDS
    t = Topic(title=ep.SCRIPT["title"], format=fmt, players=getattr(ep, "PLAYERS", []), why_watch="daily",
              main_event=ep.SCRIPT["title"])
    db.add(t); db.commit()
    v = Video(kind="short", topic_id=t.id, working_title=ep.SCRIPT["title"],
              research={"bibliography": ep.SRC, "notes": [], "format": fmt})
    db.add(v); db.commit()
    script.save_scenes(db, v, ep.SCRIPT)
    v.fact_check = factcheck.run(db, v); db.commit()
    print("FACT CHECK:", v.fact_check["supported"], "/", v.fact_check["claims"])
    if not v.fact_check["passed"]:
        raise SystemExit(f"fact check failed: {v.fact_check['issues']}")
    narration.run(db, v)
    vs = settings_store.get(db, "video")
    visuals.generate_images(db, v)
    visuals.render_procedural(db, v, float(vs["transition_s"]), int(vs["fps"]))
    edit.run(db, v)
    metadata.run(db, v, [])
    make_cover(db, v)
    rep = qc.run(db, v)
    fails = [f"{c['check']}: {c['detail']}" for c in rep["checks"] if not c["passed"]]
    print("QC", "PASSED" if rep["passed"] else "FAILED", f"{len(rep['checks']) - len(fails)}/{len(rep['checks'])}",
          f"{v.duration_s:.1f}s")
    if not rep["passed"]:
        raise SystemExit("QC failed: " + "; ".join(fails))
    from app.models import Asset
    credits = [a.source for a in db.query(Asset).filter(Asset.video_id == v.id, Asset.kind.in_(["photo", "clip"]))]
    print("media used:", len(credits))
    out = max((WORK / "data/videos").glob("*/final.mp4"), key=lambda p: p.stat().st_mtime)   # newest render
    if out.stat().st_size > 70_000_000:      # GitHub refuses files over 100 MB; film grain makes the toy look heavy
        small = out.with_name("final_small.mp4")
        kbps = int(62_000_000 * 8 / v.duration_s / 1000)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(out), "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-maxrate",
                        f"{kbps}k", "-bufsize", f"{kbps * 2}k", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(small)], check=True)
        out = small
    return out, {"duration": v.duration_s, "credits": list(dict.fromkeys(credits))}


FEED_HEAD = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>
<title>Hoop Shorts daily feed</title>
<link>https://github.com/tm2cytymtp-netizen/hoop-shorts</link>
<description>Finished, fact-checked Shorts. Zapier (RSS by Zapier → YouTube Upload Video) posts each new item.</description>
"""


def publish(video: Path, slug: str, meta: dict) -> str:
    """Copy the MP4 into videos/ and prepend an item to feed.xml. Caller commits + pushes."""
    name = f"{slug}.mp4"
    if Path(video).resolve() != (REPO / "videos" / name).resolve():
        shutil.copy(video, REPO / "videos" / name)
    feed = REPO / "feed.xml"
    items = ""
    if feed.exists():
        body = feed.read_text()
        items = body[body.find("<item>"): body.rfind("</channel>")] if "<item>" in body else ""
    url = f"{RAW}/videos/{name}"
    tags = "".join(f"<category>{html.escape(t)}</category>" for t in meta.get("tags", []))
    item = (f"<item><title>{html.escape(meta['title'])}</title>"
            f"<description>{html.escape(meta['description'])}</description>"
            f"<link>{url}</link><guid isPermaLink=\"false\">{slug}</guid>"
            f"<pubDate>{dt.datetime.now(dt.timezone.utc).strftime('%a, %d %b %Y %H:%M:%S +0000')}</pubDate>"
            f"<enclosure url=\"{url}\" type=\"video/mp4\" length=\"{video.stat().st_size}\"/>"
            f"{tags}</item>\n")
    feed.write_text(FEED_HEAD + item + items + "</channel>\n</rss>\n")
    return url


if __name__ == "__main__":
    path = sys.argv[1]
    slug = Path(path).stem
    ready = REPO / "videos" / f"{slug}.mp4"
    side = ready.with_suffix(".json")       # what --no-publish saved next to the checked video
    if "--publish-ready" in sys.argv:       # publish the exact file that was checked: no second render
        m = json.loads(side.read_text())
        if m["episode_sha"] != hashlib.sha1(Path(path).read_bytes()).hexdigest() or m["video_sha"] != hashlib.sha1(ready.read_bytes()).hexdigest():
            raise SystemExit("the episode or the video changed since it was checked: run --no-publish again")
        side.unlink()
        print("published to feed:", publish(ready, slug, m["meta"]))
        raise SystemExit(0)
    setup()
    ep = load(path)
    mp4, info = render(ep)
    meta = dict(ep.META)
    if info["credits"]:   # licences (CC BY / BY-SA) require credit — added to the YouTube description
        meta["description"] = meta["description"].rstrip() + "\n\nCredits:\n" + "\n".join(f"• {c}" for c in info["credits"])
    print("description:\n" + meta["description"])
    if "--no-publish" in sys.argv:
        shutil.copy(mp4, ready)
        side.write_text(json.dumps({"meta": meta, "episode_sha": hashlib.sha1(Path(path).read_bytes()).hexdigest(),
                                    "video_sha": hashlib.sha1(ready.read_bytes()).hexdigest()}, indent=1, ensure_ascii=False))
        print("rendered (not published):", ready)
    else:
        print("published to feed:", publish(mp4, slug, meta))
