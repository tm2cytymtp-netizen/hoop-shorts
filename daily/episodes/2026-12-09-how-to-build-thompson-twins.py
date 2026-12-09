"""WEDNESDAY Dec 9, 2026 (prepared episode, replaces that day's star build): "How to Build the Thompson Twins".
Owner request Dec 8, 2026; owner scheduled it for Dec 9 (the Kings ant video moved to Dec 10).

APPROVED LONGER SPECIAL: up to ~80 s (MAX_SECONDS = 90). This overrides the runbook's 30-55 s rule for prepared
episodes; keep every scene, don't cut sections to shorten it.
The Dec 9 run MUST re-fetch the 2026-27 season numbers (B-Ref player pages thompam01 / thompau01 + StatMuse) and
update P1/P2 rows, THRU, the narration numbers (Amen PPG + FG%; Ausar RPG + APG; the defense line SPG/BPG;
the advanced line TS% + BPM), the scene stat labels, the claims and META description. If a leader flips
(e.g. Amen passes Ausar in assists), rewrite that sentence to match. Combine measurements (2023) are historical:
keep them. Jersey numbers (#1 Amen, #9 Ausar) were verified Dec 9; re-check them too. Voice: the default debate-show host. The 3D body is built to the twins' REAL 2023 NBA Draft Combine
measurements (chart.body: barefoot height, wingspan, weight), not the default mannequin. Shared body first
(they measured identically), then the body splits into two different "brains", then a side-by-side scorecard.

Re-verified Dec 9, 2026 (scheduled run): B-Ref advanced page (revised 09-Dec-2026 05:05 UTC) shows Amen 22 G /
Ausar 21 G (unchanged, no new games), PER 19.1/18.5, TS% .626/.578, WS/48 .176/.174, BPM 2.1/4.4, DBPM 0.0/3.7; B-Ref
per-game page: Amen 16.7/6.7/3.2, .578 FG, 1.0 STL, 0.6 BLK; Ausar 11.1/8.2/5.7, 1.5 STL, 1.1 BLK; NBA.com player pages
agree (Amen 16.7/6.7/3.2 #1; Ausar 11.1/8.2/5.7 #9). StatMuse (Dec 8) agrees on SPG/BPG/FG%/TS%.

Sources checked Dec 8, 2026:
  * 2023 Combine (identical in both): NBADraft.net player pages (Amen: 6'5.75" barefoot, 8'7.5" reach, 214.2 lb,
    7'0" wingspan; Ausar: 6'5.75", 8'8" reach, 218.2 lb, 7'0"); Bleacher Report final scouting report (same height,
    weights 214/218, both 7'0"); FanDuel Research (Ausar 6'5.75", 218.2 lb, 7'0", 8'8").
  * Defense/advanced (Dec 8): B-Ref per-game + Advanced tables (SPG/BPG, TS%, PER, BPM, DBPM, WS/48). StatMuse
    agrees on SPG/BPG (Ausar 1.5/1.1, Amen 1.0/0.6) and TS% (Amen 62.6, Ausar 57.8). PER/BPM/DBPM/WS/48 are
    Basketball-Reference's own metrics, so they are labelled "Basketball-Reference" on screen.
  * 2026-27 so far: Basketball-Reference player pages (revised 08-Dec-2026 04:52 UTC) — Amen 22 G, 16.7 PPG,
    6.7 RPG, 3.2 APG, .578 FG%; Ausar 21 G, 11.1 PPG, 8.2 RPG, 5.7 APG. StatMuse agrees on all of these
    (Amen through Dec 6: 22 GP 16.7/6.7/3.2, 57.8 FG%; Ausar 21 GP 11.1/8.2/5.7).
Photos: Wikimedia Commons, Pikraken, CC BY 4.0 (cached in assets/photos/, faces checked by eye).
"""
from app.providers import wiki_stats

THRU = "Dec 8, 2026"
AMEN, AUSAR = "Amen Thompson", "Ausar Thompson"
MAX_SECONDS = 90



