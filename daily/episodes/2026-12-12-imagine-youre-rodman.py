"""SATURDAY Dec 12, 2026 (prepared Dec 11): "Imagine you're Dennis Rodman", blocky life-story style, extra flashy.
Owner: "multiple angles, scenes and dynamic things that are flashy because it's rodman ... he married himself, he went
to North Korea ... make the models very dynamic and have a lot of scenes". All facts are historical, verified Dec 11.
Re-verified Dec 12, 2026 (run day): birth/Trenton, janitor + 5'11"->6'7", DPOY 1990-91, titles 1989-90 & 1996-98,
HOF 2011 (EBSCO Research Starters, Encyclopedia.com); pick 27 / round 2 / 1986 (StatMuse); 18.7 RPG 1991-92 and seven
straight rebounding titles through 1997-98 (NBA.com Pistons leaders, Encyclopedia.com); hair dye, wedding dress,
carriage, marrying himself, Fifth Ave book signing Aug 21 1996 (CNN, Marie Claire, Spokesman-Review, SportsRush);
Bash at the Beach July 12 1998, Rodman/Hogan win (CBS News, Wikiwand); Pyongyang Jan 8 2014, Happy Birthday,
"basketball diplomacy" (AP via Inquirer, VOA). No changes to narration needed.
Longer special: MAX_SECONDS = 90. North Korea is told neutrally and factually; no leader is depicted on screen.
"""
MAX_SECONDS = 90
ROD = "Dennis Rodman"
SKIN = "#4a2c1e"

SRC = [
    {"id": "P1", "url": "https://www.basketball-reference.com/players/r/rodmade01.html", "cited": True, "tier": 2,
     "title": "Basketball-Reference: Dennis Rodman",
     "excerpts": ["Born: May 13, 1961, in Trenton, New Jersey", "High school: South Oak Cliff in Dallas, Texas",
                  "1986 NBA Draft, Detroit Pistons, 2nd round (3rd pick, 27th overall)", "5x NBA Champ", "7x TRB Champ",
                  "Defensive Player of the Year: 1990 and 1991", "18.7 RPG in 1991-92", "Hall of Fame: Inducted as a player in 2011"]},
    {"id": "W1", "url": "https://en.wikipedia.org/wiki/Dennis_Rodman", "cited": True, "tier": 3, "title": "Wikipedia: Dennis Rodman",
     "excerpts": ["After finishing high school, Rodman worked as an overnight janitor at Dallas Fort Worth International Airport. He then experienced a sudden growth spurt from 5 ft 11 in (1.80 m) to 6 ft 7 in (2.01 m)",
                  "He repeatedly dyed his hair in artificial colors"]},
    {"id": "N1", "url": "https://www.nba.com/bulls/history/rodman-was-different-in-a-good-way", "cited": True, "tier": 1,
     "title": "NBA.com/Bulls (Sam Smith): Rodman was different, in a good way",
     "excerpts": ["He went to work in maintenance at the Dallas-Ft. Worth airport after high school", "Dennis' amazing growth spurt, from 5-9 failure at high school football and basketball — cut from the teams — to 6-7"]},
    {"id": "B1", "url": "https://www.britannica.com/biography/Dennis-Rodman", "cited": True, "tier": 1, "title": "Britannica: Dennis Rodman",
     "excerpts": ["He was a key part of two National Basketball Association (NBA) championship teams with the Detroit Pistons (1989–90) and three with the Chicago Bulls (1996–98) and was inducted into the Naismith Memorial Basketball Hall of Fame in 2011."]},
    {"id": "C1", "url": "https://www.cbssports.com/nba/news/the-last-dance-timeline-of-dennis-rodmans-eventful-title-winning-stint-with-michael-jordan-bulls",
     "cited": True, "tier": 1, "title": "CBS Sports: timeline of Rodman's Bulls years",
     "excerpts": ["Aug. 21, 1996: Rodman wears wedding dress to book signing in Manhattan", "Rodman wore a full wedding dress and veil to a book signing in Manhattan while promoting his autobiography, Bad As I Wanna Be."]},
    {"id": "C2", "url": "https://marieclaire.com/culture/a32578319/dennis-rodman-married-himself", "cited": True, "tier": 2,
     "title": "Marie Claire: the moment Dennis Rodman claimed to marry himself",
     "excerpts": ["dressed in a custom-made wedding dress", "claimed he'd"]},
    {"id": "C3", "url": "https://thesportsrush.com/nba-news-filming-my-first-movie-dennis-rodmans-desire-to-marry-himself-in-1996-involved-3000-per-hour-makeup-artist/",
     "cited": True, "tier": 3, "title": "The SportsRush: Rodman's 1996 wedding-dress book signing",
     "excerpts": ["showing up in a horse-drawn carriage while wearing a flowing wedding dress."]},
    {"id": "R1", "url": "https://en.wikipedia.org/wiki/Bash_at_the_Beach_(1998)", "cited": True, "tier": 3, "title": "Wikipedia: Bash at the Beach (1998)",
     "excerpts": ["July 12, 1998", "Hollywood Hulk Hogan & Chicago Bulls star Dennis Rodman taking on Diamond Dallas Page & Utah Jazz star Karl Malone, less than a month after Rodman and Malone clashed in the 1998 NBA Finals."]},
    {"id": "R2", "url": "https://africa.espn.com/wwe/story/_/id/29191743/dennis-rodman-was-perfect-fit-nwo-professional-wrestling", "cited": True, "tier": 1,
     "title": "ESPN: Dennis Rodman was the perfect fit for the nWo",
     "excerpts": ["Rodman and Hogan defeated Malone and DDP at Bash at the Beach"]},
    {"id": "K1", "url": "https://sports.inquirer.net/?p=138871", "cited": True, "tier": 1, "title": "AP (via Inquirer): Rodman sings happy birthday to North Korean leader",
     "excerpts": ["Dennis Rodman sang \"Happy Birthday\" to North Korean leader Kim Jong Un before leading a squad of former NBA stars onto the court Wednesday at a Pyongyang stadium for a game Rodman said is part of his \"basketball diplomacy\""]},
    {"id": "K2", "url": "https://www.voanews.com/a/rodman-in-pyongyang/1825051.html", "cited": True, "tier": 1, "title": "VOA: Dennis Rodman visits North Korea again",
     "excerpts": ["exhibition basketball game in Pyongyang, Jan. 8, 2014."]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def blk(section, beat, kicker, text, team, number, narration, claims, sfx="whoosh", extra=None):
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "blocky3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": ROD, "team": team, "number": number, "skin": SKIN, "extra": extra or {}}},
            "claims": claims}


