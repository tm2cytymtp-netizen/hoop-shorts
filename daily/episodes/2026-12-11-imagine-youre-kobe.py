"""FRIDAY Dec 11, 2026 (prepared Dec 10): "Imagine you're Kobe Bryant", same blocky toy-town life-story style as the
Kawhi video (owner: "the life of kobe for tomorrow with the same style as the kawhi video").
Everything here is historical and was verified Dec 10, 2026 (see SRC), so no number needs refreshing; still re-open
the B-Ref page before posting. Longer special: MAX_SECONDS = 90.
TONE: the last story scene (his death) is calm and respectful: third person, no slang, no sound effects, empty
court at sunset. Keep it that way.
RE-VERIFIED Dec 11, 2026 (scheduled run), every claim fetched today, second sources in brackets:
born/draft (StatsCrew B-Ref mirror, Britannica, NBA.com Lakers alumni "only 17"), Rieti (NBC News), three-peat
(NBA.com) + youngest with 3 rings (ESPN 2002, Wikipedia achievements list), 81 vs TOR Jan 22 2006 (NBA.com, CBS),
only Wilt 100 + Bam 83 higher (NBA.com, CBS), 2009/2010 Finals MVP (NBA.com Lakers), 60 + "Mamba out" (ABC7),
two numbers retired (NBA.com, Wikipedia), Oscar (ESPN, Britannica), Jan 26 2020 crash (PBS/AP, NPR, Britannica).
"""
MAX_SECONDS = 90
KOBE = "Kobe Bryant"
SKIN = "#7a4a2e"

SRC = [
    {"id": "P1", "url": "https://www.basketball-reference.com/players/b/bryanko01.html", "cited": True, "tier": 2,
     "title": "Basketball-Reference: Kobe Bryant",
     "excerpts": ["Born: August 23, 1978 in Philadelphia, Pennsylvania", "Draft: Charlotte Hornets, 1st round (13th pick, 13th overall), 1996 NBA Draft",
                  "5x NBA Champ", "2x Finals MVP", "33,643 points"]},
    {"id": "I1", "url": "https://www.nbcnews.com/news/world/view-kobe-bryant-his-childhood-home-italy-n1123716", "cited": True, "tier": 1,
     "title": "NBC News: A view of Kobe Bryant from his childhood home in Italy",
     "excerpts": ["When Joe \"Jellybean\" Bryant moved to the Italian town of Rieti in 1984 to play in the country's basketball league, he brought with him his wife, Pam, and their 6-year-old, Kobe.",
                  "Aged 6, Kobe would often jump off the balcony of his parents' house, cross a busy road and run to a church playground, where he would spend hours throwing a ball in the basket"]},
    {"id": "D1", "url": "https://www.espn.com/nba/story/_/id/14511340/vlade-divac-says-trading-kobe-bryant-was-no-brainer", "cited": True, "tier": 1,
     "title": "ESPN: Vlade Divac on the Kobe trade",
     "excerpts": ["That deal sent the then-17-year-old Bryant from the Charlotte Hornets, who had drafted him out of high school with the 13th overall pick in 1996, to the Los Angeles Lakers."]},
    {"id": "T1", "url": "https://www.nba.com/news/history-top-moments-lakers-complete-5th-three-peat-in-nba-history", "cited": True, "tier": 1,
     "title": "NBA.com: Lakers complete three-peat (2000-02)",
     "excerpts": ["three or more consecutive championships before the Lakers in 2000-02."]},
    {"id": "T2", "url": "https://www.espn.com/nba/playoffs2002/columns/bembry_jerry/1394263.html", "cited": True, "tier": 1,
     "title": "ESPN (2002): O'Neal, Jackson make history in Lakers' threepeat",
     "excerpts": ["At 23 and still maturing as a player, Bryant is the youngest player to win three NBA championships."]},
    {"id": "G1", "url": "https://www.nba.com/history/top-moments/2006-kobe-bryant-81-points", "cited": True, "tier": 1,
     "title": "NBA.com: Kobe's 81-point game",
     "excerpts": ["On Jan. 22, 2006, Kobe Bryant delivered an epic showing against the Raptors, torching them for 81 points."]},
    {"id": "G2", "url": "https://abc7.com/post/miami-heats-bam-adebayo-scores-83-points-2nd-wilt-chamberlain-nba-history/18702586/", "cited": True, "tier": 1,
     "title": "ABC7: Bam Adebayo scores 83",
     "excerpts": ["Adebayo scored 83 points", "second to only Wilt Chamberlain in the NBA record books"]},
    {"id": "B2", "url": "https://www.nba.com/lakers//history/back-to-back-champions", "cited": True, "tier": 1,
     "title": "NBA.com/Lakers: back-to-back champions 2009, 2010",
     "excerpts": ["2010 Finals MVP Kobe Bryant", "2009 Finals MVP Kobe Bryant"]},
    {"id": "F1", "url": "https://abc7.com/post/kobe-calls-it-a-career-you-cant-write-something-better-than-this/1290357/", "cited": True, "tier": 1,
     "title": "ABC7/ESPN: Kobe calls it a career (April 13, 2016)",
     "excerpts": ["pouring in a season-high 60 points", "\"What can I say? Mamba out,\" Bryant said with a smile in closing."]},
    {"id": "J1", "url": "https://www.nba.com/article/2017/12/18/nba-players-two-numbers-retired", "cited": True, "tier": 1,
     "title": "NBA.com: Kobe's two numbers retired (Dec 18, 2017)",
     "excerpts": ["the first in NBA history to have two numbers retired by the same team."]},
    {"id": "O1", "url": "https://www.espn.com/nba/story/_/id/22648342", "cited": True, "tier": 1,
     "title": "ESPN: Kobe wins an Oscar for Dear Basketball (2018)",
     "excerpts": ["brought home the golden statue for his contributions to the animated short \"Dear Basketball,\" based on a poem he wrote in 2015 announcing his impending retirement from basketball."]},
    {"id": "R1", "url": "https://www.pbs.org/newshour/nation/retired-nba-star-kobe-bryant-dies-in-helicopter-crash", "cited": True, "tier": 1,
     "title": "PBS NewsHour/AP: Kobe Bryant dies in helicopter crash (Jan 26, 2020)",
     "excerpts": ["NBA legend Kobe Bryant, his 13-year-old daughter and seven others were killed in a helicopter crash", "his sudden death at age 41"]},
    {"id": "R2", "url": "https://www.npr.org/2020/01/26/799716293/basketball-legend-kobe-bryant-killed-in-helicopter-crash", "cited": True, "tier": 1,
     "title": "NPR: Kobe Bryant and daughter Gianna killed in helicopter crash",
     "excerpts": ["Basketball legend Kobe Bryant and his 13-year-old daughter Gianna were killed in a helicopter crash on Sunday in Calabasas, Calif."]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def blk(section, beat, kicker, text, team, number, narration, claims, sfx="whoosh", extra=None):
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "blocky3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": KOBE, "team": team, "number": number, "skin": SKIN, "extra": extra or {}}},
            "claims": claims}


