"""SATURDAY Dec 19, 2026: "Imagine you're Allen Iverson" (Dec 17 episode with the skip-log fixes: banners scoreboard
shows NO. 3; hoyas -> micdrop beat, rookie -> trophy beat so the face badge faces camera). Facts re-checked Dec 19.
Queue note: Hampton / Georgetown / MVP years; his legal history is deliberately left out.
All facts verified Dec 17, 2026 (B-Ref player page not in search results; RealGM, NBA.com, Georgetown, WSLS, VICE,
NBC Sports, Inquirer, ABC7, SI, theScore, CBS News, hoyabasketball.com cross-checked).
Other real players (Michael Jordan, Tyronn Lue) have no cached photo, so they are mentioned only, never shown.
Allen Iverson's photo: pinned Commons file (commons.PINNED). MAX_SECONDS = 90.
"""
MAX_SECONDS = 90
AI = "Allen Iverson"
SKIN = "#6b4430"
HAIR = "#15100c"

SRC = [
    {"id": "R1", "url": "https://basketball.realgm.com/player/Allen-Iverson/Summary/603", "cited": True, "tier": 1,
     "title": "RealGM: Allen Iverson",
     "excerpts": ["Born: Jun 7, 1975", "Hometown: Hampton, Virginia", "Height: 6-0 (183cm)", "High School: Bethel High School",
                  "Draft: 1996 NBA Draft, Round 1, Pick 1, Philadelphia Sixers", "MVP (2001), ROY (1997)", "11x All-Star"]},
    {"id": "N1", "url": "https://www.nba.com/news/archive-75-allen-iverson", "cited": True, "tier": 1,
     "title": "NBA.com: NBA 75, Allen Iverson",
     "excerpts": ["how a 6-footer could not only survive, but thrive", "the No. 1 pick of the 1996 NBA Draft",
                  "Iverson won Rookie of the Year (1997) and MVP (2001)", "Iverson led the league in scoring four times",
                  "averaging 23.5 points per game", "toughness as a prep state champion quarterback in football"]},
    {"id": "N2", "url": "https://www.nba.com/sixers/76ers-alumni/allen-iverson", "cited": True, "tier": 1,
     "title": "NBA.com / 76ers alumni: Allen Iverson",
     "excerpts": ["Iverson collected four scoring titles", "Iverson was named the 2000-01 NBA MVP",
                  "Iverson was inducted into the Naismith Memorial Basketball Hall of Fame in 2016",
                  "his jersey was retired to the rafters of The Center in 2014", "Selected as the first overall pick in the 1996",
                  "lost to the Lakers in five games"]},
    {"id": "W1", "url": "https://www.wsls.com/news/local/2025/02/25/allen-iverson-nba-hall-of-famer-and-sports-icon-from-hampton/", "cited": True, "tier": 1,
     "title": "WSLS: Allen Iverson, Hall of Famer from Hampton",
     "excerpts": ["Iverson was born on June 7, 1975, in Hampton.", "He was a star football and basketball player at Bethel High School",
                  "The Philadelphia 76ers drafted him first overall in 1996."]},
    {"id": "V1", "url": "https://vice.com/en/article/the-brief-brilliant-football-career-of-allen-iverson", "cited": True, "tier": 2,
     "title": "VICE: The brief, brilliant football career of Allen Iverson",
     "excerpts": ["coach Dennis Kozlowski moved him to quarterback", "Bethel won the 1992 Virginia state football championship, beating E.C. Glass 27-0",
                  "he later led Bethel to a basketball state title"]},
    {"id": "G1", "url": "https://hoyapedia.georgetown.edu/node/233", "cited": True, "tier": 1,
     "title": "Georgetown University (Hoyapedia): Allen Iverson",
     "excerpts": ["Allen Iverson played for the Hoyas men's basketball team from 1994-1996.",
                  "Coach John Thompson Jr. decided to sign Iverson.", "as a sophomore he averaged 25 points per game",
                  "averaging 23.5 points per game and winning Rookie of the Year in 1996-97"]},
    {"id": "G2", "url": "https://hoyabasketball.com/players/a_iverson.htm", "cited": True, "tier": 2,
     "title": "HoyaBasketball.com: Allen Iverson (1994-1996)", "excerpts": ["1995-96: 25.0 points per game", "1994-95: 20.4"]},
    {"id": "B1", "url": "https://www.nbcsports.com/nba/news/allen-iverson-michael-jordan-crossover-rookie-1997-20-year-anniversary-76ers-sixers-bulls-video", "cited": True, "tier": 1,
     "title": "NBC Sports: Iverson's crossover on Jordan, 20 years later",
     "excerpts": ["on March 12, 1997, it was one single play against Chicago Bulls great Michael Jordan",
                  "While Chicago took home a win that day, 108-104, it was Iverson who scored 37 points on 15-of-23 shooting."]},
    {"id": "F1", "url": "https://www.nba.com/news/history-finals-moments-allen-iverson-crossover-2001", "cited": True, "tier": 1,
     "title": "NBA.com: Finals moments, Iverson 2001",
     "excerpts": ["Iverson finished the game with 48 points as the Sixers won in overtime, 107-101.",
                  "Iverson then took an exaggerated step over Lue on his way back up the court.",
                  "The Lakers then won four straight games to win the title"]},
    {"id": "F2", "url": "https://www.inquirer.com/sixers/sixers-2001-nba-finals-allen-iverson-tyronn-lue-step-over-lakers-20200503.html", "cited": True, "tier": 1,
     "title": "Philadelphia Inquirer: the 2001 Finals step-over",
     "excerpts": ["With Allen Iverson scoring 48 points, the Sixers scored a 107-101 overtime win over the Lakers on June 6, 2001.",
                  "In deliberate fashion, Iverson stepped over Lue", "won the next four games to earn their second straight NBA title"]},
    {"id": "H1", "url": "https://abc7.com/post/solidified-allen-iverson-shaquille-oneal-yao-ming-inducted-into-hof/1505920/", "cited": True, "tier": 1,
     "title": "ABC7 / AP (Sept 10, 2016): Iverson, Shaq, Yao inducted into Hall of Fame",
     "excerpts": ["\"It was my Mike. It was my idol, my hero.\"",
                  "\"I want to thank Biggie Smalls, Redman, Jadakiss, Tupac and Michael Jackson for being my theme music throughout my career.\""]},
    {"id": "H2", "url": "https://www.cbsnews.com/amp/news/allen-iverson-yao-ming-shaq-lead-2016-basketball-hall-of-fame-class", "cited": True, "tier": 1,
     "title": "CBS News: Iverson, Yao, Shaq lead 2016 Hall of Fame class",
     "excerpts": ["2016 class", "named rookie of the year in 1996-97"]},
    {"id": "J1", "url": "https://www.si.com/si-wire/2014/03/02/philadelphia-76ers-retire-allen-iversons-number", "cited": True, "tier": 1,
     "title": "SI (March 2, 2014): 76ers retire Allen Iverson's number", "excerpts": ["culminated in the retiring of his No. 3 jersey"]},
    {"id": "J2", "url": "https://thescore.com/nba/news/443079", "cited": True, "tier": 1,
     "title": "theScore: 76ers retire Allen Iverson's No. 3 jersey", "excerpts": ["After his speech, it was time to raise No. 3."]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def blk(section, beat, kicker, text, team, number, narration, claims, sfx="whoosh", extra=None):
    x = {"hair": HAIR, **(extra or {})}
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "blocky3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": AI, "team": team, "number": number, "skin": SKIN, "extra": x}},
            "claims": claims}


