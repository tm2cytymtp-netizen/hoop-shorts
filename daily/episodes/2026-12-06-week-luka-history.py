"""SUNDAY Dec 6, 2026: Week in numbers (Nov 30 - Dec 6). Luka's history-making 45-point triple-double,
Wemby's 34 & 11, and the league leaders.

Sources fetched Dec 6, 2026:
- AP via ABC News (Dec 3, 2026): Doncic 45 pts, 12 reb, 11 ast, 5 stl, Lakers beat Pelicans 129-123 (Wed Dec 2,
  New Orleans); "first player in NBA history to have more than one career game" with 45/10/10/5 (previous: at Utah,
  Dec 18, 2025); seven 3-pointers; 91st career triple-double, seventh in NBA history.
- theScore (Dec 3, 2026): same line, same 129-123 score, same "first player ... more than one career game" claim,
  91 career triple-doubles (7th).
- Statitudes NBA Game Notes (Dec 2, 2026): Doncic 45/12/11/5 stl, 7-16 3PT; Wembanyama 34 pts 11 reb vs TOR, W 120-109.
- CBS Sports gametracker (Dec 2, 2026, TOR@SA): Wembanyama 34 points and 11 rebounds, Harper 31, Spurs 120-109.
- Field Level Media (Dec 2, 2026): Wembanyama 34 & 11, Harper career-high-tying 31, Spurs 120-109.
- Basketball-Reference 2026-27 leaders (copy revised 05:02 UTC Dec 5): PPG Doncic 36.3, Wembanyama 31.4;
  BPG Wembanyama 3.7 (1st).
- CBS Sports stat leaders (copy from 07:49 UTC Dec 6): PPG Doncic 36.3, Wembanyama 31.4; BPG Wembanyama 3.73 (1st).
Giannis is not used (B-Ref 28.4 vs CBS 28.5 disagree).
"""

THRU = "Dec 5, 2026"


def S(sid, url, title, excerpts):
    return {"id": sid, "url": url, "cited": True, "tier": 2, "title": title, "player_stats": None, "excerpts": excerpts}


