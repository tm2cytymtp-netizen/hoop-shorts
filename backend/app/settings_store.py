"""User-editable settings with safe defaults (stored in the DB, edited from the dashboard)."""
from __future__ import annotations

import copy

from sqlalchemy.orm import Session

from .models import Setting

DEFAULTS: dict = {
    "channel": {
        "name": "",
        "language": "en",
        "format": "shorts",            # shorts | long — what "Generate New Video" and auto-production make
        "youtube_channel_id": "",      # UC... — used to confirm posts and read public view counts (no API)
        "categories": [
            "NBA memes", "Funny basketball moments", "Player comparisons", "Crazy basketball statistics",
            "Basketball hot takes", "NBA rivalries", "Unexpected basketball moments", "Historical NBA moments",
            "Greatest players debates", "NBA news and trending stories", "What-if scenarios", "NBA rankings",
            "Basketball facts", "Funny hypothetical situations", "Legendary NBA moments", "Basketball storytimes",
        ],
        # Relative weights for the daily mix of formats (A–G in the brief)
        # Stats-first channel (hoopgraphs / NBArecap style). recap needs the BALLDONTLIE ALL-STAR plan.
        "format_mix": {"career_stats": 4, "comparison": 3, "fact": 2, "recap": 2, "ranking": 1, "storyline": 1,
                       "news_reaction": 1, "meme": 0, "hypothetical": 0},
    },
    "ai": {
        # Free stack: gemini (free tier) + Wikipedia research, cloudflare (free FLUX) + The Met CC0 artworks.
        # Paid upgrade: llm_provider "anthropic" (+ live web search), image_provider "fal" (+ AI motion).
        "llm_provider": "gemini",
        "gemini_model": "gemini-3.5-flash",
        "gemini_model_fast": "gemini-3.1-flash-lite",
        "image_provider": "cloudflare",
        "cf_image_model": "@cf/black-forest-labs/flux-1-schnell",
        "use_museum_artworks": True,
        "llm_model": "claude-sonnet-5-5",           # research, scripting, fact-checking
        "llm_model_fast": "claude-haiku-5-5",       # cheap helper calls (scoring, metadata)
        "web_search_max_uses": 12,
        "web_search_tool": "web_search_20250305",   # Anthropic server tool version
        "blocked_domains": ["quora.com", "reddit.com", "pinterest.com", "facebook.com", "tiktok.com"],
        "image_model": "fal-ai/flux-pro/v1.1",      # any fal text-to-image endpoint
        "image_size": {"width": 1920, "height": 1088},
        "video_model": "fal-ai/kling-video/v2.1/standard/image-to-video",
        "video_clip_seconds": 5,
        "animated_scene_ratio": 0.25,                # share of scenes that get AI motion (rest: camera moves)
    },
    "voice": {
        # respellings checked against Kokoro's phonemizer (Celtics -> "sel-tiks", not "kel-tiks")
        "pronunciations": {"Celtics": "Selltix", "Hayward": "Hayword", "Kobe": "Kobey", "Dončić": "Donchich",
                           "Doncic": "Dawnchich", "Jerome": "/dʒəɹˈoʊm/", "Wagner": "Vahgner",
                           "Giannis": "Yahnis", "Cunningham": "Cunninghum",
                           "A'ja": "Asia", "Adebayo": "/ˌædəbˈaɪoʊ/",
                           # owner 2026-12-10: fix mispronounced names (checked against Kokoro's phonemizer)
                           "Kawhi": "/kəwˈaɪ/", "Rieti": "/ɹiˈɛti/", "Gianna": "/dʒiˈɑːnə/", "Divac": "/dˈiːvɑːts/",
                           "Vlade": "/vlˈɑːdeɪ/", "Jokic": "/jˈoʊkɪtʃ/", "Jokić": "/jˈoʊkɪtʃ/", "Nikola": "/nˈiːkoʊlə/",
                           "Wembanyama": "/wˌɛmbɑːnjˈɑːmə/", "Embiid": "/ɛmbˈiːd/", "Tatum": "/tˈeɪɾəm/",
                           "Sengun": "/ʃˈɛŋɡuːn/", "Şengün": "/ʃˈɛŋɡuːn/", "Kuminga": "/kuːmˈɪŋɡə/", "Ausar": "/ɑːsˈɑːɹ/",
                           "Shai": "/ʃˈeɪ/", "Jrue": "/dɹˈuː/", "Sabonis": "/səbˈoʊnɪs/", "Domantas": "/doʊmˈɑːntəs/",
                           "Vucevic": "/vˈuːtʃəvɪtʃ/", "Vučević": "/vˈuːtʃəvɪtʃ/", "Nurkic": "/nˈʊɹkɪtʃ/",
                           "Jaime": "/hˈaɪmi/", "Jaquez": "/hˈɑːkɛz/", "Olajuwon": "/oʊlˈɑːdʒuwɑːn/", "Dikembe": "/dɪkˈɛmbeɪ/", "Mutombo": "/muːtˈɑːmboʊ/",
                           "Nowitzki": "/noʊvˈɪtski/", "Dwyane": "/dwˈeɪn/", "Shaquille": "/ʃəkˈiːl/",
                           "Durant": "/dəɹˈænt/", "Mikal": "/mɪkˈɑːl/", "Jong Un": "/dʒˈʊŋ ˈʊn/", "Notre Dame": "/nˌoʊɾɚ dˈeɪm/",
                           # Giannis life story (Dec 2026)
                           "Antetokounmpo": "/ˌɑːntɛtəkˈuːnpoʊ/", "Thanasis": "/θɑːnˈɑːsɪs/", "Kostas": "/kˈɔːstɑːs/",
                           "Sepolia": "/sɛpˈoʊliə/", "Filathlitikos": "/fˌiːlɑːθlˌiːtɪkˈɔːs/", "Lagos": "/lˈeɪɡɑːs/", "Strahinja": "/strˈɑːhiːnjə/", "Nemanja": "/nˈɛmɑːnjə/", "Sombor": "/sˈɔːmbɔːr/", "Tomball": "/tˈɑːmbɔːl/"},
        # respellings for the cartoon voice, each checked by transcribing test reads (2026-12-22). Names not listed are read right as written.
        "supertonic_pronunciations": {"Shai": "Shay", "Gilgeous": "Giljus", "Antetokounmpo": "Ahn-teh-toe-koon-po", "Doncic": "Dawnchich",
                                      "Dončić": "Dawnchich", "Jokić": "Yokitch", "Jokic": "Yokitch", "Kawhi": "Ka-why",
                                      "Olajuwon": "Oh-lah-juh-wahn", "Nowitzki": "No-vitski", "Sengun": "Shen-goon", "Şengün": "Shen-goon",
                                      "Shaquille": "Shakeel", "Shaq": "Shack", "Dwyane": "Dwayne", "Ausar": "Ah-sar", "Jrue": "Drew",
                                      "Dikembe": "Dih-kem-bay", "Mutombo": "Moo-tom-bo", "A'ja": "Asia", "Manute": "Muh-noot", "Bol": "Bowl",
                                      "Isiah": "Isaiah", "Nickeil": "Nick-eel"},
        "michael_style": "michael_capcut", "michael_speed": 1.0,
        "supertonic_voice": "town_kid", "supertonic_speed": 1.3, "calm_beats": [],
        "provider": "kokoro",          # kokoro = free, runs on your computer | elevenlabs = paid
        "kokoro_presets": {
            "energetic_commentator": "am_puck", "funny_meme_narrator": "am_eric",
            "debate_host": "am_fenrir*0.65+am_onyx*0.35",   # owner pick 2026-12-08: deep debate-show host (original, not a real person)
            "warm_storyteller": "am_michael",  # deeper, warmer, most natural-sounding free male voice
            "casual_genz": "am_liam", "sports_analyst": "am_puck",   # owner picked Puck 2026-12-07
            "dramatic_documentary": "bm_george",
        },
        # owner request 2026-12-07: one clear, consistent voice for every video
        "format_voice": {k: "debate_host" for k in ("career_stats", "recap", "meme", "comparison", "fact",
                         "storyline", "ranking", "hypothetical", "news_reaction", "hof_build", "star_build")},
        "speed": 1.15,                 # owner 2026-12-08: a bit faster overall (phrased mode adds real pauses)
        "fx": "broadcast",             # compressor + chest/presence EQ (kokoro_tts.FX)
        "phrased": True,               # phrase-by-phrase read with human pauses (kokoro_tts.PAUSE_AFTER)
        "preset": "debate_host",
        "presets": {
            # ElevenLabs voice IDs: replace with voices from your ElevenLabs Voice Library.
            "male_documentary": {"voice_id": "", "stability": 0.5, "similarity_boost": 0.8, "style": 0.15},
            "female_documentary": {"voice_id": "", "stability": 0.5, "similarity_boost": 0.8, "style": 0.15},
            "deep_cinematic": {"voice_id": "", "stability": 0.4, "similarity_boost": 0.85, "style": 0.35},
            "calm_educational": {"voice_id": "", "stability": 0.65, "similarity_boost": 0.75, "style": 0.05},
        },
        "model_id": "eleven_multilingual_v2",
        "speed": 1.0,
    },
    "video": {
        "target_minutes": [8, 15],
        "art_style": ("bold cartoon illustration, vibrant saturated colors, thick clean outlines, exaggerated "
                      "funny facial expressions, basketball arena lighting, meme style"),
        "music_volume_db_textonly": -9,  # louder bed when a meme has no narration
        "label_ai_visuals": False,
        "show_data_footer": False,     # source line at the bottom of charts (sources are always in the description)     # cartoon memes are obviously stylised; disclosure goes in the description
        "burn_subtitles": False,       # captions are always uploaded as a track; burn-in optional
        "music_volume_db": -24,
        "transition": "fade",
        "transition_s": 0.0,           # 0 = hard cuts with sound-effect hits (Shorts style)
        "dynamic_bg": True,            # animated broadcast-style backgrounds behind charts
        "fps": 30,
    },
    "publishing": {
        # zapier_rss   — fully automatic & public: a Zap (RSS → YouTube 'Upload Video') posts each Short
        #                at its scheduled time. No Google Cloud project needed.
        # manual_batch — download a weekly pack and schedule it yourself in YouTube Studio (~10 min/week).
        # youtube_api  — your own Google Cloud project (needs YouTube's audit before uploads can be public).
        "method": "zapier_rss",
        "feed_key": "",                # auto-generated secret that protects the feed URL
    },
    "data": {
        "balldontlie_tier": "free",    # free | all_star ($9.99/mo: per-game player stats → nightly recaps)
    },
    "shorts": {
        "target_seconds": [15, 45],
        "max_seconds": 50,          # owner rule 2026-11-29: aim 30-45s, hard cap 50s
        "animated_scenes": 0,          # AI image-to-video clips per Short (paid: fal.ai only)
        "times": ["11:00", "15:00", "19:00"],   # daily posting times; 3/day ≈ 90 posts/month fits Zapier's free 100
        "days": ["mon", "tue", "wed", "thu", "fri", "sat", "sun"],
        "image_size": {"width": 816, "height": 1440},
    },
    "schedule": {
        "days": ["mon", "wed", "fri"],
        "time": "15:00",
        "timezone": "America/New_York",
        "lead_days": 4,                 # start production this many days before a slot
        "auto_produce": True,           # produce videos automatically to fill upcoming slots
        "approval_mode": "auto",        # auto = publish only when ALL checks pass | manual = you approve each
        "shorts_per_video": 3,
        "auto_shorts": True,
        "shorts_upload": False,
    },
    "budget": {
        "max_per_video_usd": 25.0,
        "max_monthly_usd": 300.0,
        "max_images_per_video": 70,
        "max_video_requests_per_video": 15,
    },
    # Editable price table used for estimates and the cost ledger. Check your providers'
    # current pricing pages and update these — they are estimates, not quotes.
    "pricing": {
        "llm_input_per_mtok": 3.0,
        "llm_output_per_mtok": 15.0,
        "llm_fast_input_per_mtok": 1.0,
        "llm_fast_output_per_mtok": 5.0,
        "web_search_per_1k": 10.0,
        "image_each": 0.04,
        "video_per_second": 0.056,
        "tts_per_1k_chars": 0.20,
        "storage_per_gb_month": 0.021,
    },
    "quality": {
        "min_factcheck_supported_ratio": 0.95,
        "max_similarity_to_previous": 0.35,
        "min_value_score": 6,
        "target_lufs": -14,
    },
}


def _deep_merge(base: dict, over: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in (over or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def get_all(db: Session) -> dict:
    stored = {s.key: s.value for s in db.query(Setting).all()}
    out = {k: _deep_merge(v, stored.get(k) or {}) if isinstance(v, dict) else stored.get(k, v)
           for k, v in DEFAULTS.items()}
    if not out["publishing"]["feed_key"]:
        import secrets
        update(db, "publishing", {"feed_key": secrets.token_urlsafe(24)})
        return get_all(db)
    return out


def get(db: Session, section: str) -> dict:
    return get_all(db)[section]


def update(db: Session, section: str, value: dict) -> dict:
    if section not in DEFAULTS:
        raise KeyError(section)
    row = db.get(Setting, section)
    merged = _deep_merge((row.value if row else {}) or {}, value)
    if row:
        row.value = merged
    else:
        db.add(Setting(key=section, value=merged))
    db.commit()
    return get(db, section)
