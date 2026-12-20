"""SUNDAY Dec 20, 2026: "Imagine you're Luka Dončić" (written today by the daily run).
Queue: Ben Wallace … Dwyane Wade have no cached photo and Wikimedia answered HTTP 429 today, so per the
FACES IN EVERY VIDEO rule the run took the next queued player whose photo IS cached: Luka Dončić.
Every fact fetched Dec 20, 2026 (B-Ref player page, NBA.com bio, RealGM, EuroLeague, CBS Sports, STA, NBA.com,
KSL/AP, ESPN, Sky Sports, SI, NBC News, Athlon). Only beats whose camera showed the face badge on Dec 19 are used
(hook, born, trophy, micdrop, draft, oscar). Other real players (Trae Young, Anthony Davis) are mentioned only.
"""
MAX_SECONDS = 90
LD = "Luka Dončić"
SKIN = "#e0b896"
HAIR = "#6b4a2e"

SRC = [
    {"id": "BR", "url": "https://aws.basketball-reference.com/players/d/doncilu01.html", "cited": True, "tier": 1,
     "title": "Basketball-Reference: Luka Dončić",
     "excerpts": ["Luka Dončić was born on February 28, 1999.", "Luka Dončić was born in Ljubljana, Slovenia.",
                  "drafted by Atlanta Hawks, 1st round (3rd pick, 3rd overall), 2018 NBA Draft.",
                  "2018-19: 21.2 PTS, ROY-1"]},
    {"id": "NB", "url": "https://www.nba.com/player/1629029/luka-dončić/bio", "cited": True, "tier": 1,
     "title": "NBA.com: Luka Dončić bio",
     "excerpts": ["BIRTHDATE February 28, 1999", "A native of Ljubljana, Slovenia",
                  "He signed a five-year contract with Real Madrid at age 13.",
                  "became the youngest player ever to earn EuroLeague and EuroLeague Final Four MVP honors",
                  "originally selected by Atlanta with the third overall pick in the 2018 NBA Draft",
                  "Kia Rookie of the Year honors in 2018-19", "Los Angeles Lakers | #77 | Forward-Guard"]},
    {"id": "RG", "url": "https://basketball.realgm.com/player/wd/Summary/54148", "cited": True, "tier": 1,
     "title": "RealGM: Luka Doncic", "excerpts": ["Luka Doncic SF #77", "Current Team: Los Angeles Lakers",
                                                 "Born: Feb 28, 1999", "Hometown: Ljubljana, Slovenia",
                                                 "2018 NBA Draft, Round 1, Pick 3, Atlanta Hawks", "ROY"]},
    {"id": "EL", "url": "https://www.euroleaguebasketball.net/euroleague/news/2017-18-turkish-airlines-euroleague-mvp-luka-doncic-real-madrid",
     "cited": True, "tier": 1, "title": "EuroLeague: 2017-18 MVP Luka Doncic",
     "excerpts": ["who turned 19 on the last day of February", "the youngest to become the Turkish Airlines EuroLeague MVP",
                  "which he left to join Real Madrid as a 13-year-old"]},
    {"id": "CB", "url": "https://www.cbssports.com/nba/news/nba-draft-prospect-luka-doncic-wins-euroleague-title-final-four-mvp-and-euroleague-mvp-for-real-madrid",
     "cited": True, "tier": 1, "title": "CBS Sports: Doncic wins EuroLeague title, Final Four MVP and EuroLeague MVP",
     "excerpts": ["Real Madrid became the champions of EuroLeague on Sunday with an 85-80 victory over Fenerbahce.",
                  "became the youngest player in EuroLeague history to be named EuroLeague Final Four MVP",
                  "Doncic was already named the youngest player to ever win EuroLeague MVP.", "The 19-year-old"]},
    {"id": "ST", "url": "https://english.sta.si/2516012/doncic-becomes-youngest-ever-euroleague-mvp", "cited": True, "tier": 2,
     "title": "STA: Dončić becomes youngest ever EuroLeague MVP", "excerpts": ["youngest ever EuroLeague MVP", "turned 19 in February"]},
    {"id": "SI", "url": "https://www.si.com/nba/2018/06/21/luka-doncic-trae-young-trade-hawks-mavericks-draft", "cited": True, "tier": 1,
     "title": "SI (June 21, 2018): Hawks pick Doncic, trade him to Mavericks for Trae Young",
     "excerpts": ["Atlanta selected Real Madrid guard Luka Doncic with the No. 3 pick, but immediately traded him to the Mavericks",
                  "the Mavericks, who selected Oklahoma guard Trae Young with the No. 5 pick."]},
    {"id": "N7", "url": "https://www.nba.com/news/luka-doncic-mavericks-record-73-points", "cited": True, "tier": 1,
     "title": "NBA.com: Doncic scores franchise-record 73 points",
     "excerpts": ["Doncic scored a franchise-record 73 points", "tied for the fourth-most in NBA history", "148-143 win",
                  "over the Atlanta Hawks"]},
    {"id": "K7", "url": "https://www.ksl.com/article/50858069/doncic-scores-franchise-record-73-points-tied-for-4th-in-nba-history-as-mavs-edge-hawks-148-143",
     "cited": True, "tier": 1, "title": "AP via KSL: Doncic scores franchise-record 73 points",
     "excerpts": ["Doncic scored a franchise-record 73 points, tied for the fourth-most in NBA history",
                  "to power the Mavericks to a 148-143 win over the Atlanta Hawks on Friday night.", "Friday, Jan. 26, 2024, in Atlanta."]},
    {"id": "EF", "url": "https://www.espn.com/nba/story?id=40375053", "cited": True, "tier": 1,
     "title": "ESPN (June 17, 2024): Celtics top Mavericks in Game 5",
     "excerpts": ["blew out the Dallas Mavericks 106-88 to win the 2024 NBA Finals", "a record-setting 18th NBA title"]},
    {"id": "SK", "url": "https://www.skysports.com/nba/news/12040/13154663/boston-celtics-seal-4-1-nba-finals-win-over-dallas-mavericks-to-claim-record-18th-title",
     "cited": True, "tier": 1, "title": "Sky Sports: Celtics seal 4-1 NBA Finals win over Mavericks",
     "excerpts": ["sealed a comfortable 4-1 triumph over the Dallas Mavericks"]},
    {"id": "NT", "url": "https://www.nba.com/news/report-lakers-to-acquire-luka-doncic-from-mavericks-for-anthony-davis-others", "cited": True, "tier": 1,
     "title": "NBA.com (Feb 2025): Lakers acquire Dončić for Anthony Davis",
     "excerpts": ["they have traded Kia NBA MVP candidate Dončić to the Lakers in exchange for 10-time All-Star Davis",
                  "The three-team deal", "Dončić led Dallas to last year's Finals", "Updated on February 3, 2025"]},
    {"id": "NC", "url": "https://www.nbcnews.com/sports/basketball/luka-doncic-lakers-contract-extension-rcna222654", "cited": True, "tier": 1,
     "title": "NBC News / AP: Dončić agrees to extension with the Lakers",
     "excerpts": ["The deal keeps Dončić with Los Angeles through 2028.",
                  "The Lakers acquired Dončić from the Dallas Mavericks last February in a seismic trade for Anthony Davis."]},
    {"id": "AT", "url": "https://athlonsports.com/nba/los-angeles-lakers/luka-doncic-injury-status-lakers-timberwolves-december-16-2026", "cited": True, "tier": 2,
     "title": "Athlon Sports (Dec 16, 2026): Lakers announce Luka Doncic news",
     "excerpts": ["Luka Doncic is available for the Lakers after being listed as questionable."]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def blk(section, beat, kicker, text, team, number, narration, claims, sfx="whoosh", extra=None):
    x = {"hair": HAIR, **(extra or {})}
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "blocky3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": LD, "team": team, "number": number, "skin": SKIN, "extra": x}},
            "claims": claims}