def card(section, kicker, text, narration, claims, sfx="pop", players=None):
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "hype_text", "camera": "none", "kicker": kicker, "text": text, "chart": {"players": players or []}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Kobe Bryant", "logline": "His whole life, one age at a time.",
    "format": "storyline", "mood": "epic", "narrated": True,
    "look": {"team": "Lakers", "watermark": "KB"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        blk("hook", "hook", "Age 0 → 41", "IMAGINE YOU'RE KOBE", "Lakers", 24,
            "Imagine you're Kobe Bryant. Your whole life, one age at a time.", [], sfx="boom"),
        blk("age0", "born", "Age 0 · Aug 23, 1978", "BORN IN PHILLY", "", None,
            "Age zero. You're born in Philadelphia, August twenty-third, 1978.",
            [c("Kobe Bryant was born August 23, 1978 in Philadelphia", "P1")], sfx="pop", extra={"noPalms": True}),
        blk("italy", "italy", "Age 6 · Rieti, Italy", "CIAO, KOBE", "", None,
            "Age six. Your dad moves the family to Italy to play pro ball. You sneak off to a church playground and shoot for hours.",
            [c("In 1984 Joe Bryant moved the family to Rieti, Italy to play pro basketball, when Kobe was 6", "I1"),
             c("At 6 Kobe would run to a church playground and spend hours shooting", "I1")]),
        blk("draft", "draft", "Age 17 · 1996 draft", "PICK 13 → L.A.", "Lakers", 8,
            "Age seventeen, straight out of high school. Charlotte takes you thirteenth, then ships you to the Lakers. Day one plot twist.",
            [c("Kobe was drafted 13th overall in 1996 by Charlotte out of high school, at 17, and traded to the Lakers", "P1", "D1")],
            extra={"year": "1996", "pick": "PICK 13", "by": "CHARLOTTE", "to": "TO LOS ANGELES", "claw": False}),
        blk("threepeat", "rings", "Ages 21–23 · with Shaq", "", "Lakers", 8,
            "Age twenty-one to twenty-three: three straight titles with Shaq. Youngest player ever with three rings.",
            [c("The Lakers won three straight titles, 2000-2002", "T1"),
             c("At 23 Kobe became the youngest player to win three NBA championships", "T2")], sfx="riser",
            extra={"count": 3, "years": [2000, 2001, 2002]}),
        blk("eighty_one", "score", "Age 27 · Jan 22, 2006", "", "Lakers", 8,
            "Age twenty-seven. Eighty-one points. In one game. Only Wilt and Bam have ever scored more. Absolutely cooking.",
            [c("Kobe scored 81 points vs Toronto on Jan 22, 2006", "G1"),
             c("Only Wilt Chamberlain (100) and Bam Adebayo (83) have scored more in a game", "G2")],
            extra={"sb": ["JAN 22, 2006", "81 PTS"]}),
        blk("b2b", "rings", "Ages 30–31", "", "Lakers", 24,
            "Then two more rings, back to back. Finals MVP both times.",
            [c("Kobe won the 2009 and 2010 titles and was Finals MVP both times", "B2", "P1")], sfx="riser",
            extra={"count": 2, "years": [2009, 2010]}),
        blk("finale", "micdrop", "Age 37 · final game", "60 POINTS", "Lakers", 24,
            "Your last game, age thirty-seven. Sixty points. Then you grab the mic. What can I say? Mamba out.",
            [c("Kobe scored 60 points in his final game (April 13, 2016) and closed his speech with 'What can I say? Mamba out.'", "F1")],
            extra={"sb": ["FINAL GAME", "60 PTS"], "pop": "MAMBA OUT"}),
        blk("jerseys", "banners", "Age 39 · Dec 18, 2017", "8 AND 24", "Lakers", None,
            "The Lakers retire both your numbers, 8 and 24. First player ever with two retired by one team.",
            [c("Kobe became the first NBA player to have two numbers retired by the same team (8 and 24, Dec 18, 2017)", "J1")],
            sfx="riser", extra={"numbers": [8, 24]}),
        blk("oscar", "oscar", "Age 39 · 2018", "OSCAR WINNER", "Lakers", None,
            "Then you win an Oscar. Yes, an actual Oscar, for Dear Basketball, the film of your goodbye letter to the game.",
            [c("Kobe won an Oscar in 2018 for the animated short Dear Basketball, based on the poem announcing his retirement", "O1")],
            extra={"big": "WINNER", "small": "BEST ANIMATED SHORT"}),
        blk("tribute", "sunset", "January 26, 2020", "FOREVER", "Lakers", None,
            "In January 2020, Kobe died in a helicopter crash at forty-one, along with his daughter Gianna and seven others.",
            [c("Kobe Bryant, 41, his 13-year-old daughter Gianna and seven others were killed in a helicopter crash on Jan 26, 2020", "R1", "R2")],
            sfx="", extra={"numbers": [8, 24]}),
        card("question", "Mamba Mentality", "YOUR FAVORITE KOBE MOMENT?",
             "What's your favorite Kobe moment? Drop it below.", [], sfx="", players=[KOBE]),
    ],
    "engagement_question": "What's your favorite Kobe Bryant moment?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [KOBE]
META = {
    "title": "Imagine You're Kobe Bryant 🐍🏀",
    "description": ("Kobe Bryant's whole life, one age at a time: Philly, a childhood in Italy, drafted at 17, the three-peat "
                    "with Shaq, 81 points, back-to-back Finals MVPs, 60 in his last game, both jerseys retired, an Oscar, and "
                    "the Mamba Mentality that lives on. What's your favorite Kobe moment? 👇\n\n"
                    "Sources: Basketball-Reference, NBA.com, ESPN, ABC7, NBC News, AP/PBS, NPR.\n"
                    "Music: Frédéric Chopin, Nocturne Op. 9 No. 2.\n\n"
                    "#NBA #KobeBryant #Lakers #MambaMentality #Shorts"),
    "tags": ["Kobe Bryant", "Lakers", "Mamba Mentality", "NBA", "NBA history", "Kobe story", "81 points"],
}
