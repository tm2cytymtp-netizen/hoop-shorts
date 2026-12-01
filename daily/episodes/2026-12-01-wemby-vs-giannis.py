"""TUESDAY Dec 1, 2026 — head-to-head: Wemby or Giannis, best big in the NBA right now?

Sources fetched Dec 1, 2026:
- Basketball-Reference 2026-27 leaders page (revised 01-Dec-2026 04:57): PPG #3 Wembanyama 30.9, #4 Antetokounmpo 28.5;
  RPG #1-2 Towns/Sabonis 13.3, #3 Antetokounmpo 13.1, #4 Wembanyama 12.6.
- NBA.com player pages (cross-check): Wembanyama 30.9 PPG / 12.6 RPG; Antetokounmpo (Miami) 28.5 PPG / 13.1 RPG.
"""
from app.providers import wiki_stats

THRU = "Nov 30, 2026"
LEADERS = "https://www.basketball-reference.com/leagues/NBA_2027_leaders.html"


def P(sid, name, url, team, career, title):
    st = {"player": name, "team": team,
          "rows": [{"season": "2026–27", "team": team, "PPG": career["Season PPG"], "RPG": career["Season RPG"],
                    "champion": False, "led_league": {}}],
          "career": career, "url": url, "revid": None, "permalink": url}
    src = wiki_stats.as_source(st, sid, "2026-12-01")
    src["title"] = title
    return src


SRC = [
    P("P1", "Victor Wembanyama", LEADERS, "San Antonio", {"Season PPG": 30.9, "Season RPG": 12.6},
      f"Victor Wembanyama — Basketball-Reference leaders (30.9 PPG, 3rd; 12.6 RPG, 4th) through {THRU}; NBA.com agrees"),
    P("P2", "Giannis Antetokounmpo", LEADERS, "Miami", {"Season PPG": 28.5, "Season RPG": 13.1},
      f"Giannis Antetokounmpo — Basketball-Reference leaders (28.5 PPG, 4th; 13.1 RPG, 3rd) through {THRU}; NBA.com agrees"),
    {"id": "X1", "url": "https://www.nba.com/player/1641705/victor-wembanyama", "cited": True, "tier": 2,
     "title": "NBA.com: Victor Wembanyama season averages (checked 2026-12-01)", "player_stats": None,
     "excerpts": ["30.9 PPG, 12.6 RPG, 3.1 APG"]},
    {"id": "X2", "url": "https://www.nba.com/player/203507/giannis-antetokounmpo", "cited": True, "tier": 2,
     "title": "NBA.com: Giannis Antetokounmpo season averages, Miami Heat (checked 2026-12-01)", "player_stats": None,
     "excerpts": ["28.5 PPG, 13.1 RPG, 5.2 APG"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


BOTH = ["Victor Wembanyama", "Giannis Antetokounmpo"]
SCRIPT = {
    "title": "Wemby or Giannis: best big in the NBA right now?", "logline": "Two monsters, one crown.",
    "format": "head_to_head", "mood": "hype", "narrated": True, "pronunciations": {},
    "look": {"team": "San Antonio", "watermark": "1"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        {"section": "hook", "sfx": "boom",
         "narration": "Two monsters. One crown. Who's the best big man in the NBA right now: Wemby or Giannis?",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "2026-27 so far",
                    "text": "WEMBY OR GIANNIS?", "chart": {"players": BOTH}},
         "claims": []},
        {"section": "build", "sfx": "whoosh",
         "narration": "Scoring first. Wemby is putting up 30.9 a game so far. Giannis? 28.5.",
         "visual": {"type": "head_to_head", "camera": "none", "chart": {
             "source_ids": ["P1", "P2"], "stat": "Season PPG", "title": "WHO SCORES MORE?",
             "subtitle": f"Points per game · through {THRU}"}},
         "claims": [c("Wembanyama 30.9 PPG, Antetokounmpo 28.5 PPG in 2026-27", "P1", "P2", "X1", "X2")]},
        {"section": "build", "sfx": "riser",
         "narration": "That's video-game numbers. No cap. Absolute menace.",
         "visual": {"type": "stickman", "camera": "none", "kicker": "2026-27 so far", "text": "30.9 PPG",
                    "chart": {"player": "Victor Wembanyama", "action": "dunk", "team": "San Antonio"}},
         "claims": [c("Wembanyama 30.9 PPG in 2026-27", "P1", "X1")]},
        {"section": "build", "sfx": "whoosh",
         "narration": "But on the glass, Giannis grabs 13.1 a night to Wemby's 12.6. Built different.",
         "visual": {"type": "head_to_head", "camera": "none", "chart": {
             "source_ids": ["P1", "P2"], "stat": "Season RPG", "title": "WHO OWNS THE GLASS?",
             "subtitle": f"Rebounds per game · through {THRU}"}},
         "claims": [c("Antetokounmpo 13.1 RPG, Wembanyama 12.6 RPG in 2026-27", "P1", "P2", "X1", "X2")]},
        {"section": "build", "sfx": "whoosh",
         "narration": "And here's the crazy part: they're both top four in the whole league in points and in rebounds.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "League ranks, 2026-27",
                    "text": "TOP 4 IN POINTS AND BOARDS", "chart": {"players": BOTH}},
         "claims": [c("PPG ranks: Wembanyama 3rd, Antetokounmpo 4th; RPG ranks: Antetokounmpo 3rd, Wembanyama 4th",
                      "P1", "P2")]},
        {"section": "question", "sfx": "pop",
         "narration": "So who are you taking? Wemby or Giannis? Pick one.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Pick one",
                    "text": "WEMBY OR GIANNIS?", "chart": {"players": BOTH}},
         "claims": []},
    ],
    "engagement_question": "Wemby or Giannis?", "trending_sound_fit": False,
}

FORMAT = "head_to_head"
PLAYERS = BOTH
META = {
    "title": "Wemby or Giannis: Who's the Best Big in the NBA Right Now? 🦍🏀",
    "description": ("Victor Wembanyama (30.9 PPG, 12.6 RPG) vs Giannis Antetokounmpo (28.5 PPG, 13.1 RPG): both are "
                    "top four in the league in points AND rebounds so far this season. Wemby or Giannis? 👇\n\n"
                    f"Stats: Basketball-Reference and NBA.com, through {THRU}.\n\n"
                    "#NBA #Wembanyama #Giannis #Spurs #Shorts"),
    "tags": ["Victor Wembanyama", "Giannis Antetokounmpo", "San Antonio Spurs", "Miami Heat", "NBA", "NBA stats",
             "Wemby", "Giannis"],
}