def card(section, kicker, text, narration, claims, sfx="pop", players=None):
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "hype_text", "camera": "none", "kicker": kicker, "text": text, "chart": {"players": players or []}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Dennis Rodman", "logline": "His whole life, one age at a time. It gets weird.",
    "format": "storyline", "mood": "hype", "narrated": True,
    "look": {"team": "Bulls", "watermark": "DR"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        blk("hook", "hook", "Age 0 → 65", "IMAGINE YOU'RE RODMAN", "Bulls", 91,
            "Imagine you're Dennis Rodman. Buckle up. This one gets weird.", [], sfx="boom", extra={"hair": "rainbow"}),
        blk("age0", "born", "Age 0 · May 13, 1961", "BORN IN JERSEY", "", None,
            "Age zero. Born in Trenton, New Jersey, 1961. You grow up in Dallas.",
            [c("Dennis Rodman was born May 13, 1961 in Trenton, New Jersey, and went to South Oak Cliff High in Dallas", "P1")], sfx="pop", extra={"noPalms": True}),
        blk("janitor", "janitor", "Age 18 · DFW Airport", "NIGHT-SHIFT JANITOR", "", None,
            "After high school you mop floors overnight at the Dallas airport. Then you grow from five-eleven to six-seven. Bro got a software update.",
            [c("After high school Rodman worked as an overnight janitor at Dallas Fort Worth airport", "W1", "N1"),
             c("He then had a growth spurt from 5'11\" to 6'7\"", "W1")], extra={"pop": "+8 INCHES"}),
        blk("draft", "draft", "Age 25 · 1986 draft", "PICK 27", "Pistons", 10,
            "Age twenty-five. Detroit takes you in the second round. Pick twenty-seven.",
            [c("Detroit drafted Rodman in the 2nd round, 27th overall, in 1986", "P1")],
            extra={"year": "1986", "pick": "PICK 27", "by": "ROUND 2", "to": "TO DETROIT", "notrade": True, "claw": False}),
        blk("badboys", "rings", "Ages 27–29 · the Bad Boys", "BACK-TO-BACK", "Pistons", 10,
            "Two rings with the Bad Boy Pistons. Plus two Defensive Player of the Year awards.",
            [c("Rodman won titles with Detroit in 1989 and 1990", "B1"), c("He was Defensive Player of the Year in 1990 and 1991", "P1")],
            sfx="riser", extra={"count": 2, "years": [1989, 1990]}),
        blk("rebounds", "rebounds", "Ages 30–36", "REBOUND MACHINE", "Pistons", 10,
            "Then you turn into a rebound vacuum. Seven straight rebounding titles. Eighteen point seven a game in '92.",
            [c("Rodman led the NBA in rebounds per game seven straight seasons (1991-92 to 1997-98)", "P1"),
             c("He averaged 18.7 rebounds per game in 1991-92", "P1")], extra={"sb": ["1991-92", "18.7 RPG"], "pop": "7 STRAIGHT!"}),
        blk("hair", "hair", "The Worm era", "NEW HAIR, WHO DIS", "Bulls", 91,
            "And the hair? A new color all the time. Pink, blue, green, you name it.",
            [c("Rodman repeatedly dyed his hair in artificial colors", "W1")], sfx="pop", extra={"hair": "#ff3fa4"}),
        blk("bulls", "rings", "Ages 34–36 · Bulls", "THREE-PEAT", "Bulls", 91,
            "Then Chicago. You, Jordan and Pippen win three straight. Five rings total.",
            [c("Rodman won three straight titles with the Bulls, 1996 to 1998", "B1"), c("He won five NBA championships", "P1")],
            sfx="riser", extra={"count": 3, "years": [1996, 1997, 1998], "hair": "rainbow"}),
        blk("wedding", "wedding", "Age 35 · Aug 1996 · NYC", "THE WEDDING DRESS", "", None,
            "1996. You pull up to your New York book signing in a horse-drawn carriage, wearing a wedding dress, and say you're marrying yourself. Self-love, no cap.",
            [c("In August 1996 Rodman wore a full wedding dress and veil to a Manhattan book signing for Bad As I Wanna Be", "C1"),
             c("He arrived in a horse-drawn carriage", "C3"), c("He claimed he was marrying himself", "C2")],
            extra={"hair": "#ffd23f", "pop": "SELF-LOVE"}),
        blk("wrestling", "wrestling", "Age 37 · July 1998", "BASH AT THE BEACH", "", None,
            "A month after beating Karl Malone in the Finals, you fight him again. In a wrestling ring. With Hulk Hogan. And you win.",
            [c("In July 1998, less than a month after the NBA Finals, Rodman teamed with Hulk Hogan against Karl Malone and Diamond Dallas Page in a WCW match", "R1"),
             c("Rodman and Hogan won", "R2")], sfx="boom", extra={"hair": "rainbow", "pop": "RODZILLA WINS"}),
        blk("hof", "oscar", "Age 50 · 2011", "HALL OF FAMER", "", None,
            "2011. Hall of Fame. The Worm made it.",
            [c("Rodman was inducted into the Hall of Fame in 2011", "P1", "B1")], sfx="riser",
            extra={"big": "HALL OF FAME", "small": "CLASS OF 2011", "jacket": "#e8721f"}),
        blk("northkorea", "northkorea", "Age 52 · Pyongyang, Jan 2014", "NORTH KOREA?!", "", None,
            "Then the wildest one. You go to North Korea and sing Happy Birthday to Kim Jong Un before an exhibition game. You called it basketball diplomacy.",
            [c("In January 2014 Rodman sang Happy Birthday to Kim Jong Un before an exhibition game in Pyongyang, calling it basketball diplomacy", "K1", "K2")],
            extra={"hair": "#7cff4f", "sb": ["EXHIBITION", "JAN 2014"]}),
        card("question", "Pick one", "WILDEST RODMAN MOMENT?",
             "Wildest Rodman moment? The wedding dress, the wrestling, or North Korea? Drop it below.", [], players=[ROD]),
    ],
    "engagement_question": "What's the wildest Dennis Rodman moment: the wedding dress, the wrestling, or North Korea?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [ROD]
META = {
    "title": "Imagine You're Dennis Rodman 🌈🏀",
    "description": ("Dennis Rodman's whole life, one age at a time: airport janitor, a wild growth spurt, the Bad Boy Pistons, "
                    "seven straight rebounding titles, the hair, the Bulls three-peat, the wedding dress, wrestling with Hulk Hogan, "
                    "the Hall of Fame and North Korea. Wildest moment? 👇\n\n"
                    "Sources: Basketball-Reference, NBA.com, Britannica, CBS Sports, ESPN, AP, VOA.\n"
                    "Music: Frédéric Chopin, Nocturne Op. 9 No. 2.\n\n"
                    "#NBA #DennisRodman #Bulls #Pistons #Shorts"),
    "tags": ["Dennis Rodman", "Bulls", "Pistons", "The Worm", "NBA", "NBA history", "Rodman story"],
}
