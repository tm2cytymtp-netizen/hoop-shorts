"""TUESDAY Dec 15, 2026 (prepared Dec 14): "Imagine you're Jimmy Butler", blocky life-story style.
Owner (Dec 14): more "Imagine You're" videos, every day, posted automatically (Butler then Jokić first).
Facts verified Dec 14, 2026; re-verified Dec 15 (seven-kids line cut: NFHS gives a different sibling count). His mother asking him to leave at 13 is told plainly and calmly (no slang, no sfx);
no quote from her is used. Jordan Leslie and his family are private people: faceless generic figures, no photos.
Jimmy Butler's own photo: pinned Commons file (commons.PINNED). MAX_SECONDS = 90.
"""
MAX_SECONDS = 90
JB = "Jimmy Butler"
SKIN = "#6b4430"
HAIR = "#15100c"

SRC = [
    {"id": "P1", "url": "https://www.basketball-reference.com/players/b/butleji01.html", "cited": True, "tier": 1,
     "title": "Basketball-Reference: Jimmy Butler",
     "excerpts": ["Born: September 14, 1989, in Houston, Texas", "Colleges: Tyler Junior College, Marquette",
                  "2011 NBA Draft, Chicago Bulls, 1st round, 30th overall", "6x All Star (2015, 2016, 2017, 2018, 2020, 2022)", "2014-15 Most Improved Player",
                  "2017-18 Minnesota; 2018-19 Minnesota / Philadelphia; 2019-20 to 2023-24 Miami; 2024-25 Miami / Golden State; 2025-26 Golden State"]},
    {"id": "P2", "url": "https://www.basketball-reference.com/boxscores/202304240MIA.html", "cited": True, "tier": 1,
     "title": "Basketball-Reference: Bucks at Heat, April 24, 2023 (Game 4, first round)",
     "excerpts": ["Jimmy Butler 56 PTS", "Miami Heat 119, Milwaukee Bucks 114"]},
    {"id": "H1", "url": "https://nfhs.org/stories/it-all-started-here-jimmy-butler", "cited": True, "tier": 1,
     "title": "NFHS: It All Started Here, Jimmy Butler",
     "excerpts": ["After Butler's mother kicked him out of the house at 13 years of age, he lived with various friends while trying to find some stability.",
                  "Butler and another friend moved in with a fellow basketball player, Jordan Leslie", "attended Tyler (Texas) Junior College for one year"]},
    {"id": "A1", "url": "https://www.ajc.com/sports/jimmy-butler-from-texas-nba-stardom-timberwolves/4vv9nJvCcpE9W1qdh4QUPJ", "cited": True, "tier": 1,
     "title": "AJC / AP: Jimmy Butler, from Texas to NBA stardom",
     "excerpts": ["He revealed to ESPN.com in 2011 that he had little contact with his father growing up.", "who had no Division I offers", "\"Buzz just annihilated him,\""]},
    {"id": "T1", "url": "https://www.startribune.com/you-can-t-take-the-tomball-out-of-timberwolves-jimmy-butler/480322703", "cited": True, "tier": 1,
     "title": "Star Tribune: You can't take the Tomball out of Jimmy Butler",
     "excerpts": ["it all started in Tomball, where his mother kicked him out of the house when he was 13. Homeless, he bounced around friends' houses until a family with seven children took him in as their own."]},
    {"id": "C1", "url": "https://clutchpoints.com/nba/miami-heat/jimmy-butler-the-evolution-of-the-heat-stars-nba-career", "cited": True, "tier": 3,
     "title": "ClutchPoints: Jimmy Butler's story",
     "excerpts": ["Jordan walked over and casually challenged Jimmy to a three-point contest.", "Despite having seven kids already, Michelle Lambert, Jordan's mom, decided to take Jimmy in"]},
    {"id": "N1", "url": "https://www.nba.com/bulls/news/bulls-draft-central-2011.html", "cited": True, "tier": 1,
     "title": "NBA.com / Bulls: Bulls select Marquette's Jimmy Butler at No. 30", "excerpts": ["With the 30th pick in the 2011 NBA Draft, the Chicago Bulls selected Jimmy Butler"]},
    {"id": "F1", "url": "https://www.foxsports.com/stories/nba/can-anyone-stop-jimmy-bubble-the-heat", "cited": True, "tier": 1,
     "title": "FOX Sports: Can anyone stop 'Jimmy Bubble'?",
     "excerpts": ["Butler launched an impromptu coffee pitstop from his Disney World hotel room, dubbing it \"Big Face Coffee\" and somewhat scandalously charging his cash-heavy fellow players $20 per cup."]},
    {"id": "Y1", "url": "https://www.yardbarker.com/nba/articles/jimmy_butlers_playoff_explosion_was_fueled_by_cappuccinos/s1_13132_39377929", "cited": True, "tier": 3,
     "title": "Yardbarker / SI: Big Face Coffee", "excerpts": ["Every coffee drink cost $20 and he only accepted cash"]},
    {"id": "B1", "url": "https://www.cbssports.com/nba/news/heat-vs-bucks-jimmy-butler-is-the-greatest-playoff-underdog-in-nba-history", "cited": True, "tier": 1,
     "title": "CBS Sports: Jimmy Butler, the greatest playoff underdog",
     "excerpts": ["Only one No. 5 seed has reached the NBA Finals: the 2020 Heat, led by Butler.", "Butler's 2023 Heat became the sixth on Wednesday when they knocked off the Milwaukee Bucks."]},
    {"id": "E1", "url": "https://www.nba.com/news/5-takeaways-from-heats-game-7-victory-over-celtics", "cited": True, "tier": 1,
     "title": "NBA.com: 5 takeaways from Heat's Game 7 victory over Celtics",
     "excerpts": ["They are the second No. 8 seed (and first in a full season) to reach the NBA Finals."]},
    {"id": "E2", "url": "https://www.ajc.com/sports/atlanta-hawks/heat-beat-celtics-in-game-7-face-nuggets-in-nba-finals/74UX6E2MURECZEYVJGKEYLXNIE", "cited": True, "tier": 1,
     "title": "AJC / AP: Heat beat Celtics in Game 7, face Nuggets in NBA Finals",
     "excerpts": ["just the second No. 8 seed to ever make the finals"]},
    {"id": "I1", "url": "https://bleacherreport.com/articles/25543840-jimmy-butler-injury-update-latest-news-warriors-stars-knee-rehab-and-timeline-return", "cited": True, "tier": 1,
     "title": "Bleacher Report (Dec 10, 2026): Jimmy Butler injury update, knee rehab and timeline",
     "excerpts": ["torn ACL on Jan. 19, 2026, against the Miami Heat; surgery Feb. 9, 2026", "has expanded the scope and intensity of his individual on-court workouts"]},
    {"id": "I2", "url": "https://www.nbcsportsbayarea.com/nba/golden-state-warriors/jimmy-butler-rehab-update-steph-curry/1984655/",
     "cited": True, "tier": 1, "title": "NBC Sports Bay Area (Dec 1, 2026): Butler progressing 'really well' in rehab",
     "excerpts": ["Kerr: \"still a ways away\"", "grabbed his right knee against the Miami Heat on January 19"]},
    {"id": "J1", "url": "https://global.espn.com/nba/player/stats/_/id/6430/jimmy-butler-iii", "cited": True, "tier": 1,
     "title": "ESPN: Jimmy Butler III", "excerpts": ["Golden State Warriors #10"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def blk(section, beat, kicker, text, team, number, narration, claims, sfx="whoosh", extra=None):
    x = {"hair": HAIR, **(extra or {})}
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "blocky3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": JB, "team": team, "number": number, "skin": SKIN, "extra": x}},
            "claims": claims}


