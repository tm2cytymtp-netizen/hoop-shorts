"""HOW TO BUILD A HALL OF FAMER #2: Michael Jordan (every-other-day series, made Dec 14, 2026).

Copied from hof/01-kobe-bryant.py. Jordan is retired, so career numbers are final.
Verified Dec 14, 2026 (Basketball-Reference player page not fetchable from search results):
NBA.com legend profile (30.1 PPG, the NBA's highest career average; 10 scoring titles, an NBA record; 5x MVP;
6x champion; 6x Finals MVP; 14x All-Star; 9x All-Defensive First Team; DPOY; Hall of Fame 2009);
StatsCrew (1,072 G, 32,292 PTS, 30.1 PPG; 9x All-Defensive First Team; DPOY; Hall of Fame 2009);
RealGM (32,292 PTS, 30.1 PPG; 6x champ, 6x Finals MVP, 5x MVP, 1x DPOY, 9x All-Defensive 1st, 14x All-Star; #23);
IBTimes (30.1 PPG all-time leader; record 10 scoring titles; 1988 Defensive Player of the Year; 6 Finals MVPs);
SI (Heat retired his No. 23 in April 2003).
"""
from app.providers import wiki_stats

NBA = "https://www.nba.com/history/legends/profiles/michael-jordan"


def P(sid, name, url, team, rows, career=None, title=None):
    st = {"player": name, "team": team,
          "rows": [{"season": s, "team": team, **stats, "champion": False, "led_league": {}} for s, stats in rows],
          "career": career, "url": url, "revid": None, "permalink": url}
    src = wiki_stats.as_source(st, sid, "2026-12-14")
    src["title"] = title or f"{name} (checked 2026-12-14)"
    return src


