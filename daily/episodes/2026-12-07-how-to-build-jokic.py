"""HOW TO BUILD <current star>: Nikola Jokić (star_build series, Dec 7, 2026).

Same template as hof/01-kobe-bryant.py, but each part is backed by THIS SEASON's numbers (2026-27, through Dec 6).
Sources checked Dec 7, 2026:
  * Basketball-Reference player page (revised 07-Dec-2026 04:38 UTC): 21 G, 24.3 PPG, 11.2 RPG, 9.0 APG; 3x MVP
    (2020-21, 2021-22, 2023-24). Wikipedia agrees on 3 MVPs.
  * CBS Sports + ESPN game logs (through Dec 2, 20 G): 481 PTS, 223 REB, 178 AST. Adding Dec 6 (30/13/10):
    511/21 = 24.3, 236/21 = 11.2, 188/21 = 9.0 -> matches B-Ref.
  * AP (via ABC News and TSN): 30 pts, 13 reb, 10 ast vs Kings, 115-102, Dec 6; 204th career triple-double,
    five behind Russell Westbrook for most in NBA history. Gazette also gives 30/13/10 and 204th.
"""
from app.providers import wiki_stats

BREF = "https://www.basketball-reference.com/players/j/jokicni01.html"
THRU = "Dec 6, 2026"


def P(sid, name, url, team, rows, career=None, title=None):
    st = {"player": name, "team": team,
          "rows": [{"season": s, "team": team, **stats, "champion": False, "led_league": {}} for s, stats in rows],
          "career": career, "url": url, "revid": None, "permalink": url}
    src = wiki_stats.as_source(st, sid, "2026-12-07")
    src["title"] = title or f"{name} (checked 2026-12-07)"
    return src


SRC = [
    P("P1", "Nikola Jokić", BREF, "Nuggets", [("2026-27", {"G": 21, "PPG": 24.3, "RPG": 11.2, "APG": 9.0})],
      career={"MVP": 3},
      title="Nikola Jokić — Basketball-Reference (revised Dec 7, 2026): 2026-27 so far 21 G, 24.3 PPG, 11.2 RPG, "
            "9.0 APG; 3x MVP (2020-21, 2021-22, 2023-24)"),
    {"id": "G1", "url": "https://abcnews.com/Sports/wireStory/nikola-jokic-30-point-triple-double-lead-nuggets-138714541",
     "cited": True, "tier": 1,
     "title": "AP via ABC News: Jokic 30-point triple-double leads Nuggets past Kings 115-102 (Dec 6, 2026)",
     "excerpts": ["Nikola Jokic had 30 points, 13 rebounds and 10 assists",
                  "the 204th of his career, which is five behind Russell Westbrook for most in NBA history"]},
    {"id": "G2", "url": "https://www.tsn.ca/nba/article/jokic-has-a-30-point-triple-double-to-lead-nuggets-past-kings/",
     "cited": True, "tier": 1, "title": "TSN (AP): Jokic 30-13-10, Nuggets 115, Kings 102; 204th career triple-double",
     "excerpts": ["Nikola Jokic had 30 points, 13 rebounds and 10 assists to lead the Denver Nuggets over Sacramento, 115-102.",
                  "the 204th of his career, which is five behind Russell Westbrook for most in NBA history"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


JOKIC = "Nikola Jokić"


def step(n, part, label, stat, done, action, narration, claims, sfx="whoosh"):
    return {"section": "build", "sfx": sfx, "narration": narration,
            "visual": {"type": "stickman", "camera": "none", "kicker": "", "text": "",
                       "chart": {"player": JOKIC, "team": "Nuggets", "action": action,
                                 "build": {"step": n, "total": 4, "part": part, "label": label, "stat": stat,
                                           "installed": done}}},
            "claims": claims}


SCRIPT = {
    "title": "How to build Nikola Jokić", "logline": "Current superstar, assembled piece by piece.",
    "format": "star_build", "mood": "hype", "narrated": True,
    "pronunciations": {"Jokić": "/jˈoʊkɪtʃ/", "Jokic": "/jˈoʊkɪtʃ/"},
    "look": {"team": "Nuggets", "watermark": "15"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        {"section": "hook", "sfx": "boom",
         "narration": "This is how you build Nikola Jokić. Piece by piece.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "How to build a superstar",
                    "text": "HOW TO BUILD NIKOLA JOKIĆ", "chart": {"players": [JOKIC]}},
         "claims": []},
        step(1, "arms", "The passing", "9.0 assists per game · 2026-27", [], "crossover",
             "Step one: the passing. Nine assists a game this season. No cap, he sees everything.",
             [c("Nikola Jokić is averaging 9.0 assists per game in 2026-27 through Dec 6", "P1")]),
        step(2, "torso", "The rebounding", "11.2 rebounds per game · 2026-27", ["arms"], "dunk",
             "Step two: the rebounding. 11.2 boards a game. Every miss is his.",
             [c("Nikola Jokić is averaging 11.2 rebounds per game in 2026-27 through Dec 6", "P1")]),
        step(3, "legs", "The scoring", "24.3 points per game · 2026-27", ["arms", "torso"], "shoot",
             "Step three: the scoring. 24.3 points a game so far. He's cooking.",
             [c("Nikola Jokić is averaging 24.3 points per game in 2026-27 through Dec 6", "P1")]),
        step(4, "head", "The triple-double brain", "204 career triple-doubles · 3x MVP",
             ["arms", "torso", "legs"], "celebrate",
             "And the last piece: the triple-double brain. 30, 13 and 10 last night against the Kings. "
             "That's number 204, five behind Westbrook for the most ever. Three MVPs. Built different.",
             [c("Nikola Jokić had 30 points, 13 rebounds and 10 assists vs the Kings on Dec 6, 2026", "G1", "G2"),
              c("It was his 204th career triple-double, five behind Russell Westbrook for most in NBA history",
                "G1", "G2"),
              c("Nikola Jokić has won 3 MVP awards", "P1")],
             sfx="riser"),
        {"section": "question", "sfx": "pop",
         "narration": "Build complete. Does Jokić pass Westbrook this season? Yes or no?",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "204 and counting · Westbrook is 5 ahead",
                    "text": "PASSES WESTBROOK THIS SEASON?", "chart": {"players": [JOKIC]}},
         "claims": []},
    ],
    "engagement_question": "Does Jokić pass Westbrook this season? Yes or no?", "trending_sound_fit": False,
}

FORMAT = "star_build"
PLAYERS = [JOKIC]
META = {
    "title": "How to Build Nikola Jokić 🃏🛠️",
    "description": ("How to build a superstar: Nikola Jokić, piece by piece. The passing (9.0 APG), the rebounding "
                    "(11.2 RPG), the scoring (24.3 PPG) and the triple-double brain: 30-13-10 vs the Kings for "
                    "triple-double No. 204, five behind Russell Westbrook for the most ever. Does Jokić pass "
                    "Westbrook this season? Yes or no? 👇\n\n"
                    f"Stats: Basketball-Reference, through {THRU}; AP.\n\n#NBA #NikolaJokic #Nuggets #Shorts"),
    "tags": ["Nikola Jokic", "Jokic", "Nuggets", "triple-double", "Russell Westbrook", "NBA", "NBA stats"],
}