def card(section, kicker, text, narration, claims, sfx="pop", players=None):
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "hype_text", "camera": "none", "kicker": kicker, "text": text, "chart": {"players": players or []}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Jimmy Butler", "logline": "From couch-surfing at 13 to the NBA Finals.",
    "format": "storyline", "mood": "hype", "narrated": True,
    "look": {"team": "Heat", "watermark": "JB"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        blk("hook", "coffee", "Age 0 → 37", "IMAGINE YOU'RE JIMMY", "Heat", 22,
            "Imagine you're Jimmy Butler. At thirteen, you have no home. Years later, you're selling twenty-dollar coffee in the NBA bubble.",
            [c("Butler was homeless after being sent away at 13", "H1", "T1"), c("In the 2020 bubble he sold coffee for $20 a cup", "F1")], sfx="boom"),
        blk("age0", "born", "Age 0 · Sept 14, 1989", "BORN IN HOUSTON", "", None,
            "Age zero. Born in Houston, 1989. Your dad isn't around, and you grow up in Tomball, Texas.",
            [c("Butler was born September 14, 1989 in Houston", "P1"), c("He had little contact with his father growing up", "A1"),
             c("He grew up in Tomball, Texas", "T1")], sfx="pop", extra={"noPalms": True}),
        blk("thirteen", "couches", "Age 13 · Tomball", "NO HOME", "", None,
            "At thirteen, your mom tells you to leave. For years you bounce between friends' couches.",
            [c("At 13 his mother made him leave home and he lived with various friends", "H1", "T1")], sfx=""),
        blk("family", "family", "Age 16–17 · Tomball High", "THE THREE-POINT CONTEST", "", None,
            "Then a kid named Jordan Leslie challenges you to a three-point contest. His house is already packed. They take you in anyway.",
            [c("Jordan Leslie challenged Butler to a three-point contest", "C1"), c("Leslie's family, already a big household, took Butler in", "H1", "T1", "C1")], sfx="ding"),
        blk("college", "college", "Ages 18–21", "NO OFFERS", "", 33,
            "Zero Division One offers. So it's Tyler Junior College, then Marquette, where coach Buzz Williams pushes you to the limit.",
            [c("Butler had no Division I offers out of high school", "A1"), c("He played at Tyler Junior College, then Marquette", "P1", "H1"),
             c("Marquette coach Buzz Williams pushed him hard", "A1")], extra={"paint": "#003366", "trim": "#ffcc00", "sb": ["MARQUETTE", "BLOCKED"]}),
        blk("draft", "draft", "Age 21 · 2011 draft", "PICK 30", "Bulls", 21,
            "2011 draft. Pick thirty, the very last pick of the first round. Chicago.",
            [c("Chicago drafted Butler 30th overall in 2011, the last pick of the first round", "P1", "N1")],
            extra={"year": "2011", "pick": "PICK 30", "by": "LAST PICK, ROUND 1", "to": "TO CHICAGO", "notrade": True, "claw": False}),
        blk("mip", "oscar", "Age 25 · 2015", "JIMMY BUCKETS", "", None,
            "By 2015 you're the Most Improved Player and an All-Star. Jimmy Buckets has arrived.",
            [c("Butler was 2014-15 Most Improved Player and a 2015 All-Star", "P1")], sfx="riser",
            extra={"big": "MIP", "small": "+ ALL-STAR 2015", "jacket": "#ce1141"}),
        blk("tour", "miami", "Ages 28–29", "THE TOUR", "Heat", 22,
            "Then the tour. Minnesota, Philly, and in 2019, Miami.",
            [c("Butler played for Minnesota and Philadelphia before joining Miami in 2019", "P1")], sfx="boom",
            extra={"truck": ["PHILLY", "→ MIAMI"], "banner": "HEAT CULTURE", "pop": "MIAMI JIMMY"}),
        blk("bubble", "coffee", "Ages 30–31 · 2020 bubble", "BIG FACE COFFEE", "Heat", 22,
            "In the 2020 bubble, you sell coffee for twenty bucks a cup, cash only, and drag the five-seed Heat to the Finals.",
            [c("In the 2020 bubble Butler sold coffee for $20 a cup, cash only", "F1", "Y1"),
             c("He led the No. 5 seed Heat to the 2020 Finals", "B1")], sfx="ding"),
        blk("fiftysix", "score", "Age 33 · April 2023", "FIFTY-SIX", "Heat", 22,
            "2023, an eighth seed. You drop fifty-six on the top-seeded Bucks, and you're back in the Finals.",
            [c("Butler scored 56 points against Milwaukee in Game 4 of the 2023 first round", "P2"),
             c("The No. 8 seed Heat beat the No. 1 seed Bucks and reached the 2023 Finals", "B1", "E1", "E2")], sfx="boom",
            extra={"sb": ["GAME 4", "56 PTS"]}),
        blk("warriors", "rehab", "Age 36 · Jan 2026", "COMEBACK", "Warriors", 10,
            "Then a trade to Golden State, and a torn ACL in January. Now? Comeback loading.",
            [c("Butler was traded to Golden State during the 2024-25 season", "P1"),
             c("He tore his right ACL on January 19, 2026 and is rehabbing", "I1", "I2"), c("He wears No. 10 for Golden State", "J1", "P1")], sfx="riser",
            extra={"sb": ["WARRIORS", "#10"]}),
        card("question", "Your call", "TOUGHEST COME-UP EVER?",
             "Toughest come-up in the league? Jimmy, or someone else? Drop it below.", [], players=[JB]),
    ],
    "engagement_question": "Toughest come-up in the NBA: Jimmy Butler or someone else?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [JB]
META = {
    "title": "Imagine You're Jimmy Butler ☕🏀",
    "description": ("Jimmy Butler's whole life, one age at a time: Houston, Tomball, no home at 13, the three-point contest that found him "
                    "a family, junior college, Marquette, pick 30, Most Improved, Big Face Coffee in the bubble, 56 on the Bucks, two Finals, "
                    "and the comeback with the Warriors. Toughest come-up ever? 👇\n\n"
                    "Facts from Basketball-Reference, NFHS, AP, Star Tribune, ESPN, CBS, FOX Sports.\n"
                    "Music: Frédéric Chopin, Nocturne Op. 9 No. 2.\n\n"
                    "#NBA #JimmyButler #Heat #Warriors #Shorts"),
    "tags": ["Jimmy Butler", "Jimmy Buckets", "Heat", "Warriors", "Big Face Coffee", "Tomball", "Marquette", "NBA"],
}