SRC = [
    S("A1", "https://abcnews.com/Sports/wireStory/luka-doncic-achieves-nba-45-point-triple-double-138634989",
      "AP via ABC News: Luka Doncic achieves an NBA first with his 45-point triple-double (Dec 3, 2026)",
      ["45 points, 12 rebounds, 11 assists and five steals", "Lakers beat the Pelicans 129-123, Wednesday, Dec. 2, 2026",
       "first player in NBA history to have more than one career game in which he had at least 45 points, "
       "10 rebounds, 10 assists and five steals", "made seven 3-pointers",
       "91st triple-double of his career, seventh in NBA history"]),
    S("T1", "https://thescore.com/nba/news/3674301",
      "theScore: Luka posts season's 1st 40-point triple-double in Lakers' win (Dec 3, 2026)",
      ["45 points, 12 rebounds, 11 assists and five steals", "seven 3-pointers", "Lakers 129, Pelicans 123",
       "first player in NBA history with more than one career game of at least 45 points, 10 rebounds, "
       "10 assists and five steals", "91 career triple-doubles, seventh in NBA history"]),
    S("N1", "https://www.statitudes.com/p/nba-game-notes-dec-2-2026", "Statitudes: NBA Game Notes (Dec 2, 2026)",
      ["Luka Doncic LAL vs NOP W 129-123: 45 PTS, 12 REB, 11 AST, 5 STL, 7-16 3PT",
       "Victor Wembanyama SAS vs TOR W 120-109: 34 PTS, 11 REB"]),
    S("C2", "https://www.cbssports.com/nba/gametracker/NBA_20261202_TOR%40SA/",
      "CBS Sports: Victor Wembanyama, Dylan Harper rally Spurs past Raptors (Dec 2, 2026)",
      ["Victor Wembanyama had 34 points and 11 rebounds", "Dylan Harper added 31 points", "Spurs 120, Raptors 109"]),
    S("F1", "https://fieldlevelmedia.com/nba/victor-wembanyama-dylan-harper-combine-for-65-points-as-spurs-top-raptors/",
      "Field Level Media: Wembanyama, Harper combine for 65 points as Spurs top Raptors (Dec 2, 2026)",
      ["Victor Wembanyama racked up 34 points and 11 rebounds", "career-high-tying 31 points", "120-109"]),
    S("BR", "https://www.basketball-reference.com/leagues/NBA_2027_leaders.html",
      "Basketball-Reference: 2026-27 NBA leaders (checked 2026-12-06; copy revised 05:02 UTC Dec 5)",
      ["Points per game: 1. Luka Doncic 36.3, 3. Victor Wembanyama 31.4",
       "Blocks per game: 1. Victor Wembanyama 3.7"]),
    S("CB", "https://www.cbssports.com/nba/stats/regular/",
      "CBS Sports: NBA player stat leaders 2026-27 (checked 2026-12-06)",
      ["PPG: Luka Doncic LAL 36.3; Victor Wembanyama SA 31.4", "BPG: Victor Wembanyama SA 3.73 (1st)"]),
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


SCRIPT = {
    "title": "Luka did something nobody has ever done twice", "logline": "The week in numbers.",
    "format": "week", "mood": "hype", "narrated": True, "pronunciations": {},
    "look": {"team": "LA Lakers", "watermark": "77"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        {"section": "hook", "sfx": "boom",
         "narration": "Nobody in NBA history had ever done this twice. Then Luka did it again this week.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Week in numbers",
                    "text": "NOBODY DID THIS TWICE", "chart": {"players": ["Luka Dončić", "Victor Wembanyama"]}},
         "claims": [c("Doncic became the first player in NBA history with more than one career game of 45+ points, "
                      "10+ rebounds, 10+ assists and 5+ steals", "A1", "T1")]},
        {"section": "build", "sfx": "riser",
         "narration": "Wednesday in New Orleans: 45 points, 12 rebounds, 11 assists and five steals. He's cooking.",
         "visual": {"type": "stickman", "camera": "none", "kicker": "Lakers vs Pelicans, Dec 2", "text": "45 · 12 · 11",
                    "chart": {"player": "Luka Dončić", "action": "three", "team": "LA Lakers"}},
         "claims": [c("Doncic had 45 points, 12 rebounds, 11 assists and five steals vs the Pelicans on Dec 2",
                      "A1", "T1", "N1")]},
        {"section": "build", "sfx": "whoosh",
         "narration": "Seven threes, and a 129 to 123 win. Ankles? Gone.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Lakers 129, Pelicans 123",
                    "text": "7 THREES", "chart": {"players": ["Luka Dončić"]}},
         "claims": [c("Doncic made seven 3-pointers; Lakers won 129-123", "A1", "T1", "N1")]},
        {"section": "build", "sfx": "whoosh",
         "narration": "That's triple-double number 91 of his career. Seventh in NBA history.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Career triple-doubles",
                    "text": "91 · 7TH ALL-TIME", "chart": {"players": ["Luka Dončić"]}},
         "claims": [c("It was Doncic's 91st career triple-double, seventh in NBA history", "A1", "T1")]},
        {"section": "build", "sfx": "riser",
         "narration": "Same night, Wemby dropped 34 and 11 on Toronto. Absolute menace.",
         "visual": {"type": "stickman", "camera": "none", "kicker": "Spurs vs Raptors, Dec 2", "text": "34 & 11",
                    "chart": {"player": "Victor Wembanyama", "action": "dunk", "team": "San Antonio"}},
         "claims": [c("Wembanyama had 34 points and 11 rebounds as the Spurs beat the Raptors 120-109 on Dec 2",
                      "C2", "F1", "N1")]},
        {"section": "build", "sfx": "whoosh",
         "narration": "And he leads the whole league at 3.7 blocks a game. Built different.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": f"Blocks per game · through {THRU}",
                    "text": "3.7 BPG · #1", "chart": {"players": ["Victor Wembanyama"]}},
         "claims": [c("Wembanyama leads the NBA in blocks per game at 3.7", "BR", "CB")]},
        {"section": "build", "sfx": "whoosh",
         "narration": "Scoring race so far: Luka 36.3 a game, Wemby 31.4. That's video-game numbers.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": f"Points per game · through {THRU}",
                    "text": "LUKA 36.3 · WEMBY 31.4",
                    "chart": {"players": ["Luka Dončić", "Victor Wembanyama"]}},
         "claims": [c("Doncic averages 36.3 PPG (1st); Wembanyama 31.4 PPG", "BR", "CB")]},
        {"section": "question", "sfx": "pop",
         "narration": "So who owned the week? Luka or Wemby? Pick one.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Pick one",
                    "text": "LUKA OR WEMBY?", "chart": {"players": ["Luka Dončić", "Victor Wembanyama"]}},
         "claims": []},
    ],
    "engagement_question": "Luka or Wemby?", "trending_sound_fit": False,
}

FORMAT = "week"
PLAYERS = ["Luka Dončić", "Victor Wembanyama"]
META = {
    "title": "Luka Did Something NOBODY Has Ever Done Twice 🤯🏀",
    "description": ("Week in numbers: Luka Dončić put up 45 points, 12 rebounds, 11 assists and 5 steals vs the "
                    "Pelicans, the first player ever with two such games. Wemby dropped 34 & 11 on Toronto and leads "
                    "the NBA in blocks. Who owned the week: Luka or Wemby? 👇\n\n"
                    f"Stats: Basketball-Reference (cross-checked with CBS Sports and AP), through {THRU}.\n\n"
                    "#NBA #LukaDoncic #Wembanyama #Lakers #Shorts"),
    "tags": ["Luka Doncic", "Victor Wembanyama", "Lakers", "Spurs", "triple-double", "NBA", "NBA stats",
             "week in numbers"],
}