SRC = [
    P("P1", "Michael Jordan", "https://www.statscrew.com/basketball/stats/p-jordami01", "Bulls",
      [("career", {"G": 1072, "PTS": 32292, "PPG": 30.1})],
      career={"Career PTS": 32292, "Career PPG": 30.1, "All-Defensive 1st": 9, "DPOY": 1, "MVP": 5,
              "Hall of Fame": 2009},
      title="Michael Jordan — StatsCrew + RealGM (checked 2026-12-14): 1,072 games, 32,292 career points, 30.1 PPG, "
            "9x All-Defensive First Team, Defensive Player of the Year, 5x MVP, Hall of Fame 2009"),
    {"id": "G1", "url": NBA, "cited": True, "tier": 1,
     "title": "NBA.com: Michael Jordan legend profile (checked 2026-12-14)",
     "excerpts": ["Retired with the NBA's highest scoring average of 30.1ppg",
                  "Ten scoring titles — an NBA record and seven consecutive matching Wilt Chamberlain",
                  "Five-time NBA MVP", "Six-time NBA Finals MVP", "Six-time NBA champion", "14-time NBA All-Star",
                  "Nine time NBA All-Defensive First Team", "Defensive Player of the Year",
                  "In 2009, Jordan was immortalized in the Naismith Memorial Basketball Hall of Fame"]},
    {"id": "G2", "url": "https://www.ibtimes.com/michael-jordan-stats-5-nba-records-held-chicago-bulls-great-2961393",
     "cited": True, "tier": 2, "title": "IBTimes: Michael Jordan stats, 5 NBA records (checked 2026-12-14)",
     "excerpts": ["Jordan is the all-time leader with 30.1 points per game over his regular-season career.",
                  "He holds the records with 10 scoring titles.",
                  "He was the 1988 Defensive Player of the Year.",
                  "Jordan and the Bulls went 6-0 in the NBA Finals.",
                  "winning the award six times in eight years."]},
    {"id": "G3", "url": "https://basketball.realgm.com/player/wd/Summary/1192", "cited": True, "tier": 2,
     "title": "RealGM: Michael Jordan summary (checked 2026-12-14)",
     "excerpts": ["Career regular season: 32,292 points, 30.1 points per game",
                  "#23 retired by CHI, retired by MIA",
                  "6x NBA Champion, 6x Finals MVP, 5x MVP, 1x Defensive Player of the Year, "
                  "9x All-NBA Defensive First Team, 14x All-Star, Hall of Famer"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


MJ = "Michael Jordan"


def step(n, part, label, stat, done, action, narration, claims, sfx="whoosh"):
    return {"section": "build", "sfx": sfx, "narration": narration,
            "visual": {"type": "stickman", "camera": "none", "kicker": "", "text": "",
                       "chart": {"player": MJ, "team": "Bulls", "action": action, "number": "23",
                                 "skin": "#4a2c1e", "dynamic": True,
                                 "build": {"step": n, "total": 4, "part": part, "label": label, "stat": stat,
                                           "installed": done}}},
            "claims": claims}


SCRIPT = {
    "title": "How to build Michael Jordan", "logline": "Hall of Famer, assembled piece by piece.",
    "format": "hof_build", "mood": "hype", "narrated": True, "pronunciations": {},
    "look": {"team": "Bulls", "watermark": "23"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        {"section": "hook", "sfx": "boom",
         "narration": "This is how you build Michael Jordan. Piece by piece.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "How to build a Hall of Famer",
                    "text": "HOW TO BUILD MICHAEL JORDAN", "chart": {"players": [MJ], "title_from": 0.25}},
         "claims": []},
        step(1, "arms", "The fadeaway", "30.1 PPG · highest career average ever", [], "fadeaway",
             "Step one: the fadeaway. Thirty point one a game for his career... the highest average ever. No cap.",
             [c("Michael Jordan averaged 30.1 points per game for his career, the NBA's highest career scoring average",
                "G1", "G2", "P1")]),
        step(2, "torso", "The defense", "1988 DPOY · 9x All-Defensive 1st Team", ["arms"], "block",
             "Step two: the defense. Defensive Player of the Year, and nine All-Defensive first teams. Absolute menace.",
             [c("Michael Jordan won Defensive Player of the Year (1988) and made 9 All-Defensive First Teams",
                "G1", "G2", "G3")]),
        step(3, "legs", "The bucket getter", "10 scoring titles · 32,292 points", ["arms", "torso"], "dunk",
             "Step three: the bucket getter. Ten scoring titles, an NBA record. 32,292 points.",
             [c("Michael Jordan won 10 scoring titles, an NBA record", "G1", "G2"),
              c("Michael Jordan scored 32,292 career regular-season points", "P1", "G3")]),
        step(4, "head", "The killer instinct", "6 rings · 6x Finals MVP · 5x MVP", ["arms", "torso", "legs"],
             "celebrate",
             "And the last piece: the killer instinct. Six rings, six Finals MVPs, five MVPs. He's him.",
             [c("Michael Jordan won 6 NBA titles, 6 Finals MVPs and 5 MVPs", "G1", "G3")],
             sfx="riser"),
        {"section": "question", "sfx": "pop",
         "narration": "Build complete. Who do we build next? Drop a name.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Build complete · Hall of Fame 2009",
                    "text": "WHO DO WE BUILD NEXT?", "chart": {"players": [MJ]}},
         "claims": [c("Michael Jordan was inducted into the Hall of Fame in 2009", "G1", "P1")]},
    ],
    "engagement_question": "Who do we build next?", "trending_sound_fit": False,
}

FORMAT = "hof_build"
PLAYERS = [MJ]
META = {
    "title": "How to Build Michael Jordan 🐐🛠️",
    "description": ("How to build a Hall of Famer, part 2: Michael Jordan, piece by piece. The fadeaway (30.1 PPG, "
                    "the highest career average ever), the defense (Defensive Player of the Year, 9x All-Defensive "
                    "First Team), the bucket getter (a record 10 scoring titles, 32,292 points) and the killer "
                    "instinct (6 rings, 6 Finals MVPs, 5 MVPs). Who do we build next? 👇\n\n"
                    "Stats: NBA.com, StatsCrew, RealGM, IBTimes (checked Dec 14, 2026).\n\n"
                    "#NBA #MichaelJordan #Bulls #HallOfFame #Shorts"),
    "tags": ["Michael Jordan", "Bulls", "Hall of Fame", "GOAT", "NBA", "NBA history", "NBA stats"],
}
