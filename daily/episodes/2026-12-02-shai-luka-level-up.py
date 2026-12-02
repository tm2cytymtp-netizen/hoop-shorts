"""WEDNESDAY Dec 2, 2026 — this season vs last: Luka and Shai are both scoring MORE. Who leveled up more?

Sources fetched Dec 2, 2026 (Basketball-Reference fetches were refused unattended, so per RUNBOOK every number is
cross-checked on two other sources):
- SGA 2026-27: 32.0 PPG, 4.9 APG — NBA.com player page (latest game Nov 30 at BKN) and StatMuse "sga stats"
  (20 GP, latest game Nov 30). SGA 2025-26: 31.1 PPG, 6.6 APG, 68 GP — ESPN stats page and StatMuse "sga 2026".
- Luka 2026-27: 35.8 PPG — NBA.com player page (latest game Nov 30 vs HOU) and StatMuse 2026-27 leaders sidebar.
  Luka 2025-26: 33.5 PPG — StatMuse "most points per game player nba 2026" and ESPN stats page (64 GP).
"""
from app.providers import wiki_stats

THRU = "Nov 30, 2026"


def P(sid, name, url, team, rows, title):
    st = {"player": name, "team": team,
          "rows": [{"season": s, "team": team, "PPG": p, "APG": a, "champion": False, "led_league": {}}
                   for s, p, a in rows],
          "career": None, "url": url, "revid": None, "permalink": url}
    src = wiki_stats.as_source(st, sid, "2026-12-02")
    src["title"] = title
    return src


