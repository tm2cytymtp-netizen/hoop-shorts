"""THURSDAY Dec 10, 2026 (prepared episode, replaces that day's format; moved from Dec 9 by the owner): "Can the Kings beat a dying ant?"

Owner request Dec 8 (inspired by FOOTY LEAKED's "Can Man United Win Against a Dying Ant?"). 3D comedy: a dying ant
on its back vs faceless, generic Kings players (no real players shown); the ant wins 2-0.
The Dec 10 run MUST re-fetch the Kings' record (KINGS_W / KINGS_L) from the B-Ref standings page in the task
prompt; the narration and on-screen record update automatically. If the Kings are no longer last in the West,
change the "dead last in the West" line to their actual rank. The drought fact is historical (16 seasons, 2007-2022).
"""
KINGS_W, KINGS_L = 2, 19          # Basketball-Reference standings, fetched Dec 7-8, 2026
WEST_RANK = 15                    # 15 = last in the West
REC = f"{KINGS_W}–{KINGS_L}"
RANK_LINE = "dead last in the West" if WEST_RANK == 15 else f"{WEST_RANK}th in the West"

SRC = [
    {"id": "S1", "url": "https://www.basketball-reference.com/leagues/NBA_2027_standings.html", "cited": True, "tier": 2,
     "title": f"Basketball-Reference 2026-27 standings: Sacramento Kings {KINGS_W}-{KINGS_L}, {WEST_RANK}th in the West",
     "excerpts": [f"Sacramento Kings {KINGS_W}-{KINGS_L}", f"Sacramento Kings rank {WEST_RANK} in the Western Conference"]},
    {"id": "D1", "url": "https://global.espn.com/nba/story/_/id/43937452/what-longest-nba-postseason-droughts-history",
     "cited": True, "tier": 1, "title": "ESPN: longest postseason droughts in NBA history",
     "excerpts": ["Sacramento Kings: 16 (2007-2022)",
                  "it remains the longest playoff drought in NBA history"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


SCRIPT = {
    "title": "Can the Kings beat a dying ant?", "logline": "Science experiment. It did not go well.",
    "format": "hypothetical", "mood": "funny", "narrated": True, "pronunciations": {},
    "look": {"team": "Kings", "watermark": "🐜"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        {"section": "hook", "sfx": "boom",
         "narration": "Can the Sacramento Kings beat a dying ant? We had to find out.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Science experiment",
                    "text": "CAN THE KINGS BEAT A DYING ANT?", "chart": {}},
         "claims": []},
        {"section": "setup", "sfx": "whoosh",
         "narration": f"The Kings are {KINGS_W} and {KINGS_L}, {RANK_LINE}. Their opponent? An ant. A dying one. On life support.",
         "visual": {"type": "ant3d", "camera": "none", "chart": {"beat": "intro", "record": REC}},
         "claims": [c(f"Sacramento Kings 2026-27 record {KINGS_W}-{KINGS_L}, rank {WEST_RANK} in the West", "S1")]},
        {"section": "play", "sfx": "whoosh",
         "narration": "Kings ball. Wide-open dunk. Clank. The ant, with its last breath, flicks it full court. Bucket. No cap.",
         "visual": {"type": "ant3d", "camera": "none", "chart": {"beat": "play", "record": REC}},
         "claims": []},
        {"section": "final", "sfx": "whoosh",
         "narration": "Kings airball at the buzzer. Final score: ant two, Kings zero. It wasn't even close.",
         "visual": {"type": "ant3d", "camera": "none", "chart": {"beat": "final", "record": REC}},
         "claims": []},
        {"section": "fact", "sfx": "pop",
         "narration": "And honestly? Not shocking. Sixteen straight seasons without the playoffs. Longest drought in NBA history.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "No playoffs · 2007–2022 · NBA record",
                    "text": "16 STRAIGHT SEASONS", "chart": {}},
         "claims": [c("The Kings missed the playoffs 16 straight seasons (2007-2022), the longest drought in NBA history", "D1")]},
        {"section": "question", "sfx": "pop",
         "narration": "Who should the ant play next? Drop a team.",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "The ant is 1–0",
                    "text": "WHO SHOULD THE ANT PLAY NEXT?", "chart": {}},
         "claims": []},
    ],
    "engagement_question": "Who should the ant play next?", "trending_sound_fit": False,
}

FORMAT = "hypothetical"
PLAYERS = []
META = {
    "title": "Can the Kings Beat a Dying Ant? 🐜🏀",
    "description": (f"Science experiment: the {REC} Sacramento Kings vs a dying ant. It did not go well for Sacramento. "
                    "(Animated parody, generic players.) Plus: the longest playoff drought in NBA history, 16 seasons "
                    "(2007-2022). Who should the ant play next? 👇\n\n"
                    "Stats: Basketball-Reference, ESPN.\n\n#NBA #Kings #SacramentoKings #NBAMemes #Shorts"),
    "tags": ["Sacramento Kings", "Kings", "NBA memes", "funny NBA", "dying ant", "NBA", "NBA stats"],
}