def card(section, kicker, text, narration, claims, sfx="pop", players=None):
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "hype_text", "camera": "none", "kicker": kicker, "text": text, "chart": {"players": players or []}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Allen Iverson", "logline": "Six feet tall, from Hampton to the MVP.",
    "format": "storyline", "mood": "hype", "narrated": True,
    "look": {"team": "76ers", "watermark": "3"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        blk("hook", "hook", "Age 0 → 41", "IMAGINE YOU'RE A.I.", "76ers", 3,
            "Imagine you're Allen Iverson. Six feet tall, four scoring titles, and you cross over Michael Jordan.",
            [c("Iverson is listed at 6-0", "R1", "N1"), c("He won four scoring titles", "N1", "N2"),
             c("He crossed over Michael Jordan on March 12, 1997", "B1")], sfx="boom"),
        blk("age0", "born", "Age 0 · June 7, 1975", "BORN IN HAMPTON", "", None,
            "Age zero. Born in Hampton, Virginia, June seventh, 1975.",
            [c("Iverson was born June 7, 1975 in Hampton, Virginia", "W1", "R1")], sfx="pop", extra={"noPalms": True}),
        blk("bethel", "trophy", "Age 17 · Bethel High", "STATE CHAMP", "", None,
            "Age seventeen, Bethel High. You're the quarterback, and you win a state title. Then you win one in basketball too.",
            [c("Iverson played quarterback at Bethel High and won the 1992 Virginia state football title", "V1", "N1"),
             c("He also led Bethel to a basketball state title", "V1"), c("He starred in football and basketball at Bethel", "W1")],
            sfx="ding", extra={"paint": "#1d2a44", "sb": ["BETHEL", "STATE CHAMPS"]}),
        blk("hoyas", "micdrop", "Ages 19–20 · Georgetown", "THE HOYAS", "", None,
            "Then Georgetown. Coach John Thompson signs you. As a sophomore, you drop twenty-five a game.",
            [c("Iverson played at Georgetown from 1994 to 1996 for coach John Thompson, who signed him", "G1"),
             c("He averaged 25 points per game as a sophomore (1995-96)", "G1", "G2")],
            extra={"sb": ["HOYAS", "25 PPG"], "pop": "25 A GAME"}),
        blk("draft", "draft", "Age 21 · 1996 draft", "PICK 1", "76ers", 3,
            "1996 draft. Pick number one. Philadelphia.",
            [c("Philadelphia drafted Iverson first overall in 1996", "R1", "N1", "N2", "W1")],
            extra={"year": "1996", "pick": "PICK 1", "by": "NO. 1 OVERALL", "to": "TO PHILLY", "notrade": True, "claw": False}),
        blk("rookie", "trophy", "Age 21 · March 12, 1997", "ANKLES: GONE", "76ers", 3,
            "Rookie year, you cross over your idol, Michael Jordan, and drop thirty-seven. Ankles? Gone. "
            "Twenty-three point five a game. Rookie of the Year.",
            [c("On March 12, 1997, as a rookie, Iverson crossed over Michael Jordan and scored 37 points", "B1"),
             c("Iverson called Jordan his idol", "H1"),
             c("He averaged 23.5 points as a rookie and won 1996-97 Rookie of the Year", "N1", "G1", "R1", "H2")],
            sfx="boom", extra={"paint": "#006bb6", "sb": ["ROOKIE YEAR", "23.5 PPG"]}),
        blk("mvp", "oscar", "Age 25 · 2001", "MVP", "", None,
            "Then you just keep cooking. Four scoring titles. And in 2001, you're the league MVP.",
            [c("Iverson won four scoring titles", "N1", "N2"), c("He was the 2000-01 NBA MVP", "N2", "N1", "R1")], sfx="riser",
            extra={"big": "MVP", "small": "2000-01 SEASON", "jacket": "#006bb6"}),
        blk("finals", "micdrop", "Age 25 · June 6, 2001", "48 IN THE FINALS", "76ers", 3,
            "Finals, game one, against the Lakers. Forty-eight points, an overtime win... and that step-over. "
            "The Lakers win the next four, but that night is yours.",
            [c("Iverson scored 48 in Game 1 of the 2001 Finals, a 107-101 overtime win over the Lakers", "F1", "F2"),
             c("Iverson stepped over Tyronn Lue in that game", "F1", "F2"),
             c("The Lakers won the next four games to take the series", "F1", "F2", "N2")], sfx="boom",
            extra={"sb": ["FINALS G1", "48 PTS"], "pop": "STEP-OVER"}),
        blk("jersey", "banners", "Age 38 · March 2014", "NO. 3 FOREVER", "76ers", None,
            "2014. Philly hangs your number three in the rafters.",
            [c("The 76ers retired Iverson's No. 3 jersey in 2014", "J1", "J2", "N2")], sfx="riser", extra={"numbers": [3], "sb": ["FOREVER", "NO. 3"]}),
        blk("hof", "oscar", "Age 41 · 2016", "HALL OF FAMER", "", None,
            "2016. The Hall of Fame. And in your speech, you thank Biggie, Tupac and Michael Jackson for being your theme music. Different breed.",
            [c("Iverson was inducted into the Hall of Fame in 2016", "N2", "H1", "H2"),
             c("In his speech he thanked Biggie Smalls, Tupac and Michael Jackson, among others, for being his theme music", "H1")],
            sfx="riser", extra={"big": "HALL OF FAME", "small": "CLASS OF 2016", "jacket": "#006bb6"}),
        card("question", "Your call", "BEST LITTLE GUY EVER?",
             "Pound for pound, the best little guy ever? A.I., or someone else? Drop it below.", [], players=[AI]),
    ],
    "engagement_question": "Pound for pound, the best little guy ever: Allen Iverson or someone else?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [AI]
META = {
    "title": "Imagine You're Allen Iverson 🏀🔥",
    "description": ("Allen Iverson's life, one age at a time: Hampton, a state title at quarterback, Georgetown, the No. 1 pick, "
                    "crossing over Michael Jordan as a rookie, four scoring titles, the 2001 MVP, 48 in Finals Game 1, No. 3 in the rafters "
                    "and the Hall of Fame. Best little guy ever? 👇\n\n"
                    "Facts from NBA.com, RealGM, Georgetown University, NBC Sports, the Philadelphia Inquirer, AP/ABC7, SI, CBS News.\n"
                    "Music: Frédéric Chopin, Nocturne Op. 9 No. 2.\n\n"
                    "#NBA #AllenIverson #76ers #Sixers #Shorts"),
    "tags": ["Allen Iverson", "The Answer", "76ers", "Sixers", "Georgetown", "Hampton", "MVP", "NBA"],
}
