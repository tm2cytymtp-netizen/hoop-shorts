"""SUNDAY Dec 13, 2026 (prepared Dec 12; owner moved it up from Monday): "Imagine you're Giannis Antetokounmpo", blocky life-story style.
Owner (Dec 12): "make a giannis video with every aspect in his backstory use information from his movie and cover everything
... dynamic animatics and scenes with many props ... proper pronunciations ... giannis photo for his face ... show his
brothers with their pics ... another scene where he is owning Devin Booker".
Story beats follow Disney's "Rise" (2022) but every fact is checked against primary or news sources (below), not the film.
Verified Dec 12, 2026. The Booker scene is a cartoon of the 2021 Finals comeback; the narration only states the series result.
Respectful tone for his father's death (no slang, no sfx). MAX_SECONDS = 90.
"""
MAX_SECONDS = 90
GIA = "Giannis Antetokounmpo"
THA, KOS, ALX, BOOK = "Thanasis Antetokounmpo", "Kostas Antetokounmpo", "Alex Antetokounmpo", "Devin Booker"
SKIN = "#5a3826"
HAIR = "#15100c"

SRC = [
    {"id": "P1", "url": "https://www.basketball-reference.com/players/a/antetgi01.html", "cited": True, "tier": 1,
     "title": "Basketball-Reference: Giannis Antetokounmpo",
     "excerpts": ["Born: December 6, 1994, in Athens, Greece", "2013 NBA Draft, Milwaukee Bucks, 1st round, 15th overall",
                  "2x MVP", "2019-20 Defensive Player of the Year", "2016-17 Most Improved Player", "2020-21 Finals MVP", "2021 NBA Champion",
                  "Current team: Miami Heat (2026-27)"]},
    {"id": "P2", "url": "https://www.basketball-reference.com/boxscores/202107200MIL.html", "cited": True, "tier": 1,
     "title": "Basketball-Reference: 2021 Finals Game 6 box score",
     "excerpts": ["Giannis Antetokounmpo: 50 PTS, 14 TRB, 5 BLK, 17 FT, 19 FTA", "Milwaukee Bucks 105, Phoenix Suns 98"]},
    {"id": "O1", "url": "https://olympics.com/en/news/antetokounmpo-giannis-thanasis-brothers-greece-white-house", "cited": True, "tier": 1,
     "title": "Olympics.com: the Antetokounmpo brothers",
     "excerpts": ["In 1991 they travelled from Lagos to Sepolia. A year later Thanasis was born, with Giannis following two years after.",
                  "Effectively stateless", "the brothers often peddled goods on the street to try and help support their parents."]},
    {"id": "V1", "url": "https://www.tovima.com/sports/giannis-antetokounmpo-from-stateless-child-to-greek-hero/amp/", "cited": True, "tier": 1,
     "title": "To Vima: Giannis Antetokounmpo, from stateless child to Greek hero",
     "excerpts": ["Giannis was born in 1994 in Sepolia, a working-class neighborhood of Athens, to Nigerian immigrants",
                  "On May 9, 2013, Giannis and Thanasis finally received Greek citizenship. Just two months later, Giannis was drafted 15th overall by the Milwaukee Bucks."]},
    {"id": "G1", "url": "https://greekreporter.com/?p=745007", "cited": True, "tier": 2, "title": "Greek Reporter: Giannis Antetokounmpo",
     "excerpts": ["For the first 18 years of his life, Antetokounmpo was effectively stateless, having no papers from either Nigeria or Greece."]},
    {"id": "G2", "url": "https://guardian.ng/?p=962703", "cited": True, "tier": 2, "title": "Guardian (Nigeria): from hustling on Athens streets to NBA MVP",
     "excerpts": ["he used to work as a wandering street vendor, flogging knock-off bags and sunglasses",
                  "As he wandered through Sepolia one day he spotted a 12-year-old Giannis and his brothers."]},
    {"id": "E1", "url": "https://www.essentiallysports.com/nba-active-basketball-news-i-used-to-sell-cds-giannis-antetokounmpo-makes-admission-on-tough-life-in-greece-before-nba-stardom/",
     "cited": True, "tier": 3, "title": "EssentiallySports: Giannis on selling in the street",
     "excerpts": ["I used to sell CDs, glasses, watches, and DVDs.",
                  "When Giannis and Thanasis began playing for Filathlitikos, the brothers often walked miles to training because bus fare was a luxury the family could not always afford."]},
    {"id": "M1", "url": "https://www.michiganpublic.org/2013-09-26/nba-rookie-wants-to-bring-hope-to-greece-and-to-milwaukee", "cited": True, "tier": 1,
     "title": "NPR / Michigan Public (2013): NBA rookie wants to bring hope to Greece",
     "excerpts": ["In 2007, he brought Giannis and Thanassis to train with the mid-sized club, Filathlitikos"]},
    {"id": "S1", "url": "https://www.si.com/extra-mustard/2021/07/21/bucks-finals-giannis-antetokounmpo-rookie-ride-strangers", "cited": True, "tier": 1,
     "title": "Sports Illustrated: Giannis once had to hitch a ride to a game with strangers",
     "excerpts": ["It was a game day, and Antetokounmpo wanted to wire some money to his family in Athens before heading to the arena.",
                  "\"Do you need a ride?\" \"Yes, please,\" Antetokounmpo replied."]},
    {"id": "S2", "url": "https://www.si.com/nba/bucks/old-school/rookie-giannis-antetokounmpo-run-to-milwaukee-bucks-arena-he-couldnt-afford-a-taxi",
     "cited": True, "tier": 1, "title": "SI: rookie Giannis had to run to the arena because he couldn't afford a taxi",
     "excerpts": ["They saw a tall, skinny kid running in the snow without a jacket."]},
    {"id": "F1", "url": "https://bleacherreport.com/articles/2736059-giannis-antetokounmpos-father-charles-dies-at-age-54", "cited": True, "tier": 2,
     "title": "Bleacher Report: Giannis Antetokounmpo's father Charles dies at age 54",
     "excerpts": ["The Milwaukee Bucks announced Saturday that Giannis Antetokounmpo's father, Charles, has died.", "Charles, 54, died of a heart attack"]},
    {"id": "Y1", "url": "https://ca.news.yahoo.com/giannis-antetokounmpos-siblings-including-nba-212421285.html", "cited": True, "tier": 2,
     "title": "People (via Yahoo): Giannis Antetokounmpo's siblings",
     "excerpts": ["He was named most improved player in 2017, named defensive player of the year in 2020, named MVP twice in 2019 and 2020",
                  "Kostas with the Los Angeles Lakers in 2020 and Thanasis and Giannis with the Milwaukee Bucks in 2021"]},
    {"id": "N1", "url": "https://www.nbcsportsbayarea.com/bayarea/warriors/giannis-bucks-defeat-suns-win-first-nba-title-50-years?chrcontext=WMAQ",
     "cited": True, "tier": 1, "title": "NBC Sports: Giannis, Bucks defeat Suns to win first NBA title in 50 years",
     "excerpts": ["After the Suns went up 2-0 after the first two games in Phoenix, the Bucks rattled off four straight wins",
                  "Despite Booker's 42 points in Game 4", "For the first time in half a century, the Milwaukee Bucks are NBA Champions."]},
    {"id": "K1", "url": "https://www.cbsnews.com/news/giannis-antetokounmpo-brothers-milwaukee-bucks-nba-title/", "cited": True, "tier": 1,
     "title": "CBS News: first trio of brothers to win NBA championships",
     "excerpts": ["Giannis, Thanasis and Kostas Antetokounmpo are now the first trio of brothers to become NBA champions in league history."]},
    {"id": "A1", "url": "https://www.complex.com/sports/a/bernadette-giacomazzo/giannis-antetokounmpo-brothers-nba-history", "cited": True, "tier": 2,
     "title": "Complex: Alex Antetokounmpo's NBA debut",
     "excerpts": ["Alex, who signed a two-way deal with Milwaukee earlier this season, made his NBA debut in the Bucks' win over Dallas."]},
    {"id": "T1", "url": "https://www.newstribune.com/news/2026/jul/07/giannis-trade-to-heat-becomes-official/", "cited": True, "tier": 1,
     "title": "AP (via News Tribune): Giannis trade to Heat becomes official",
     "excerpts": ["The Miami Heat's new era now begins after Giannis Antetokounmpo's trade from the Milwaukee Bucks became official Monday.",
                  "the franchise's all-time leader in games played (895), points (21,531)"]},
    {"id": "T2", "url": "https://cbs58.com/news/bucks-release-2026-27-schedule-including-giannis-return-to-milwaukee", "cited": True, "tier": 1,
     "title": "CBS 58: Bucks schedule, Giannis traded to Miami July 6",
     "excerpts": ["since being traded to the Miami Heat on July 6."]},
    {"id": "T3", "url": "https://www.nbcnewyork.com/nba/heat-acquire-giannis-antetokounmpo-in-blockbuster-trade-with-bucks/6451324/", "cited": True, "tier": 1,
     "title": "NBC New York: Heat acquire Giannis Antetokounmpo",
     "excerpts": ["Over 13 years and 895 games with the Bucks since being drafted in 2013"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def blk(section, beat, kicker, text, team, number, narration, claims, sfx="whoosh", extra=None):
    x = {"hair": HAIR, **(extra or {})}
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "blocky3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": GIA, "team": team, "number": number, "skin": SKIN, "extra": x}},
            "claims": claims}


