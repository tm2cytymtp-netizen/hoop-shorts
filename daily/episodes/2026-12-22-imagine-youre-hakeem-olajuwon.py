"""TUESDAY Dec 22, 2026: "Imagine you're Hakeem Olajuwon" (written today by the daily run).
Queue: Ben Wallace still has no cached photo; Mutombo was posted Dec 21; Hakeem Olajuwon is next and his photo is cached
(public domain, 1984 San Angelo Standard-Times, cropped). Every fact fetched Dec 22, 2026 (NBA.com legends profile, NBA.com
Rockets championships, ESPN bio, BlackPast, KPRC Click2Houston, SI). Only face-safe beats (hook, born, oscar, draft,
micdrop, trophy). Other real players (Jordan) are only said, not drawn; Mutombo/Wemby appear as photo badges on the card.
"""
MAX_SECONDS = 90
HO = "Hakeem Olajuwon"
SKIN = "#3a2418"
HAIR = "#141414"

SRC = [
    {"id": "NL", "url": "https://www.nba.com/history/legends/profiles/hakeem-olajuwon", "cited": True, "tier": 1,
     "title": "NBA.com Legends profile: Hakeem Olajuwon",
     "excerpts": ["parents owned a cement business in Lagos", "soccer goalkeeper and handball player",
                  "began playing basketball at the late age of 15", "Phi Slamma Jamma",
                  "Houston won a coin flip with Portland and took Olajuwon first; Michael Jordan went third to Chicago",
                  "became the first player to be named MVP, Defensive Player of the Year and Finals MVP in the same season",
                  "captured its second consecutive title", "Dream Shake",
                  "inducted into the Naismith Memorial Basketball Hall of Fame in 2008",
                  "The Rockets retired No. 34 on Nov. 9, 2002"]},
    {"id": "KP", "url": "https://www.click2houston.com/features/2023/01/21/60-things-to-know-about-hakeem-olajuwon",
     "cited": True, "tier": 2, "title": "KPRC Click2Houston: 60 things to know about Hakeem Olajuwon",
     "excerpts": ["Olajuwon was born in Nigeria on Jan. 21, 1963.", "played soccer and team handball in Lagos, Nigeria",
                  "Olajuwon was unfamiliar with basketball until age 15.",
                  "a member of Phi Slama Jama, a group of celebrated players that were known for dunking",
                  "He was picked ahead of Michael Jordan in the NBA Draft.",
                  "named League MVP, Finals MVP and Defensive player of the year all in the same year",
                  "when the Rockets won the NBA finals in 1994 and 1995",
                  "Olajuwon's signature move was known as the 'Dream Shake,' a series of feints, spins, and drop steps.",
                  "He remains the all-time top blocker in the NBA with 3,830 blocked shots.",
                  "inducted into the Naismith Memorial Basketball Hall of Fame in 2008",
                  "The Rockets retired Olajuwon's No. 34 in November 2002."]},
    {"id": "ES", "url": "https://www.espn.com/nba/player/bio/_/id/619/hakeem-olajuwon", "cited": True, "tier": 1,
     "title": "ESPN: Hakeem Olajuwon bio",
     "excerpts": ["Birthdate 1/21/1963", "Birthplace Lagos, Nigeria", "College Houston", "1984: Rd 1, Pk 1 (HOU)",
                  "MVP (1994)", "2x Finals MVP (1994, 1995)", "2x Defensive Player of the Year (1993, 1994)"]},
    {"id": "BP", "url": "https://new.blackpast.org/gah/olajuwon-hakeem-1963", "cited": True, "tier": 2,
     "title": "BlackPast: Hakeem Olajuwon (1963- )",
     "excerpts": ["Olajuwon was born in Lagos, Nigeria, in January 1963",
                  "playing mostly soccer but changed his focus to basketball at the age of 15",
                  "the years he spent playing goalkeeper on the soccer field paid off later",
                  "he moved to Texas in 1980 to attend the University of Houston",
                  "He was the overall number one pick by the Houston Rockets",
                  "the only player in history to win the league's MVP, defensive player of the year, and the NBA Finals MVP in the same season",
                  "back-to-back NBA championships in 1994 and 1995",
                  "the NBA's all-time shot blocking leader, with 3,830 over his career",
                  "In 2008 he was inducted into the Basketball Hall of Fame."]},
    {"id": "RC", "url": "https://www.nba.com/news/houston-rockets-nba-championships", "cited": True, "tier": 1,
     "title": "NBA.com: Houston Rockets NBA championships",
     "excerpts": ["A trip to the NBA finals was met with a matchup against the Knicks.",
                  "Olajuwon was named Finals MVP", "They swept the Magic", "named Finals MVP again"]},
    {"id": "SI", "url": "https://www.si.com/nba/rockets/news/today-in-rockets-history-hakeem-olajuwon-wins-league-mvp-honors",
     "cited": True, "tier": 1, "title": "SI Inside The Rockets: Olajuwon wins league MVP",
     "excerpts": ["Olajuwon officially took the honor during the 1993-94 season",
                  "his second consecutive Defensive Player of the Year", "his first of two Finals MVP awards",
                  "Winning the 1994 Finals in a seven-game series against the New York Knicks",
                  "leading the Rockets to their first championship in team history"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def blk(section, beat, kicker, text, team, number, narration, claims, sfx="whoosh", extra=None):
    x = {"hair": HAIR, **(extra or {})}
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "blocky3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": HO, "team": team, "number": number, "skin": SKIN, "extra": x}},
            "claims": claims}


