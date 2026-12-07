"""HOW TO BUILD A HALL OF FAMER #1: Kobe Bryant (every-other-day series, made Dec 7, 2026).

A blueprint mannequin gets built piece by piece; each part snaps on with a real stat, then gets "tested" with a
stickman move. Kobe is retired, so career numbers are final; re-check them anyway before posting.
Sources checked Dec 7, 2026: Basketball-Reference player page (career totals, awards); NBA.com + AP (81 vs Toronto,
Jan 22, 2006); AP/NPR (Bam Adebayo's 83, Mar 10, 2026, which made Kobe's 81 the third-most ever).
"""
from app.providers import wiki_stats

BREF = "https://www.basketball-reference.com/players/b/bryanko01.html"


def P(sid, name, url, team, rows, career=None, title=None):
    st = {"player": name, "team": team,
          "rows": [{"season": s, "team": team, **stats, "champion": False, "led_league": {}} for s, stats in rows],
          "career": career, "url": url, "revid": None, "permalink": url}
    src = wiki_stats.as_source(st, sid, "2026-12-07")
    src["title"] = title or f"{name} (checked 2026-12-07)"
    return src


SRC = [
    P("P1", "Kobe Bryant", BREF, "Lakers", [("career", {"PTS": 33643, "PPG": 25.0})],
      career={"Career PTS": 33643, "All-Defensive": 12, "All-Defensive 1st": 9, "Titles": 5, "Finals MVP": 2,
              "All-Star": 18},
      title="Kobe Bryant — Basketball-Reference: 33,643 career points (25.0 PPG), 12x All-Defensive (9 first team), "
            "5x NBA champ, 2x Finals MVP (2009, 2010), 2007-08 MVP, 18x All-Star, Hall of Fame 2020"),
    {"id": "G1", "url": "https://www.nba.com/history/top-moments/2006-kobe-bryant-81-points", "cited": True, "tier": 1,
     "title": "NBA.com: Kobe Bryant 81 points vs Toronto, Jan. 22, 2006",
     "excerpts": ["On Jan. 22, 2006, Kobe Bryant delivered an epic showing against the Raptors, torching them for 81 points."]},
    {"id": "G2", "url": "https://www.npr.org/2026/03/11/g-s1-113255/bam-heats-adebayo-scores-83-points-2nd-only-to-wilt-chamberlain-in-nba-history",
     "cited": True, "tier": 1, "title": "AP/NPR: Adebayo 83 points (Mar 10, 2026), 2nd only to Wilt Chamberlain's 100",
     "excerpts": ["Bam Adebayo scores 83 points, 2nd only to Wilt Chamberlain in NBA history"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


KOBE = "Kobe Bryant"


def step(n, part, label, stat, done, action, narration, claims, sfx="whoosh"):
    return {"section": "build", "sfx": sfx, "narration": narration,
            "visual": {"type": "stickman", "camera": "none", "kicker": "", "text": "",
                       "chart": {"player": KOBE, "team": "Lakers", "action": action,
                                 "build": {"step": n, "total": 4, "part": part, "label": label, "stat": stat,
                                           "installed": done}}},
            "claims": claims}


SCRIPT = {
    "title": "How to build Kobe Bryant", "logline": "Hall of Famer, assembled piece by piece.",
    "format": "hof_build", "mood": "hype", "narrated": True, "pronunciations": {},
    "look": {"team": "Lakers", "watermark": "24"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        {"section": "hook", "sfx": "boom",
         "narration": "This is how you build Kobe Bryant. Piece by piece.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "How to build a Hall of Famer",
                    "text": "HOW TO BUILD KOBE BRYANT", "chart": {"players": [KOBE]}},
         "claims": []},
        step(1, "arms", "The fadeaway", "33,643 career points", [], "fadeaway",
             "Step one: the fadeaway. Straight up unguardable. It got him 33,643 points.",
             [c("Kobe Bryant scored 33,643 career regular-season points", "P1")]),
        step(2, "torso", "The defense", "12x All-Defensive · 9 First Team", ["arms"], "block",
             "Step two: the defense. Twelve All-Defensive teams. He'd lock you up too.",
             [c("Kobe Bryant made 12 All-Defensive teams, 9 first team", "P1")]),
        step(3, "legs", "The killer instinct", "81 points vs Toronto · Jan 22, 2006", ["arms", "torso"], "dunk",
             "Step three: the killer instinct. 81 on the Raptors. Only Wilt and Bam ever scored more.",
             [c("Kobe Bryant scored 81 points vs Toronto on Jan 22, 2006", "G1"),
              c("Only Wilt Chamberlain (100) and Bam Adebayo (83) have scored more in a game", "G2")]),
        step(4, "head", "Mamba Mentality", "5 rings · 2x Finals MVP · 18x All-Star", ["arms", "torso", "legs"],
             "celebrate",
             "And the last piece: Mamba Mentality. Five rings, eighteen All-Star games, Hall of Fame. Built different.",
             [c("Kobe Bryant: 5 NBA titles, 2 Finals MVPs, 18 All-Star selections, Hall of Fame 2020", "P1")],
             sfx="riser"),
        {"section": "question", "sfx": "pop",
         "narration": "Build complete. Who do we build next? Drop a name.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Build complete · Hall of Fame 2020",
                    "text": "WHO DO WE BUILD NEXT?", "chart": {"players": [KOBE]}},
         "claims": []},
    ],
    "engagement_question": "Who do we build next?", "trending_sound_fit": False,
}

FORMAT = "hof_build"
PLAYERS = [KOBE]
META = {
    "title": "How to Build Kobe Bryant 🐍🛠️",
    "description": ("How to build a Hall of Famer, part 1: Kobe Bryant, piece by piece. The fadeaway (33,643 career "
                    "points), the defense (12x All-Defensive), the killer instinct (81 vs Toronto) and Mamba "
                    "Mentality (5 rings, 18x All-Star). Who do we build next? 👇\n\n"
                    "Stats: Basketball-Reference, NBA.com, AP.\n\n#NBA #KobeBryant #Lakers #HallOfFame #Shorts"),
    "tags": ["Kobe Bryant", "Lakers", "Hall of Fame", "Mamba Mentality", "NBA", "NBA history", "NBA stats"],
}