def P(sid, name, url, team, rows, title):
    st = {"player": name, "team": team,
          "rows": [{"season": s, "team": team, **stats, "champion": False, "led_league": {}} for s, stats in rows],
          "career": None, "url": url, "revid": None, "permalink": url}
    src = wiki_stats.as_source(st, sid, "2026-12-09")
    src["title"] = title
    return src


SRC = [
    P("P1", AMEN, "https://www.basketball-reference.com/players/t/thompam01.html", "Rockets",
      [("2026–27", {"G": 22, "PPG": 16.7, "RPG": 6.7, "APG": 3.2, "FG%": 57.8, "SPG": 1.0, "BPG": 0.6,
                    "TS%": 62.6, "PER": 19.1, "BPM": 2.1, "DBPM": 0.0, "WS/48": 0.176})],
      "Amen Thompson — Basketball-Reference (per-game revised Dec 8, advanced revised Dec 9, 2026) + NBA.com: 2026-27 so far 22 G, 16.7 PPG, "
      "6.7 RPG, 3.2 APG, 57.8 FG%, 1.0 SPG, 0.6 BPG, 62.6 TS%; B-Ref advanced: PER 19.1, BPM 2.1, DBPM 0.0, "
      "WS/48 .176"),
    P("P2", AUSAR, "https://www.basketball-reference.com/players/t/thompau01.html", "Pistons",
      [("2026–27", {"G": 21, "PPG": 11.1, "RPG": 8.2, "APG": 5.7, "SPG": 1.5, "BPG": 1.1, "TS%": 57.8,
                    "PER": 18.5, "BPM": 4.4, "DBPM": 3.7, "WS/48": 0.174})],
      "Ausar Thompson — Basketball-Reference (per-game revised Dec 8, advanced revised Dec 9, 2026) + NBA.com: 2026-27 so far 21 G, 11.1 PPG, "
      "8.2 RPG, 5.7 APG, 1.5 SPG, 1.1 BPG, 57.8 TS%; B-Ref advanced: PER 18.5, BPM 4.4, DBPM 3.7, WS/48 .174"),
    {"id": "M1", "url": "https://www.nbadraft.net/?p=1248448", "cited": True, "tier": 2,
     "title": "NBADraft.net: Amen Thompson at the 2023 NBA Draft Combine",
     "excerpts": ["Measured 6′ 5.75” barefoot, 8′ 7.50” standing reach, 214.2 lbs and a 7′ 0.00” wingspan at the "
                  "2023 NBA Draft Combine"]},
    {"id": "M2", "url": "https://www.nbadraft.net/players/ausar-thompson", "cited": True, "tier": 2,
     "title": "NBADraft.net: Ausar Thompson at the 2023 NBA Draft Combine",
     "excerpts": ["Measured 6′ 5.75” barefoot, 8′ 8.00” standing reach, 218.2 lbs and a 7′ 0.00” wingspan at the "
                  "2023 NBA Draft Combine"]},
    {"id": "M3", "url": "https://bleacherreport.com/articles/10079552-brs-final-scouting-report-on-amen-and-ausar-thompson",
     "cited": True, "tier": 2, "title": "Bleacher Report: final scouting report on Amen and Ausar Thompson (2023)",
     "excerpts": ["Height (without shoes) Amen: 6'5.75\" Ausar: 6'5.75\"", "Weight Amen: 214 lbs Ausar: 218 lbs",
                  "Wingspan Amen: 7'0\" Ausar: 7'0\""]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


# real bodies from the 2023 combine (height barefoot, inches; wingspan, inches; weight, lb)
BODY_AMEN = {"height_in": 77.75, "wingspan_in": 84.0, "weight_lb": 214.2}
BODY_AUSAR = {"height_in": 77.75, "wingspan_in": 84.0, "weight_lb": 218.2}
# realistic athlete bodies (default): jersey numbers verified Dec 9, 2026 on StatMuse + ESPN (Amen #1, Ausar #9)
NUMBERS = {AMEN: 1, AUSAR: 9}
SKIN = "#4a2c1e"
PARTS = ["arms", "legs", "torso"]


def step(n, part, label, stat, action, narration, claims, *, player="Thompson Twins", team="", body=BODY_AMEN,
         kicker="", sfx="whoosh", no_photo=True):
    return {"section": "build", "sfx": sfx, "narration": narration,
            "visual": {"type": "stickman", "camera": "none", "kicker": kicker, "text": "",
                       "chart": {"player": player, "team": team, "action": action, "no_photo": no_photo, "dynamic": True,
                                 "model": "athlete", "skin": SKIN, "number": NUMBERS.get(player),
                                 "body": body,
                                 "build": {"step": n, "total": 4, "part": part, "label": label, "stat": stat,
                                           "installed": PARTS[:n - 1] if n <= 3 else PARTS}}},
            "claims": claims}


SCRIPT = {
    "title": "How to build the Thompson twins", "logline": "Same body. Different game.",
    "format": "star_build", "mood": "hype", "narrated": True,
    "pronunciations": {"Ausar": "Oh-sar", "Amen": "Ah-men"},
    "look": {"team": "", "watermark": "TT"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        {"section": "hook", "sfx": "boom",
         "narration": "Two NBA players with the exact same body. Same height, same wingspan, totally different games! "
                      "So how do you build the Thompson twins?",
         "visual": {"type": "stickman", "camera": "none", "kicker": "How to build · special edition",
                    "text": "SAME BODY. NEW GAME?",
                    "chart": {"player": "Thompson Twins", "team": "", "action": "dunk", "no_photo": True, "model": "athlete", "skin": SKIN,
                              "dynamic": True, "title_from": 0.25, "body": BODY_AMEN}},
         "claims": [c("Amen and Ausar Thompson measured the same barefoot height (6'5.75\") and wingspan (7'0\") "
                      "at the 2023 NBA Draft Combine", "M1", "M2", "M3")]},
        step(1, "arms", "The wingspan", "7'0\" wingspan · both twins · 2023 combine", "block",
             "Step one: the arms. At the 2023 combine, both twins measured a seven-foot wingspan. That's a pterodactyl!",
             [c("Amen and Ausar Thompson both measured a 7'0\" wingspan at the 2023 NBA Draft Combine",
                "M1", "M2", "M3")]),
        step(2, "legs", "The frame", "6'5.75\" barefoot · both twins · 2023 combine", "three",
             "Step two: the frame. Six-five and three-quarters, barefoot. Identical, down to the quarter inch!",
             [c("Amen and Ausar Thompson both measured 6'5.75\" barefoot at the 2023 NBA Draft Combine",
                "M1", "M2", "M3")]),
        step(3, "torso", "The core", "Amen 214.2 lb · Ausar 218.2 lb · 2023 combine", "layup",
             "Step three: the core. Amen weighed 214, Ausar 218. Four pounds apart. That's it.",
             [c("At the 2023 combine Amen weighed 214.2 lb and Ausar 218.2 lb", "M1", "M2")], body=BODY_AUSAR),
        step(4, "head", "Amen: the scorer", f"16.7 PPG · 57.8 FG% · 2026–27 so far", "shoot",
             "So the bodies match. But the brains? Different. Amen is the scorer: 16.7 points a game "
             "on 57.8 percent shooting. He's cooking!",
             [c("Amen Thompson is averaging 16.7 points per game on 57.8% shooting in 2026-27 through Dec 8", "P1")],
             player=AMEN, team="Rockets", body=BODY_AMEN, kicker="Houston Rockets", sfx="riser", no_photo=False),
        step(4, "head", "Ausar: the glue guy", f"8.2 RPG · 5.7 APG · 2026–27 so far", "celebrate",
             "And Ausar? The glue guy: 8.2 rebounds and 5.7 assists a night. He does everything!",
             [c("Ausar Thompson is averaging 8.2 rebounds and 5.7 assists per game in 2026-27 through Dec 8", "P2")],
             player=AUSAR, team="Pistons", body=BODY_AUSAR, kicker="Detroit Pistons", sfx="riser", no_photo=False),
        {"section": "build", "sfx": "whoosh",
         "narration": "Side by side, Amen wins the scoring. Ausar wins the boards and the assists.",
         "visual": {"type": "tally", "camera": "none", "chart": {
             "source_ids": ["P1", "P2"], "season": "2026–27", "title": "TWIN vs TWIN",
             "subtitle": f"2026–27 per game · through {THRU}",
             "categories": [{"label": "Points", "stat": "PPG"}, {"label": "Rebounds", "stat": "RPG"},
                            {"label": "Assists", "stat": "APG"}]}},
         "claims": [c("2026-27 per game: Amen 16.7 PPG, 6.7 RPG, 3.2 APG; Ausar 11.1 PPG, 8.2 RPG, 5.7 APG",
                      "P1", "P2")]},
        {"section": "build", "sfx": "boom",
         "narration": "Now defense. This is where it gets serious. Ausar: 1.5 steals and 1.1 blocks a game. "
                      "Amen: 1.0 and 0.6. Not close.",
         "visual": {"type": "tally", "camera": "none", "chart": {
             "source_ids": ["P1", "P2"], "season": "2026–27", "title": "THE DEFENSE",
             "subtitle": "2026–27 so far · Basketball-Reference",
             "categories": [{"label": "Steals", "stat": "SPG"}, {"label": "Blocks", "stat": "BPG"},
                            {"label": "Def. box +/-", "stat": "DBPM"}]}},
         "claims": [c("2026-27 per game: Ausar 1.5 SPG, 1.1 BPG; Amen 1.0 SPG, 0.6 BPG; "
                      "Basketball-Reference DBPM: Ausar 3.7, Amen 0.0", "P1", "P2")]},
        {"section": "build", "sfx": "riser",
         "narration": "The advanced numbers? Amen's true shooting is 62.6 percent. Efficient! "
                      "But by box plus-minus, Ausar grades out at 4.4... Amen at 2.1. Now that's a debate.",
         "visual": {"type": "tally", "camera": "none", "chart": {
             "source_ids": ["P1", "P2"], "season": "2026–27", "title": "THE ADVANCED STATS",
             "subtitle": "2026–27 so far · Basketball-Reference",
             "categories": [{"label": "True shooting %", "stat": "TS%"}, {"label": "PER", "stat": "PER"},
                            {"label": "Box +/-", "stat": "BPM"}, {"label": "Win shares /48", "stat": "WS/48",
                                                                   "decimals": 3}]}},
         "claims": [c("2026-27: Amen 62.6 TS%, Ausar 57.8 TS%; Basketball-Reference PER Amen 19.1, Ausar 18.5; "
                      "BPM Amen 2.1, Ausar 4.4; WS/48 Amen .176, Ausar .174", "P1", "P2")]},
        {"section": "question", "sfx": "pop",
         "narration": "So which twin are you building your team around? Amen... or Ausar?",
         "visual": {"type": "hype_text", "camera": "none", "kicker": "Your pick", "text": "AMEN OR AUSAR?",
                    "chart": {"players": [AMEN, AUSAR]}},
         "claims": []},
    ],
    "engagement_question": "Which twin are you building your team around? Amen or Ausar?",
    "trending_sound_fit": False,
}

FORMAT = "star_build"
PLAYERS = [AMEN, AUSAR]
META = {
    "title": "How to Build the Thompson Twins 🧬🛠️",
    "description": ("Identical twins, identical bodies: both measured 6'5.75\" barefoot with a 7'0\" wingspan at the "
                    "2023 NBA Draft Combine (Amen 214.2 lb, Ausar 218.2 lb). But this season Amen scores (16.7 PPG, "
                    "57.8 FG%, 62.6 TS%) while Ausar does the dirty work (8.2 RPG, 5.7 APG, 1.5 SPG, 1.1 BPG, 4.4 BPM). Which twin are you building your "
                    "team around? Amen or Ausar? 👇\n\n"
                    f"Stats: Basketball-Reference, NBA.com, StatMuse, through {THRU}. Combine: NBADraft.net, Bleacher Report."
                    "\n\n#NBA #AmenThompson #AusarThompson #Rockets #Pistons #Shorts"),
    "tags": ["Amen Thompson", "Ausar Thompson", "Thompson twins", "Rockets", "Pistons", "NBA", "NBA stats",
             "how to build"],
}