def card(section, kicker, text, narration, claims, sfx="pop", players=None):
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "hype_text", "camera": "none", "kicker": kicker, "text": text, "chart": {"players": players or []}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Giannis Antetokounmpo", "logline": "From selling sunglasses in Athens to Finals MVP.",
    "format": "storyline", "mood": "hype", "narrated": True,
    "look": {"team": "Bucks", "watermark": "GA"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        blk("hook", "athens", "Age 0 → 32", "IMAGINE YOU'RE GIANNIS", "", None,
            "Imagine you're Giannis Antetokounmpo. Before the MVPs, you're selling sunglasses on the streets of Athens.",
            [c("Giannis sold sunglasses on the streets of Athens as a kid", "G2", "E1")], sfx="boom", extra={"mode": "hook"}),
        blk("age0", "born", "Age 0 · Dec 6, 1994", "BORN IN ATHENS", "", None,
            "Age zero. Born in Athens, 1994, to Nigerian parents who moved there from Lagos.",
            [c("Giannis was born December 6, 1994 in Athens, Greece", "P1"),
             c("His Nigerian parents moved from Lagos to Sepolia, Athens in 1991", "O1", "V1")], sfx="pop", extra={"set": "athens"}),
        blk("stateless", "papers", "Ages 0–18", "NO PAPERS", "", None,
            "But no papers. For eighteen years you're stateless. On paper, you don't even exist.",
            [c("For his first 18 years Giannis was stateless, with no papers from Greece or Nigeria", "G1", "O1")], extra={"mode": "no"}),
        blk("spotted", "sepolia", "Age 12 · Sepolia", "THE SEPOLIA COURTS", "", None,
            "Then a coach spots you on a court in Sepolia. Now you hoop for Filathlitikos. No bus fare? You walk.",
            [c("A coach spotted 12-year-old Giannis and his brothers in Sepolia", "G2"),
             c("Giannis and Thanasis began training with Filathlitikos (2007)", "M1"),
             c("The brothers often walked to training because bus fare was a luxury", "E1")]),
        blk("hustle", "athens", "Teens · Athens", "THE HUSTLE", "", None,
            "And you and big bro Thanasis still hustle. Watches, sunglasses, DVDs, whatever sells. Certified sidewalk CEOs.",
            [c("Giannis and Thanasis sold goods on the street to help support the family", "O1"),
             c("Giannis sold CDs, glasses, watches and DVDs", "E1")], extra={"mode": "hustle", "faces": [THA]}),
        blk("citizen", "papers", "Age 18 · May 9, 2013", "FINALLY GREEK", "", None,
            "May 2013. Greece finally makes you a citizen. Two months later...",
            [c("Giannis received Greek citizenship on May 9, 2013, about two months before the draft", "V1")], sfx="ding", extra={"mode": "yes"}),
        blk("draft", "draft", "Age 18 · 2013 draft", "PICK 15", "Bucks", 34,
            "Pick fifteen. Milwaukee. The Greek Freak has entered the chat.",
            [c("Milwaukee drafted Giannis 15th overall in 2013", "P1", "V1")],
            extra={"year": "2013", "pick": "PICK 15", "by": "ROUND 1", "to": "TO MILWAUKEE", "notrade": True, "claw": False}),
        blk("snow", "snowrun", "Age 19 · rookie year", "THE SNOW RUN", "Bucks", None,
            "Rookie year, you wire your money home, can't afford a cab, and run to the arena in the snow. A stranger gives you a ride.",
            [c("As a rookie, Giannis wired money to his family before a game and had none left for a cab", "S1", "S2"),
             c("He ran toward the arena in the snow until strangers gave him a ride", "S1", "S2")]),
        blk("father", "sunset", "Age 22 · Sept 2017", "FOR CHARLES", "Bucks", None,
            "In 2017, your father Charles passes away. He was fifty-four.",
            [c("Giannis' father Charles died in September 2017 at age 54", "F1")], sfx="", extra={"numbers": []}),
        blk("mvp", "oscar", "Ages 22–25", "TAKEOVER", "", None,
            "Then you take over. Most Improved, back-to-back MVPs, and Defensive Player of the Year.",
            [c("Giannis won Most Improved Player (2017), MVP in 2019 and 2020, and Defensive Player of the Year (2020)", "P1", "Y1")], sfx="riser",
            extra={"big": "MVP x2", "small": "2019 · 2020", "jacket": "#00471b"}),
        blk("finals", "finals", "Age 26 · July 2021", "THE FINALS", "Bucks", 34,
            "2021 Finals. Devin Booker's Suns go up two-oh. Then you win four straight. Suns got cooked.",
            [c("In the 2021 Finals the Suns (with Devin Booker) took a 2-0 lead, then the Bucks won four straight", "N1")], sfx="boom",
            extra={"faces": [BOOK], "oppNum": 1}),
        blk("title", "trophy", "Age 26 · Game 6", "FIFTY. CHAMPION.", "Bucks", 34,
            "Game six. Fifty points, seventeen of nineteen free throws, Finals MVP. Milwaukee's first title in fifty years.",
            [c("Giannis scored 50 points and made 17 of 19 free throws in the title-clinching Game 6", "P2"),
             c("He was 2021 Finals MVP; it was Milwaukee's first title in 50 years", "P1", "N1")], sfx="riser",
            extra={"sb": ["GAME 6", "50 PTS"], "paint": "#00471b", "pop": "17/19 FT"}),
        blk("brothers", "brothers", "The Antetokounbros", "THE BROTHERS", "Bucks", 34,
            "Thanasis and Kostas get rings too. First trio of brothers ever to do it. And little bro Alex makes the NBA.",
            [c("Kostas won a title with the Lakers in 2020; Thanasis and Giannis won with the Bucks in 2021", "Y1"),
             c("They are the first trio of brothers to win NBA championships", "K1"),
             c("Alex Antetokounmpo made his NBA debut with the Bucks", "A1")], sfx="riser",
            extra={"faces": [THA, KOS, ALX]}),
        blk("miami", "miami", "Age 31 · July 2026", "NEW CHAPTER", "Heat", None,
            "Thirteen seasons, the most points in Bucks history. Then July 2026, the trade to Miami.",
            [c("Giannis spent 13 seasons with Milwaukee and is the franchise's all-time leading scorer", "T1", "T3"),
             c("He was traded to the Miami Heat in July 2026", "T1", "T2", "P1")], sfx="boom", extra={"banner": "NEW ERA"}),
        card("question", "Pick one", "BEST GIANNIS MOMENT?",
             "Best Giannis moment? Fifty in the Finals, or the snow run? Drop it below.", [], players=[GIA]),
    ],
    "engagement_question": "Best Giannis moment: 50 in the Finals or the rookie snow run?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [GIA, THA, KOS, ALX, BOOK]
META = {
    "title": "Imagine You're Giannis Antetokounmpo 🇬🇷🏀",
    "description": ("Giannis Antetokounmpo's whole life, one age at a time: born in Athens to Nigerian parents, stateless for 18 years, "
                    "selling sunglasses with Thanasis, Filathlitikos, citizenship, pick 15, the rookie snow run, MVPs, 50 in the "
                    "2021 Finals, three brothers with rings, and the trade to Miami. Best moment? 👇\n\n"
                    "Inspired by the family's story told in Disney's \"Rise\"; facts from Basketball-Reference, AP, SI, CBS, NBC, Olympics.com.\n"
                    "Music: Frédéric Chopin, Nocturne Op. 9 No. 2.\n\n"
                    "#NBA #Giannis #GiannisAntetokounmpo #Bucks #Heat #Shorts"),
    "tags": ["Giannis Antetokounmpo", "Greek Freak", "Bucks", "Heat", "Thanasis Antetokounmpo", "Kostas Antetokounmpo", "Rise", "NBA"],
}
