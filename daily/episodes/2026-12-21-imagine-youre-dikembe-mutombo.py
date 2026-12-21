"""MONDAY Dec 21, 2026: "Imagine you're Dikembe Mutombo" (written today by the daily run).
Queue: Ben Wallace's pinned Commons photo failed to download today; Dikembe Mutombo (next in the queue) downloaded and
is cached (Keith Allison, CC BY-SA 2.0). Every fact fetched Dec 21, 2026 (RealGM, NBA.com, CBS Sports, SI, AP via
ABC News, theScore, NCAA, The Hoya, Land of Basketball, Chronicle of Philanthropy, TMZ). Only beats whose camera
showed the face badge on Dec 19-20 are used (hook, born, trophy, micdrop, draft, oscar). His death (2024, brain
cancer) is told calmly, sfx "", no slang. Other real players (John Thompson as coach, Hakeem, Wemby) are not drawn
in 3D; Hakeem and Wemby appear only as licensed photo badges on the final question card.
"""
MAX_SECONDS = 90
DM = "Dikembe Mutombo"
SKIN = "#3b2416"
HAIR = "#141414"

SRC = [
    {"id": "RG", "url": "https://basketball.realgm.com/player/wd/Summary/184", "cited": True, "tier": 1,
     "title": "RealGM: Dikembe Mutombo",
     "excerpts": ["Born: Jun 25, 1966", "Hometown: Kinshasa, Democratic Republic of the Congo",
                  "1991 NBA Draft, Round 1, Pick 4, Denver Nuggets", "Defensive Player of the Year (1995, 1997, 1998, 2001)",
                  "#55 retired by ATL", "#55 retired by DEN", "Career blocks: 3,289"]},
    {"id": "NB", "url": "https://www.nba.com/news/dikembe-mutombo-passes-away", "cited": True, "tier": 1,
     "title": "NBA.com / AP: Dikembe Mutombo passes away",
     "excerpts": ["passed away today at the age of 58 from brain cancer", "went into the Hall of Fame in 2015",
                  "Mutombo is one of three players to win the NBA's Defensive Player of the Year four times.",
                  "the playful finger wag at opponents"]},
    {"id": "CS", "url": "https://www.cbssports.com/nba/news/dikembe-mutombo-dies-at-58-hall-of-famer-legendary-nba-shot-blocker-battled-brain-cancer",
     "cited": True, "tier": 1, "title": "CBS Sports: Mutombo dies at 58",
     "excerpts": ["has died at the age of 58 from brain cancer", "was born in the Democratic Republic of the Congo",
                  "the Denver Nuggets picked him No. 4 overall in the 1991 NBA Draft",
                  "Mutombo won four Defensive Player of the Year awards", "His 3,289 blocks rank second all-time in NBA history.",
                  "His signature celebration after blocking a shot was the finger wag, shaking an index finger at the shooter.",
                  "Denver's legendary upset over the Seattle Supersonics in 1994"]},
    {"id": "SI", "url": "https://www.si.com/nba/dikembe-mutombo-dies-at-58", "cited": True, "tier": 1,
     "title": "SI: Basketball legend Dikembe Mutombo dies at 58",
     "excerpts": ["moved to the United States when he was 21 to attend Georgetown",
                  "was convinced by legendary coach John Thompson to join the basketball team",
                  "opened a hospital in his hometown of Kinshasa in 2007", "signature finger wag",
                  "was inducted into the Hall of Fame in 2015", "four Defensive Player of the Year awards",
                  "He was the fourth pick in the 1991 NBA draft by the Denver Nuggets"]},
    {"id": "AB", "url": "https://abcnews.go.com/Sports/wireStory/dikembe-mutombo-hall-fame-player-tireless-advocate-dies-114353087",
     "cited": True, "tier": 1, "title": "AP via ABC News: Mutombo dies at 58",
     "excerpts": ["dies at 58 from brain cancer", "inducted in 2015", "won Defensive Player of the Year four times",
                  "one of three, with Rudy Gobert and Ben Wallace", "finger wag"]},
    {"id": "CC", "url": "https://www.cbssports.com/college-basketball/news/dikembe-mutombo-dies-at-58-integral-part-of-georgetowns-legacy-of-big-men-was-larger-than-life",
     "cited": True, "tier": 1, "title": "CBS Sports: Mutombo, integral part of Georgetown's legacy",
     "excerpts": ["attended Georgetown on academic scholarship with intentions of becoming a doctor",
                  "After arriving at Georgetown in 1987"]},
    {"id": "NC", "url": "https://www.ncaa.org/stories/media-center-dikembe-mutombo-honored-with-ncaa-theodore-roosevelt-award-for-a-life-spent-serving-others/",
     "cited": True, "tier": 1, "title": "NCAA: Mutombo honored with Theodore Roosevelt Award",
     "excerpts": ["In 1987, he arrived on campus on an academic scholarship, with no aspirations to play basketball",
                  "drew him in with its premedical program",
                  "In 2007, the Biamba Marie Mutombo Hospital, named after Mutombo's mother, opened its doors"]},
    {"id": "HY", "url": "https://thehoya.com/sports/dikembe-mutombos-life-after-basketball/", "cited": True, "tier": 2,
     "title": "The Hoya: Dikembe Mutombo's life after basketball",
     "excerpts": ["Named for Mutombo's late mother, the $29 million Biamba Marie Mutombo Hospital",
                  "In 2007, the Mutombo Foundation built a general hospital in Kinasha, the DRC capital."]},
    {"id": "TZ", "url": "https://www.tmz.com/2022/07/24/dikembe-mutombo-dikembe-mutombo-blessed-15-years-after-opening-congo-hospital-1-million-helped/",
     "cited": True, "tier": 2, "title": "TMZ: Mutombo 15 years after opening Congo hospital",
     "excerpts": ["opened the Biamba Marie Mutombo Hospital in honor of his mother back in 2007"]},
    {"id": "CP", "url": "https://www.philanthropy.com/news/nba-player-gives-15-million-to-hospital-in-congo/", "cited": True, "tier": 2,
     "title": "Chronicle of Philanthropy: NBA player gives $15 million to hospital in Congo",
     "excerpts": ["named the Biamba Marie Mutombo Hospital and Research Center after the basketball star's mother",
                  "is located near Kinshasa, the capital"]},
    {"id": "NH", "url": "https://www.nba.com/news/history-top-moments-nuggets-stun-sonics-1994", "cited": True, "tier": 1,
     "title": "NBA.com: Top moments, Nuggets stun Sonics in 1994",
     "excerpts": ["no No. 8 seed had ever beaten a No. 1 seed since the NBA adopted its current playoff format in 1984",
                  "Denver edged Seattle 98-94 in overtime.",
                  "Mutombo grabbed the last rebound and fell to the floor, a look of sheer joy on his face"]},
    {"id": "TS", "url": "https://thescore.com/nba/news/1970045", "cited": True, "tier": 1,
     "title": "theScore: '94 Nuggets shock SuperSonics to make history",
     "excerpts": ["no top-ranked team had ever fallen to a No. 8 seed in the playoff format in use at the time",
                  "the 1994 first-round matchup between the top-seeded Seattle SuperSonics and the No. 8 seed",
                  "a crying Mutombo falling to the Sonics' court after Game 5, holding the ball triumphantly above his head"]},
    {"id": "LB", "url": "https://www.landofbasketball.com/nba_players/dikembe_mutombo.htm", "cited": True, "tier": 2,
     "title": "Land of Basketball: Dikembe Mutombo",
     "excerpts": ["Defensive Player of the Year: 1994-95, 1996-97, 1997-98, 2000-01",
                  "Inducted into the Naismith Memorial Basketball Hall of Fame as a player in 2015.", "Career blocks: 3,289"]},
    {"id": "LR", "url": "https://www.landofbasketball.com/nba_players_rankings/all_time/dikembe_mutombo.htm", "cited": True, "tier": 2,
     "title": "Land of Basketball: Mutombo all-time rankings", "excerpts": ["2nd in blocks (3,289 blk)"]},
    {"id": "NR", "url": "https://www.nba.com/news/denver-nuggets-retire-dikembe-mutombos-number", "cited": True, "tier": 1,
     "title": "NBA.com (Oct 2016): Nuggets retire Mutombo's number",
     "excerpts": ["The Denver Nuggets retired the No. 55 jersey of finger-wagging, shot-blocker extraordinaire Dikembe Mutombo",
                  "Mutombo's number was retired by Atlanta last season."]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def blk(section, beat, kicker, text, team, number, narration, claims, sfx="whoosh", extra=None):
    x = {"hair": HAIR, **(extra or {})}
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "blocky3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": DM, "team": team, "number": number, "skin": SKIN, "extra": x}},
            "claims": claims}