def card(section, kicker, text, narration, claims, sfx="pop", players=None):
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "hype_text", "camera": "none", "kicker": kicker, "text": text, "chart": {"players": players or []}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Luka Dončić", "logline": "From Ljubljana to Madrid to seventy-three points.",
    "format": "storyline", "mood": "hype", "narrated": True,
    "look": {"team": "Lakers", "watermark": "77"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        blk("hook", "hook", "Age 0 → 27", "IMAGINE YOU'RE LUKA", "Lakers", 77,
            "Imagine you're Luka Dončić. MVP of Europe at nineteen, and seventy-three points in one NBA night.",
            [c("Dončić was the youngest EuroLeague MVP, at 19", "EL", "CB", "NB", "ST"),
             c("He scored 73 points in one NBA game", "N7", "K7")], sfx="boom"),
        blk("age0", "born", "Age 0 · Feb. 28, 1999", "BORN IN LJUBLJANA", "", None,
            "Age zero. Born in Ljubljana, Slovenia, February twenty-eighth, 1999.",
            [c("Dončić was born February 28, 1999 in Ljubljana, Slovenia", "BR", "NB", "RG")], sfx="pop",
            extra={"noPalms": True}),
        blk("madrid", "micdrop", "Age 13 · 2012", "REAL MADRID", "", None,
            "Age thirteen. Real Madrid signs you. A five-year deal, and you're still a kid.",
            [c("Dončić signed a five-year contract with Real Madrid at age 13", "NB", "EL")],
            extra={"sb": ["REAL MADRID", "AGE 13"], "pop": "SIGNED AT 13"}),
        blk("euro", "trophy", "Age 19 · May 2018", "YOUNGEST MVP EVER", "", None,
            "Age nineteen. You win the EuroLeague. Season MVP, Final Four MVP... the youngest ever to win both. Built different.",
            [c("Real Madrid won the 2018 EuroLeague title, with Dončić aged 19", "CB", "EL"),
             c("He was the youngest player ever to win EuroLeague MVP and EuroLeague Final Four MVP", "NB", "CB", "EL", "ST")],
            sfx="ding", extra={"paint": "#3b2a6b", "sb": ["EUROLEAGUE", "MVP AT 19"]}),
        blk("draft", "draft", "Age 19 · June 2018", "PICK 3", "Mavericks", 77,
            "2018 draft. Atlanta takes you third, then trades you straight to Dallas, for Trae Young.",
            [c("Atlanta drafted Dončić third overall in 2018", "BR", "NB", "RG", "SI"),
             c("The Hawks immediately traded him to Dallas, who had picked Trae Young fifth", "SI", "NB")],
            extra={"year": "2018", "pick": "PICK 3", "by": "ATLANTA", "to": "TO DALLAS", "claw": False}),
        blk("rookie", "trophy", "Age 19 · 2018-19", "ROOKIE OF THE YEAR", "Mavericks", 77,
            "Rookie year. Twenty-one point two a game. Rookie of the Year. No cap.",
            [c("He averaged 21.2 points in 2018-19", "BR"),
             c("He won 2018-19 Rookie of the Year", "BR", "NB", "RG")],
            sfx="boom", extra={"paint": "#00538c", "sb": ["ROOKIE YEAR", "21.2 PPG"]}),
        blk("seventy3", "micdrop", "Age 24 · Jan. 26, 2024", "73 POINTS", "Mavericks", 77,
            "January 2024. In Atlanta, the team that traded you... you drop seventy-three. Tied for fourth-most in NBA history. "
            "That's video-game numbers.",
            [c("On January 26, 2024, in Atlanta, Dončić scored 73 points in a 148-143 win over the Hawks", "K7", "N7"),
             c("73 points is tied for the fourth-most in NBA history", "N7", "K7"),
             c("Atlanta was the team that traded him on draft night", "SI")], sfx="boom",
            extra={"sb": ["MAVS 148", "HAWKS 143"], "pop": "73 POINTS"}),
        blk("finals", "oscar", "Age 25 · June 2024", "NBA FINALS", "", None,
            "That June, you drag Dallas all the way to the Finals. Boston wins it in five, but you made it.",
            [c("Dončić led Dallas to the 2024 NBA Finals", "NT", "EF"),
             c("Boston beat Dallas 4-1 in the 2024 Finals", "SK", "EF")], sfx="riser",
            extra={"big": "NBA FINALS", "small": "2024", "jacket": "#00538c"}),
        blk("trade", "micdrop", "Age 25 · Feb. 2025", "TRADED TO L.A.", "Lakers", 77,
            "Then February 2025. Dallas trades you to the Lakers, for Anthony Davis. The whole league? Shook.",
            [c("In February 2025 Dallas traded Dončić to the Lakers in a three-team deal for Anthony Davis", "NT", "NC")],
            sfx="boom", extra={"sb": ["BREAKING", "LUKA TO L.A."], "pop": "TRADED"}),
        blk("now", "oscar", "Age 27 · today", "NO. 77 IN L.A.", "", None,
            "And today? You're still a Laker, wearing seventy-seven, signed through 2028. Still cooking.",
            [c("Dončić plays for the Los Angeles Lakers in December 2026", "AT", "RG", "NB"),
             c("He wears No. 77", "NB", "RG"), c("His Lakers extension runs through 2028", "NC")], sfx="riser",
            extra={"big": "NO. 77", "small": "LOS ANGELES", "jacket": "#552583"}),
        card("question", "Your call", "BEST EUROPEAN EVER?",
             "So, the best European player ever? Luka, Jokić, or Giannis? Drop it below.", [],
             players=[LD, "Nikola Jokić", "Giannis Antetokounmpo"]),
    ],
    "engagement_question": "Best European player ever: Luka, Jokić or Giannis?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [LD]
META = {
    "title": "Imagine You're Luka Dončić 🏀🔥",
    "description": ("Luka Dončić's life, one age at a time: born in Ljubljana, signed by Real Madrid at 13, the youngest EuroLeague "
                    "MVP ever at 19, drafted third and traded to Dallas, Rookie of the Year, 73 points in Atlanta, the 2024 Finals, "
                    "the trade to the Lakers, and No. 77 in L.A. today. Best European ever: Luka, Jokić or Giannis? 👇\n\n"
                    "Facts from Basketball-Reference, NBA.com, RealGM, EuroLeague, CBS Sports, AP, ESPN, Sky Sports, SI, NBC News; "
                    "checked Dec 20, 2026.\n"
                    "Music: Frédéric Chopin, Nocturne Op. 9 No. 2.\n\n"
                    "#NBA #LukaDoncic #Lakers #Mavericks #Shorts"),
    "tags": ["Luka Doncic", "Luka Dončić", "Lakers", "Mavericks", "Real Madrid", "EuroLeague", "Slovenia", "NBA"],
}
