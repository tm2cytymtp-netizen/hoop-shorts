"""FRIDAY Dec 4, 2026: storyline/milestone. Klay Thompson passed Ray Allen for 3rd all-time in career 3-pointers
(Heat vs Wizards, Thu Dec 3, 2026).

Sources fetched Dec 4, 2026:
- ESPN (Dec 3, 2026, 9:05 PM ET): Thompson "entered Thursday with 2,972 3-pointers", trailing Curry (4,291),
  Harden (3,442) and Allen (2,973); his second three of the game moved him past Allen.
- AP via NBC 6 South Florida (Dec 3, 2026): "Thompson's second made 3 on Thursday gave him 2,974 for his career,
  one more than Allen"; Curry (4,291) and Harden (3,442) are the only players ahead.
- AP via ABC7 San Francisco (Dec 4, 2026): same 2,974 line; Thompson passes Allen for 3rd.
- Yahoo Sports (Dec 4, 2026): Thompson entered Thursday at Kaseya Center one 3-pointer shy of Allen (2,973);
  passed him vs the Wizards.
Klay's final career total after the game is NOT used: the summaries disagree on how many threes he made that night.
Curry/Harden totals are stated as "entering Thursday" (ESPN) to stay exact.
"""

THRU = "Dec 3, 2026"

SRC = [
    {"id": "E1", "url": "https://www.espn.com/nba/story/_/id/50678964/klay-thompson-3-pointer-list-ray-allen",
     "cited": True, "tier": 2, "title": "ESPN: Klay Thompson passes Ray Allen, No. 3 all time (Dec 3, 2026)",
     "player_stats": None,
     "excerpts": ["Thompson entered Thursday with 2,972 3-pointers",
                  "trailing Curry (4,291), Harden (3,442) and Allen (2,973)",
                  "His second 3-pointer of the game moved him past Allen into third all-time"]},
    {"id": "A1", "url": "https://www.nbcmiami.com/news/sports/miami-heat/klay-thompson-ray-allen-career-3-pointers/3895980/",
     "cited": True, "tier": 2, "title": "AP via NBC 6 South Florida: Thompson passes Allen for 3rd on 3-pointers list (Dec 3, 2026)",
     "player_stats": None,
     "excerpts": ["Thompson's second made 3 on Thursday gave him 2,974 for his career, one more than Allen",
                  "Only Stephen Curry (4,291) and James Harden (3,442) have more",
                  "Miami Heat vs. Washington Wizards, Kaseya Center, Dec 3, 2026"]},
    {"id": "A2", "url": "https://abc7news.com/story/forever-splash-brother-klay-thompson-passes-ray-allen-3rd-nbas-career-3-pointers-list/20118025/",
     "cited": True, "tier": 2, "title": "AP via ABC7 San Francisco: 'Forever Splash Brother' Klay Thompson passes Ray Allen for 3rd (Dec 4, 2026)",
     "player_stats": None,
     "excerpts": ["gave him 2,974 for his career, one more than Allen", "Curry 4,291", "Harden 3,442"]},
    {"id": "Y1", "url": "https://sports.yahoo.com/nba/breaking-news/article/klay-thompson-passes-ray-allen-sits-in-third-on-nbas-all-time-3-pointers-list-in-game-vs-wizards-021123832.html",
     "cited": True, "tier": 2, "title": "Yahoo Sports: Klay Thompson passes Ray Allen, sits third all-time, vs Wizards (Dec 4, 2026)",
     "player_stats": None,
     "excerpts": ["entered Thursday's contest at the Kaseya Center just a single 3-pointer shy of Allen",
                  "Allen racked up 2,973 made 3-pointers during his 18 seasons in the league"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


SCRIPT = {
    "title": "Klay just passed Ray Allen", "logline": "Third all-time. Only Steph and Harden left.",
    "format": "storyline", "mood": "hype", "narrated": True, "pronunciations": {},
    "look": {"team": "Miami", "watermark": "11"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        {"section": "hook", "sfx": "boom",
         "narration": "Steph's Splash Brother just passed a legend. Ray Allen is no longer top three.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "All-time threes",
                    "text": "KLAY PASSES RAY", "chart": {"players": ["Klay Thompson", "Stephen Curry"]}},
         "claims": [c("Thompson passed Ray Allen for third all-time in career 3-pointers", "E1", "A1", "A2", "Y1")]},
        {"section": "build", "sfx": "whoosh",
         "narration": "Klay walked into Thursday's game against the Wizards with 2,972 career threes. Ray had 2,973.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Entering Thursday",
                    "text": "KLAY 2,972 · RAY 2,973", "chart": {"players": ["Klay Thompson", "Ray Allen"]}},
         "claims": [c("Thompson entered Thursday vs the Wizards with 2,972; Allen has 2,973", "E1", "Y1")]},
        {"section": "build", "sfx": "riser",
         "narration": "His second splash of the night did it. Third all-time, no cap.",
         "visual": {"type": "stickman", "camera": "none", "kicker": "Heat vs Wizards, Dec 3", "text": "PAST RAY ALLEN",
                    "chart": {"player": "Klay Thompson", "action": "three", "team": "Miami"}},
         "claims": [c("His second 3-pointer of the game moved him past Allen into third", "E1", "A1", "A2")]},
        {"section": "build", "sfx": "whoosh",
         "narration": "Now only two guys are ahead: James Harden at 3,442, and Steph at 4,291.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Entering Thursday",
                    "text": "STEPH 4,291 · HARDEN 3,442", "chart": {"players": ["Stephen Curry", "James Harden"]}},
         "claims": [c("Only Curry (4,291) and Harden (3,442) have more", "E1", "A1", "A2")]},
        {"section": "build", "sfx": "pop",
         "narration": "The Splash Brothers are first and third all-time. That's video-game numbers.",
         "visual": {"type": "stickman", "camera": "none", "kicker": "Career threes", "text": "3RD ALL-TIME",
                    "chart": {"player": "Klay Thompson", "action": "celebrate", "team": "Miami"}},
         "claims": [c("Curry is first and Thompson third on the career 3-pointers list", "E1", "A1")]},
        {"section": "question", "sfx": "pop",
         "narration": "So can Klay ever catch Harden for second? Yes or no?",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Yes or no?",
                    "text": "CAN KLAY CATCH HARDEN?", "chart": {"players": ["Klay Thompson", "James Harden"]}},
         "claims": []},
    ],
    "engagement_question": "Can Klay catch Harden? Yes or no?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = ["Klay Thompson", "Ray Allen", "Stephen Curry", "James Harden"]
META = {
    "title": "Klay Thompson Just Passed Ray Allen 🎯🏀",
    "description": ("Klay Thompson entered Thursday vs the Wizards with 2,972 career threes, one behind Ray Allen's "
                    "2,973, and his second three of the night moved him to third all-time. Only James Harden (3,442) "
                    "and Steph Curry (4,291) are ahead. Can Klay catch Harden? Yes or no? 👇\n\n"
                    f"Stats: ESPN and AP, through {THRU}.\n\n"
                    "#NBA #KlayThompson #RayAllen #MiamiHeat #Shorts"),
    "tags": ["Klay Thompson", "Ray Allen", "Stephen Curry", "James Harden", "Miami Heat", "NBA", "NBA history",
             "three pointers", "Splash Brothers"],
}