def card(section, kicker, text, narration, claims, sfx="pop", players=None):
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "hype_text", "camera": "none", "kicker": kicker, "text": text, "chart": {"players": players or []}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Dikembe Mutombo", "logline": "From Kinshasa to Georgetown to the finger wag.",
    "format": "storyline", "mood": "hype", "narrated": True,
    "look": {"team": "Nuggets", "watermark": "55"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        blk("hook", "hook", "Kinshasa → Hall of Fame", "IMAGINE YOU'RE MUTOMBO", "Nuggets", 55,
            "Imagine you're Dikembe Mutombo. Four Defensive Player of the Year awards, and the second-most blocks ever. No cap.",
            [c("Mutombo won Defensive Player of the Year four times", "NB", "CS", "RG", "SI"),
             c("His 3,289 blocks rank second all-time", "CS", "LR")], sfx="boom"),
        blk("born", "born", "1966", "BORN IN KINSHASA", "", None,
            "Start at zero. Born in Kinshasa, Congo, in 1966.",
            [c("Mutombo was born in 1966 in Kinshasa, Democratic Republic of the Congo", "RG", "CS", "SI")], sfx="pop"),
        blk("georgetown", "oscar", "1987", "GEORGETOWN", "", None,
            "1987. You come to Georgetown on an academic scholarship. The plan? Become a doctor. "
            "Then coach John Thompson talks you onto the basketball team.",
            [c("He arrived at Georgetown in 1987 on an academic scholarship", "CC", "NC"),
             c("He intended to become a doctor", "CC", "NC"),
             c("Coach John Thompson convinced him to join the basketball team", "SI")],
            extra={"big": "GEORGETOWN", "small": "PRE-MED", "jacket": "#041e42"}),
        blk("draft", "draft", "1991", "PICK 4", "Nuggets", 55,
            "1991 draft. Denver takes you fourth overall.",
            [c("Denver drafted Mutombo fourth overall in 1991", "RG", "CS", "SI")],
            extra={"year": "1991", "pick": "PICK 4", "by": "DENVER", "notrade": True, "to": "TO DENVER", "claw": False}),
        blk("upset", "trophy", "May 1994", "8 BEATS 1", "Nuggets", 55,
            "1994. Your eighth-seeded Nuggets against top-seeded Seattle. No eighth seed had ever won that matchup... "
            "until you. You hit the floor, hugging the ball.",
            [c("In 1994, eighth-seeded Denver beat top-seeded Seattle in the first round", "NH", "TS", "CS"),
             c("No No. 8 seed had beaten a No. 1 seed in that playoff format before", "NH", "TS"),
             c("Mutombo fell to the floor holding the ball after the clinching game", "NH", "TS")],
            sfx="ding", extra={"sb": ["1ST ROUND", "UPSET"]}),
        blk("dpoy", "micdrop", "1995 · 1997 · 1998 · 2001", "4X DPOY", "Hawks", 55,
            "Then the awards pile up. Defensive Player of the Year in 1995, 1997, 1998 and 2001. "
            "Only three players ever won four.",
            [c("He won DPOY in 1995, 1997, 1998 and 2001", "RG", "LB"),
             c("He is one of three players with four DPOY awards", "NB", "AB")],
            sfx="boom", extra={"sb": ["DEFENSE", "4X DPOY"], "pop": "4X DPOY"}),
        blk("wag", "oscar", "Every block", "THE FINGER WAG", "", None,
            "And every block came with a receipt: the finger wag, right at the shooter. Absolute menace.",
            [c("After blocking a shot, Mutombo wagged his index finger at the shooter", "CS", "NB", "SI")],
            sfx="whoosh", extra={"big": "FINGER WAG", "small": "NOT TODAY", "jacket": "#e03a3e"}),
        blk("blocks", "trophy", "Career", "3,289 BLOCKS", "Hawks", 55,
            "By the end? Three thousand, two hundred eighty-nine blocks. Second-most in NBA history. Different breed.",
            [c("Mutombo had 3,289 career blocks", "CS", "RG", "LB"),
             c("That ranks second all-time", "CS", "LR")],
            sfx="boom", extra={"sb": ["ALL-TIME", "NO. 2"]}),
        blk("hospital", "oscar", "2007 · Kinshasa", "A HOSPITAL FOR HOME", "", None,
            "But the biggest save came off the court. In 2007, you open a hospital back home in Kinshasa, named after your mom.",
            [c("In 2007 Mutombo opened a hospital in Kinshasa", "SI", "HY", "NC", "TZ"),
             c("The Biamba Marie Mutombo Hospital is named after his mother", "NC", "HY", "TZ", "CP")],
            sfx="riser", extra={"big": "HOSPITAL", "small": "KINSHASA 2007", "jacket": "#1b5e20"}),
        blk("hof", "trophy", "2015", "HALL OF FAME", "Nuggets", 55,
            "2015. The Hall of Fame. Denver and Atlanta both retire your fifty-five.",
            [c("Mutombo was inducted into the Hall of Fame in 2015", "NB", "SI", "AB", "LB"),
             c("Denver and Atlanta both retired his No. 55", "RG", "NR")],
            sfx="ding", extra={"sb": ["CLASS OF", "2015"]}),
        blk("tribute", "oscar", "1966 – 2024", "REMEMBERED", "", None,
            "In 2024, Mutombo died of brain cancer. He was fifty-eight. A giant on the court, and off it.",
            [c("Mutombo died in 2024 of brain cancer at age 58", "NB", "CS", "AB")],
            sfx="", extra={"big": "1966 - 2024", "small": "DIKEMBE MUTOMBO", "jacket": "#111111"}),
        card("question", "Your call", "BEST SHOT-BLOCKER EVER?",
             "So, the best shot-blocker ever? Mutombo, Hakeem, or Wemby? Drop it below.", [],
             players=[DM, "Hakeem Olajuwon", "Victor Wembanyama"]),
    ],
    "engagement_question": "Best shot-blocker ever: Mutombo, Hakeem or Wemby?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [DM]
META = {
    "title": "Imagine You're Dikembe Mutombo ☝️🏀",
    "description": ("Dikembe Mutombo's life, one chapter at a time: born in Kinshasa, Georgetown on an academic scholarship "
                    "with plans to be a doctor, pick 4 in 1991, the 1994 eight-over-one upset of Seattle, four Defensive "
                    "Player of the Year awards, the finger wag, 3,289 blocks (second all-time), a hospital in Kinshasa named "
                    "after his mother, the 2015 Hall of Fame and No. 55 retired in Denver and Atlanta. Best shot-blocker ever: "
                    "Mutombo, Hakeem or Wemby? 👇\n\n"
                    "Facts from RealGM, NBA.com, CBS Sports, SI, AP, theScore, NCAA, The Hoya, Land of Basketball; "
                    "checked Dec 21, 2026.\n"
                    "Music: Frédéric Chopin, Nocturne Op. 9 No. 2.\n\n"
                    "#NBA #DikembeMutombo #Nuggets #Hawks #Shorts"),
    "tags": ["Dikembe Mutombo", "Mutombo", "finger wag", "Nuggets", "Hawks", "Georgetown", "Defensive Player of the Year", "NBA"],
}
