"""SATURDAY Dec 5, 2026: Top-5 ranking. The NBA's top 5 scorers so far in 2026-27 (min. 15 games).

Sources fetched Dec 5, 2026:
- Basketball-Reference 2026-27 per-game page (meta-revised 04:53 04-Dec-2026 UTC): Doncic LAL 20 G 36.3;
  Edwards MIN 4 G 33.3; Gilgeous-Alexander OKC 21 G 32.0; Wembanyama SAS 21 G 31.0; Antetokounmpo MIA 20 G 28.5;
  Curry GSW 10 G 27.8; Barnes TOR 15 G 27.5; Murray DEN 19 G 26.6.
- CBS Sports 2026-27 stat leaders (copy from 05:47 UTC Dec 5): PPG top 5 = Doncic 36.3, SGA 32.0, Wembanyama 31.0,
  Antetokounmpo 28.5, Barnes 27.5 (identical values).
- BettingPros 2026-27 scoring (copy from 03:18 UTC Dec 5): same eight rows, same games and PPG as B-Ref.
Edwards (4 G) and Curry (10 G) fall under the 15-game minimum used here; the video says "min. 15 games".
Values were identical across all three sources up to late Dec 4, so they are labelled "through Dec 3".
"""
from app.providers import wiki_stats

THRU = "Dec 3, 2026"
PG = "https://www.basketball-reference.com/leagues/NBA_2027_per_game.html"


def P(sid, name, team, ppg, g, title):
    career = {"Season PPG": ppg, "Games": g}
    st = {"player": name, "team": team,
          "rows": [{"season": "2026–27", "team": team, "PPG": ppg, "G": g, "champion": False, "led_league": {}}],
          "career": career, "url": PG, "revid": None, "permalink": PG}
    src = wiki_stats.as_source(st, sid, "2026-12-05")
    src["title"] = title
    return src


