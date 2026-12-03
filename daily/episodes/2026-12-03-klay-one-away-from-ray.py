"""THURSDAY Dec 3, 2026 — history debate: Klay Thompson is ONE three from tying Ray Allen for 3rd all-time.

Sources fetched Dec 3, 2026:
- Basketball-Reference active career 3PM leaders (site updated Thu Dec 3, 6:56 AM): Curry 4,291, Harden 3,442,
  Thompson 2,972, Lillard 2,860.
- StatMuse "most 3 pointers all-time" (checked Dec 3): Curry 4,291, Harden 3,442, Ray Allen 2,973, Lillard 2,860
  (its Klay row, 2,965, was stale; B-Ref, NBA.com and Yahoo all agree on 2,972).
- NBA.com (Dec 2, 2026): Thompson (Miami Heat) one 3-pointer from tying Ray Allen's 2,973; his next is his 2,973rd.
- Yahoo Sports (Dec 3, 2026): Thompson one shot from tying Allen for third all-time.
"""

THRU = "Dec 2, 2026"
BREF = "https://www.basketball-reference.com/leaders/fg3_active.html"

LEAD = [(1, "Stephen Curry", "Active", 4291, "Golden State"),
        (2, "James Harden", "Active", 3442, ""),
        (3, "Ray Allen", "Retired", 2973, ""),
        (4, "Klay Thompson", "Active", 2972, "Miami"),
        (5, "Damian Lillard", "Active", 2860, "")]

SRC = [
    {"id": "L1", "url": "https://www.statmuse.com/nba/ask/most-3-pointers-all-time", "cited": True, "tier": 2,
     "title": f"Career 3-pointers made, regular season: StatMuse all-time + Basketball-Reference active leaders (through {THRU})",
     "leaders": [{"rank": r, "player": p, "season": s, "value": v, "team": t} for r, p, s, v, t in LEAD],
     "excerpts": [f"{r}. {p} {v}" for r, p, s, v, t in LEAD]},
    {"id": "B1", "url": BREF, "cited": True, "tier": 2,
     "title": "Basketball-Reference: active leaders, career 3-pt field goals (updated Dec 3, 2026)", "player_stats": None,
     "excerpts": ["1. Stephen Curry 4,291", "2. James Harden 3,442", "3. Klay Thompson 2,972", "4. Damian Lillard 2,860"]},
    {"id": "N1", "url": "https://www.nba.com/news/klay-thompson-nearing-ray-allen-on-all-time-3-pointers-list",
     "cited": True, "tier": 2, "title": "NBA.com: Klay Thompson nearing Ray Allen on all-time 3-pointers list (Dec 2, 2026)",
     "player_stats": None,
     "excerpts": ["Thompson's next 3-pointer will be his 2,973rd, tying Ray Allen for third all-time",
                  "Only Stephen Curry and James Harden are ahead"]},
    {"id": "Y1", "url": "https://sports.yahoo.com/nba/articles/klay-thompson-one-shot-tying-130500498.html",
     "cited": True, "tier": 2, "title": "Yahoo Sports: Klay Thompson one shot from tying Ray Allen for third all-time (Dec 3, 2026)",
     "player_stats": None, "excerpts": ["Thompson is one 3-pointer from tying Allen (2,973) for third all-time"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


SPLASH = ["Klay Thompson", "Stephen Curry"]
SCRIPT = {
    "title": "Klay is ONE three away from Ray Allen", "logline": "One shot from history.",
    "format": "all_time_rank", "mood": "hype", "narrated": True, "pronunciations": {},
    "look": {"team": "Miami", "watermark": "11"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        {"section": "hook", "sfx": "boom",
         "narration": "Steph's Splash Brother is ONE shot away from NBA history.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "All-time threes",
                    "text": "ONE SHOT FROM HISTORY", "chart": {"players": SPLASH}},
         "claims": [c("Thompson is one 3-pointer from tying Ray Allen for third all-time", "N1", "Y1", "B1", "L1")]},
        {"section": "build", "sfx": "whoosh",
         "narration": "Klay Thompson has 2,972 career threes. Ray Allen has 2,973.",
         "visual": {"type": "all_time_rank", "camera": "none", "chart": {
             "source_id": "L1", "top": 5, "decimals": 0, "highlight": {"player": "Klay Thompson", "season": "Active"},
             "title": "MOST THREES EVER", "subtitle": "Career 3-pointers made, regular season",
             "note": f"Through {THRU}"}},
         "claims": [c("Thompson 2,972 career 3PM; Ray Allen 2,973", "B1", "L1", "N1", "Y1")]},
        {"section": "build", "sfx": "riser",
         "narration": "One more splash ties him for third all-time. Two, and he's passing a legend. Different breed.",
         "visual": {"type": "stickman", "camera": "none", "kicker": "Needs 1 to tie, 2 to pass", "text": "2,972 THREES",
                    "chart": {"player": "Klay Thompson", "action": "three", "team": "Miami"}},
         "claims": [c("One more three ties Allen at 2,973; two passes him", "B1", "L1", "N1")]},
        {"section": "build", "sfx": "whoosh",
         "narration": "Only two guys would be ahead of him: James Harden at 3,442, and Steph at 4,291.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Career threes",
                    "text": "STEPH 4,291 · HARDEN 3,442", "chart": {"players": ["Stephen Curry", "James Harden"]}},
         "claims": [c("Curry 4,291 and Harden 3,442 are the only players ahead", "B1", "L1", "N1")]},
        {"section": "build", "sfx": "pop",
         "narration": "That's 849 more than Harden. Steph is HIM, no cap.",
         "visual": {"type": "stickman", "camera": "none", "kicker": "Career leader", "text": "4,291 THREES",
                    "chart": {"player": "Stephen Curry", "action": "celebrate", "team": "Golden State"}},
         "claims": [c("Curry leads Harden by 849 (4,291 - 3,442)", "B1", "L1")]},
        {"section": "question", "sfx": "pop",
         "narration": "So who's the better shooter: Klay or Ray? Pick one.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Pick one",
                    "text": "KLAY OR RAY?", "chart": {"players": ["Klay Thompson", "Ray Allen"]}},
         "claims": []},
    ],
    "engagement_question": "Klay or Ray?", "trending_sound_fit": False,
}

FORMAT = "all_time_rank"
PLAYERS = ["Klay Thompson", "Ray Allen", "Stephen Curry", "James Harden"]
META = {
    "title": "Klay Is ONE Three Away From Ray Allen 🎯🏀",
    "description": ("Klay Thompson has 2,972 career threes, one behind Ray Allen's 2,973 for third all-time. Only "
                    "James Harden (3,442) and Steph Curry (4,291) are ahead. Klay or Ray: who's the better shooter? 👇\n\n"
                    f"Stats: Basketball-Reference and StatMuse, through {THRU}.\n\n"
                    "#NBA #KlayThompson #RayAllen #StephCurry #Shorts"),
    "tags": ["Klay Thompson", "Ray Allen", "Stephen Curry", "James Harden", "Miami Heat", "NBA", "NBA history",
             "three pointers", "Splash Brothers"],
}