def card(section, kicker, text, narration, claims, sfx="pop", players=None):
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "hype_text", "camera": "none", "kicker": kicker, "text": text, "chart": {"players": players or []}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Hakeem Olajuwon", "logline": "From a Lagos soccer goal to the Dream Shake.",
    "format": "storyline", "mood": "hype", "narrated": True,
    "look": {"team": "Rockets", "watermark": "34"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        blk("hook", "hook", "Lagos → Hall of Fame", "IMAGINE YOU'RE HAKEEM", "Rockets", 34,
            "Imagine you're Hakeem Olajuwon. Two rings, and still the most blocks in NBA history. Different breed.",
            [c("Olajuwon won NBA titles in 1994 and 1995", "KP", "BP", "NL"),
             c("He is the NBA's all-time blocks leader", "KP", "BP")], sfx="boom"),
        blk("born", "born", "1963", "BORN IN LAGOS", "", None,
            "Start at zero. Born in Lagos, Nigeria, in 1963.",
            [c("Olajuwon was born in Lagos, Nigeria, in January 1963", "ES", "BP", "KP")], sfx="pop"),
        blk("keeper", "oscar", "Lagos", "SOCCER GOALIE", "", None,
            "Basketball? Not yet. You're a soccer goalkeeper and a handball player. "
            "You don't really pick up a basketball until you're fifteen.",
            [c("He played soccer as a goalkeeper and played handball", "NL", "BP", "KP"),
             c("He began playing basketball at 15", "NL", "KP", "BP")],
            extra={"big": "GOALKEEPER", "small": "AGE 15: HOOPS", "jacket": "#008751"}),
        blk("houston", "oscar", "1980", "UNIVERSITY OF HOUSTON", "", None,
            "1980. You move to Texas for the University of Houston. "
            "Your team dunks so much they get a nickname: Phi Slama Jama. Cooking.",
            [c("He moved to Texas in 1980 to attend the University of Houston", "BP", "ES"),
             c("Houston's team was known as Phi Slama Jama for dunking", "NL", "KP")],
            extra={"big": "PHI SLAMA JAMA", "small": "HOUSTON", "jacket": "#c8102e"}),
        blk("draft", "draft", "1984", "PICK 1", "Rockets", 34,
            "1984 draft. The Rockets take you first overall. Michael Jordan? He goes third.",
            [c("Houston took Olajuwon first overall in 1984", "ES", "BP", "NL"),
             c("Michael Jordan went third in that draft", "NL", "KP")],
            extra={"year": "1984", "pick": "PICK 1", "by": "HOUSTON", "notrade": True, "to": "TO HOUSTON", "claw": False}),
        blk("shake", "oscar", "Signature move", "THE DREAM SHAKE", "", None,
            "Then you invent a move: the Dream Shake. Feints, spins, drop steps. Defenders? Frozen.",
            [c("His signature move was the Dream Shake: feints, spins and drop steps", "KP", "NL")],
            extra={"big": "DREAM SHAKE", "small": "FEINT · SPIN · DROP", "jacket": "#ce1141"}),
        blk("triple", "micdrop", "1993-94", "MVP · DPOY · FINALS MVP", "Rockets", 34,
            "Now 1994. League MVP. Defensive Player of the Year. Finals MVP. "
            "The first player ever to win all three in the same season.",
            [c("In 1993-94 he won MVP, Defensive Player of the Year and Finals MVP", "NL", "KP", "ES", "SI"),
             c("He was the first player to win all three in the same season", "NL", "BP")],
            sfx="boom", extra={"sb": ["1994", "MVP X3"], "pop": "MVP X3"}),
        blk("ring1", "trophy", "June 1994", "RING 1", "Rockets", 34,
            "And the ring? Seven games against the Knicks. Houston's first title ever.",
            [c("Houston beat the Knicks in seven games in the 1994 Finals", "SI", "RC"),
             c("It was the Rockets' first championship", "SI", "NL")],
            sfx="ding", extra={"sb": ["CHAMPS", "1994"]}),
        blk("ring2", "trophy", "1995", "RING 2", "Rockets", 34,
            "1995? Do it again. Sweep Orlando. Finals MVP again. Back to back.",
            [c("Houston swept the Magic in the 1995 Finals", "RC"),
             c("Olajuwon was Finals MVP again in 1995", "RC", "ES"),
             c("Houston won back-to-back titles", "BP", "NL")],
            sfx="ding", extra={"sb": ["BACK TO", "BACK"]}),
        blk("blocks", "trophy", "Career", "3,830 BLOCKS", "Rockets", 34,
            "By the end? Three thousand, eight hundred thirty blocks. Number one, all time. No cap.",
            [c("Olajuwon had 3,830 career blocks", "KP", "BP"),
             c("That is the most in NBA history", "KP", "BP")],
            sfx="boom", extra={"sb": ["ALL-TIME", "NO. 1"]}),
        blk("hof", "trophy", "2008", "HALL OF FAME", "Rockets", 34,
            "Your thirty-four goes to the rafters in Houston. Then, in 2008, the Hall of Fame.",
            [c("The Rockets retired his No. 34 in 2002", "NL", "KP"),
             c("He was inducted into the Hall of Fame in 2008", "NL", "KP", "BP")],
            sfx="ding", extra={"sb": ["CLASS OF", "2008"]}),
        card("question", "Your call", "BEST DEFENSIVE BIG?",
             "So, the best defensive big ever? Hakeem, Mutombo, or Wemby? Drop it below.", [],
             players=[HO, "Dikembe Mutombo", "Victor Wembanyama"]),
    ],
    "engagement_question": "Best defensive big ever: Hakeem, Mutombo or Wemby?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [HO]
META = {
    "title": "Imagine You're Hakeem Olajuwon 🌪️🏀",
    "description": ("Hakeem Olajuwon's life, one chapter at a time: born in Lagos, a soccer goalkeeper who didn't start "
                    "basketball until 15, Phi Slama Jama at Houston, the No. 1 pick in 1984 (Jordan went third), the Dream "
                    "Shake, MVP + Defensive Player of the Year + Finals MVP in 1994, back-to-back titles, 3,830 blocks (most "
                    "ever), No. 34 retired and the 2008 Hall of Fame. Best defensive big ever: Hakeem, Mutombo or Wemby? 👇\n\n"
                    "Facts from NBA.com, ESPN, SI, BlackPast and KPRC Click2Houston; checked Dec 22, 2026.\n"
                    "Music: Frédéric Chopin, Nocturne Op. 9 No. 2.\n\n"
                    "#NBA #HakeemOlajuwon #Rockets #DreamShake #Shorts"),
    "tags": ["Hakeem Olajuwon", "Hakeem", "Dream Shake", "Rockets", "Phi Slama Jama", "MVP", "NBA"],
}