SRC = [
    P("P1", "Shai Gilgeous-Alexander", "https://www.statmuse.com/nba/ask/sga-stats", "Oklahoma City",
      [("2025–26", 31.1, 6.6), ("2026–27", 32.0, 4.9)],
      f"Shai Gilgeous-Alexander — 2025-26 (ESPN + StatMuse) and 2026-27 through {THRU} (NBA.com + StatMuse)"),
    P("P2", "Luka Dončić", "https://www.nba.com/player/1629029/Luka-Doncic", "Lakers",
      [("2025–26", 33.5, None), ("2026–27", 35.8, None)],
      f"Luka Dončić — 2025-26 (ESPN + StatMuse) and 2026-27 through {THRU} (NBA.com + StatMuse)"),
    {"id": "X1", "url": "https://www.nba.com/players/shai/gilgeous-alexander/1628983", "cited": True, "tier": 2,
     "title": "NBA.com: Shai Gilgeous-Alexander season averages (checked 2026-12-02)", "player_stats": None,
     "excerpts": ["2026-27: 32.0 PPG, 4.0 RPG, 4.9 APG"]},
    {"id": "X2", "url": "https://www.statmuse.com/nba/ask/sga-2026", "cited": True, "tier": 2,
     "title": "StatMuse: SGA 2025-26 (checked 2026-12-02); ESPN agrees", "player_stats": None,
     "excerpts": ["2025-26: 68 GP, 31.1 PPG, 4.3 RPG, 6.6 APG"]},
    {"id": "X3", "url": "https://www.espn.com/nba/player/stats/_/id/3945274/index", "cited": True, "tier": 2,
     "title": "ESPN: Luka Dončić per-game stats (checked 2026-12-02); StatMuse agrees", "player_stats": None,
     "excerpts": ["2025-26 (LAL): 64 GP, 33.5 PPG"]},
    {"id": "X4", "url": "https://www.statmuse.com/nba/ask/most-points-per-game-player-nba-2026", "cited": True,
     "tier": 2, "title": "StatMuse: 2026-27 PPG leaders (checked 2026-12-02); NBA.com agrees", "player_stats": None,
     "excerpts": ["2026-27: Luka Dončić 35.8 PPG, Shai Gilgeous-Alexander 32.0 PPG"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


BOTH = ["Luka Dončić", "Shai Gilgeous-Alexander"]
SCRIPT = {
    "title": "Luka and Shai are both scoring MORE than last season", "logline": "Two scoring kings, both leveled up.",
    "format": "career_stats", "mood": "hype", "narrated": True, "pronunciations": {},
    "look": {"team": "Oklahoma City", "watermark": "2"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        {"section": "hook", "sfx": "boom",
         "narration": "Luka and Shai were already scoring kings. This season? They're both getting BETTER.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "2026-27 vs last season",
                    "text": "THEY GOT BETTER?!", "chart": {"players": BOTH}},
         "claims": [c("Both players' 2026-27 PPG is higher than their 2025-26 PPG", "P1", "P2")]},
        {"section": "build", "sfx": "whoosh",
         "narration": "Shai went from 31.1 a game last season to 32.0 so far. Still cooking.",
         "visual": {"type": "season_bars", "camera": "none", "chart": {
             "source_id": "P1", "stat": "PPG", "highlight": ["2026–27"], "title": "SHAI: POINTS PER GAME",
             "subtitle": f"2026–27 through {THRU}"}},
         "claims": [c("SGA 31.1 PPG in 2025-26, 32.0 PPG in 2026-27", "P1", "X1", "X2")]},
        {"section": "build", "sfx": "whoosh",
         "narration": "Luka? 33.5 last season. 35.8 so far. That's video-game numbers.",
         "visual": {"type": "season_bars", "camera": "none", "chart": {
             "source_id": "P2", "stat": "PPG", "highlight": ["2026–27"], "title": "LUKA: POINTS PER GAME",
             "subtitle": f"2026–27 through {THRU}"}},
         "claims": [c("Luka 33.5 PPG in 2025-26, 35.8 PPG in 2026-27", "P2", "X3", "X4")]},
        {"section": "build", "sfx": "riser",
         "narration": "That's 2.3 more points every night. No cap, he's HIM.",
         "visual": {"type": "stickman", "camera": "none", "kicker": "Up from 33.5 last season", "text": "+2.3 PPG",
                    "chart": {"player": "Luka Dončić", "action": "three", "team": "Lakers"}},
         "claims": [c("Luka's PPG is up 2.3 (35.8 vs 33.5)", "P2")]},
        {"section": "build", "sfx": "scratch",
         "narration": "But here's the twist: Shai's assists dropped from 6.6 to 4.9. He's hunting buckets.",
         "visual": {"type": "season_bars", "camera": "none", "chart": {
             "source_id": "P1", "stat": "APG", "highlight": ["2026–27"], "title": "SHAI: ASSISTS PER GAME",
             "subtitle": f"2026–27 through {THRU}"}},
         "claims": [c("SGA 6.6 APG in 2025-26, 4.9 APG in 2026-27", "P1", "X1", "X2")]},
        {"section": "question", "sfx": "pop",
         "narration": "So who leveled up more? Luka or Shai? Pick one.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Pick one",
                    "text": "LUKA OR SHAI?", "chart": {"players": BOTH}},
         "claims": []},
    ],
    "engagement_question": "Luka or Shai: who leveled up more?", "trending_sound_fit": False,
}

FORMAT = "career_stats"
PLAYERS = BOTH
META = {
    "title": "Luka & Shai Are BOTH Scoring More Than Last Season 📈🏀",
    "description": ("Luka Dončić is up from 33.5 to 35.8 PPG, and Shai Gilgeous-Alexander from 31.1 to 32.0 "
                    "(while his assists fell from 6.6 to 4.9). Luka or Shai: who leveled up more? 👇\n\n"
                    f"Stats: NBA.com, StatMuse and ESPN, 2026-27 through {THRU}.\n\n"
                    "#NBA #Luka #SGA #Thunder #Shorts"),
    "tags": ["Luka Doncic", "Shai Gilgeous-Alexander", "Los Angeles Lakers", "Oklahoma City Thunder", "NBA",
             "NBA stats", "SGA", "Luka"],
}