SRC = [
    P("P1", "Luka Dončić", "LA Lakers", 36.3, 20,
      f"Luka Dončić: Basketball-Reference per-game, 36.3 PPG in 20 games, 1st, through {THRU}; CBS & BettingPros agree"),
    P("P2", "Shai Gilgeous-Alexander", "Oklahoma City", 32.0, 21,
      f"Shai Gilgeous-Alexander: Basketball-Reference per-game, 32.0 PPG in 21 games, through {THRU}; CBS & BettingPros agree"),
    P("P3", "Victor Wembanyama", "San Antonio", 31.0, 21,
      f"Victor Wembanyama: Basketball-Reference per-game, 31.0 PPG in 21 games, through {THRU}; CBS & BettingPros agree"),
    P("P4", "Giannis Antetokounmpo", "Miami", 28.5, 20,
      f"Giannis Antetokounmpo: Basketball-Reference per-game, 28.5 PPG in 20 games, through {THRU}; CBS & BettingPros agree"),
    P("P5", "Scottie Barnes", "Toronto", 27.5, 15,
      f"Scottie Barnes: Basketball-Reference per-game, 27.5 PPG in 15 games, through {THRU}; CBS & BettingPros agree"),
    {"id": "C1", "url": "https://www.cbssports.com/nba/stats/regular/", "cited": True, "tier": 2,
     "title": "CBS Sports: NBA Player Stat Leaders 2026-27, points per game (checked 2026-12-05)", "player_stats": None,
     "excerpts": ["Luka Doncic LAL 36.3", "Shai Gilgeous-Alexander OKC 32.0", "Victor Wembanyama SA 31.0",
                  "Giannis Antetokounmpo MIA 28.5", "Scottie Barnes TOR 27.5"]},
    {"id": "B1", "url": "https://www.bettingpros.com/nba/stats/scoring/?sort=points_per_game", "cited": True, "tier": 2,
     "title": "BettingPros: NBA scoring 2026-27, points per game (checked 2026-12-05)", "player_stats": None,
     "excerpts": ["Luka Doncic LAL 20 GP 36.3", "Anthony Edwards MIN 4 GP 33.3", "Shai Gilgeous-Alexander OKC 21 GP 32.0",
                  "Victor Wembanyama SAS 21 GP 31.0", "Giannis Antetokounmpo MIA 20 GP 28.5",
                  "Stephen Curry GSW 10 GP 27.8", "Scottie Barnes TOR 15 GP 27.5"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


TOP5 = ["P1", "P2", "P3", "P4", "P5"]
SCRIPT = {
    "title": "The NBA's top 5 scorers right now", "logline": "Luka is cooking. Who's next?",
    "format": "top5", "mood": "hype", "narrated": True, "pronunciations": {},
    "look": {"team": "LA Lakers", "watermark": "77"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        {"section": "hook", "sfx": "boom",
         "narration": "One guy is scoring more than anybody in the league. And it's not even close to number two.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "2026-27 so far",
                    "text": "WHO'S THE NBA'S #1 SCORER?",
                    "chart": {"players": ["Luka Dončić", "Shai Gilgeous-Alexander", "Victor Wembanyama"]}},
         "claims": [c("Doncic leads the NBA in points per game; next among 15+ games is Gilgeous-Alexander at 32.0",
                      "P1", "P2", "C1", "B1")]},
        {"section": "build", "sfx": "whoosh",
         "narration": "Number five: Scottie Barnes, 27.5 a game. Number four: Giannis in Miami, 28.5.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "#5 27.5 · #4 28.5 PPG",
                    "text": "BARNES · GIANNIS",
                    "chart": {"players": ["Scottie Barnes", "Giannis Antetokounmpo"]}},
         "claims": [c("Barnes 27.5 PPG (5th, min. 15 games); Antetokounmpo 28.5 PPG (4th)", "P4", "P5", "C1", "B1")]},
        {"section": "build", "sfx": "whoosh",
         "narration": "Number three: Wemby at 31 a night. Number two: Shai, 32 flat. He's HIM.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "#3 31.0 · #2 32.0 PPG",
                    "text": "WEMBY · SHAI",
                    "chart": {"players": ["Victor Wembanyama", "Shai Gilgeous-Alexander"]}},
         "claims": [c("Wembanyama 31.0 PPG (3rd); Gilgeous-Alexander 32.0 PPG (2nd)", "P2", "P3", "C1", "B1")]},
        {"section": "build", "sfx": "riser",
         "narration": "And number one, absolute menace: Luka Dončić, 36.3 points a game.",
         "visual": {"type": "stickman", "camera": "none", "kicker": "#1 · 2026-27 so far", "text": "36.3 PPG",
                    "chart": {"player": "Luka Dončić", "action": "three", "team": "LA Lakers"}},
         "claims": [c("Doncic 36.3 PPG, 1st in the NBA", "P1", "C1", "B1")]},
        {"section": "build", "sfx": "whoosh",
         "narration": ("Here's the whole top five, side by side: Luka, Shai, Wemby, Giannis and Barnes. "
                       "Luka is cooking, no cap. That's video-game numbers."),
         "visual": {"type": "head_to_head", "camera": "none", "chart": {
             "source_ids": TOP5, "stat": "Season PPG", "title": "TOP 5 SCORERS",
             "subtitle": f"Points per game · min. 15 games · through {THRU}"}},
         "claims": [c("Top 5 PPG (min. 15 games): Doncic 36.3, Gilgeous-Alexander 32.0, Wembanyama 31.0, "
                      "Antetokounmpo 28.5, Barnes 27.5", "P1", "P2", "P3", "P4", "P5", "C1", "B1")]},
        {"section": "question", "sfx": "pop",
         "narration": "So who wins the scoring title? Luka, Shai or Wemby? Pick one.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Pick one",
                    "text": "LUKA, SHAI OR WEMBY?",
                    "chart": {"players": ["Luka Dončić", "Shai Gilgeous-Alexander", "Victor Wembanyama"]}},
         "claims": []},
    ],
    "engagement_question": "Luka, Shai or Wemby?", "trending_sound_fit": False,
}

FORMAT = "top5"
PLAYERS = ["Luka Dončić", "Shai Gilgeous-Alexander", "Victor Wembanyama", "Giannis Antetokounmpo", "Scottie Barnes"]
META = {
    "title": "The NBA's Top 5 Scorers Right Now 🔥🏀",
    "description": ("Luka Dončić leads the NBA at 36.3 points per game, ahead of Shai Gilgeous-Alexander (32.0), "
                    "Victor Wembanyama (31.0), Giannis Antetokounmpo (28.5) and Scottie Barnes (27.5), min. 15 games. "
                    "Who wins the scoring title: Luka, Shai or Wemby? 👇\n\n"
                    f"Stats: Basketball-Reference (cross-checked with CBS Sports), through {THRU}.\n\n"
                    "#NBA #LukaDoncic #SGA #Wembanyama #Shorts"),
    "tags": ["Luka Doncic", "Shai Gilgeous-Alexander", "Victor Wembanyama", "Giannis Antetokounmpo", "Scottie Barnes",
             "NBA", "NBA stats", "scoring leaders", "top 5"],
}
