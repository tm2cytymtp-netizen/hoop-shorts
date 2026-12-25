"""FRIDAY Dec 25, 2026 (Christmas): "Imagine you're LeBron James" in the owner-approved TOY style, MYSTERY + PLOT TWIST format.
All facts fetched Dec 25, 2026. Bronny James has no licensed photo in the repo, so he is spoken about but never drawn.
"""
MAX_SECONDS = 90
ST = "LeBron James"
SKIN = "#6f452e"
TEAM = "Cavaliers"

SRC = [
    {"id": "ES", "url": "https://africa.espn.com/nba/story/_/id/9825052/how-lebron-james-life-changed-fourth-grade-espn-magazine", "cited": True, "tier": 1,
     "title": "ESPN The Magazine: how LeBron James' life changed in fourth grade",
     "excerpts": ["missed nearly 100 days of school", "He took his first handoff for the East Dragons 80 yards from scrimmage for a touchdown",
                  "Frank Walker suggested that James live with him", "He didn't miss another day of school that year"]},
    {"id": "AN", "url": "https://andscape.com/features/can-lebron-deliver/", "cited": True, "tier": 1, "title": "Andscape: Can LeBron deliver?",
     "excerpts": ["In the fourth grade, he missed almost 100 days of school", "moved from apartment to apartment and couch to couch",
                  "After the Walkers enrolled James at Portage Path Elementary, he didn't miss a day of fifth grade"]},
    {"id": "74", "url": "https://www.the74million.org/article/jordan-what-lebron-james-can-teach-us-about-chronic-absenteeism-and-what-schools-can-do-about-it/",
     "cited": True, "tier": 2, "title": "The 74: LeBron James and chronic absenteeism", "excerpts": ["James missed 83 days in fourth grade"]},
    {"id": "BL", "url": "https://bleacherreport.com/articles/1876553-21-people-who-made-lebron-james-the-man-he-is-today", "cited": True, "tier": 2,
     "title": "Bleacher Report: 21 people who made LeBron James",
     "excerpts": ["he missed 82 out of 160 days of school that year", "Frank Walker also persuaded James to join his first rec-league basketball team"]},
    {"id": "FB", "url": "https://blogs.usafootball.com/blog/6201/lebron-james-as-a-high-school-football-player-this-kid-can-play-quarterback-he-can-play-it-all",
     "cited": True, "tier": 1, "title": "USA Football: LeBron James as a high school football player",
     "excerpts": ["42 passes for 752 yards and 11 touchdowns as a sophomore", "earned all-state honors",
                  "schools like Florida State, Ohio State, Notre Dame, Florida and USC"]},
    {"id": "NB", "url": "https://www.nba.com/player/2544/lebron_james/bio", "cited": True, "tier": 1, "title": "NBA.com: LeBron James bio",
     "excerpts": ["2003 R1 Pick 1", "four-time NBA Champion (2012, 2013, 2016, 2020)", "First Team All-State as a wide receiver in his sophomore year",
                  "the NBA's all-time leading scorer", "#23, Philadelphia 76ers"]},
    {"id": "WK", "url": "https://en.wikipedia.org/wiki/LeBron_James", "cited": True, "tier": 2, "title": "Wikipedia: LeBron James",
     "excerpts": ["Born December 30, 1984, in Akron, Ohio", "Frank Walker, a local youth football coach, introduced him to basketball when he was nine",
                  "first overall pick, straight out of high school", "signed with the 76ers in July 2026"]},
    {"id": "AB", "url": "https://www.goodmorningamerica.com/news/story/things-remember-lebrons-decision-24496033", "cited": True, "tier": 1,
     "title": "ABC News: things to remember about LeBron's Decision", "excerpts": ["burning their beloved James jerseys"]},
    {"id": "EH", "url": "https://africa.espn.com/nba/story/_/id/11210073/lebron-james-returns-home", "cited": True, "tier": 1,
     "title": "ESPN: LeBron James returns home (2014)", "excerpts": ["He won two titles", "four straight NBA Finals appearances with the Heat"]},
    {"id": "CR", "url": "https://www.nba.com/cavaliers/news/features/recap-warriors7-160619", "cited": True, "tier": 1,
     "title": "Cavaliers.com: Game 7 recap, June 19 2016",
     "excerpts": ["the first team in NBA history to win a Championship after trailing a series, 3-1", "the 73-win Warriors"]},
    {"id": "N1", "url": "https://www.nba.com/news/history-top-moments-cavaliers-erase-3-1-deficit-2016-finals", "cited": True, "tier": 1,
     "title": "NBA.com: Cavaliers erase 3-1 deficit", "excerpts": ["the first NBA team to erase a 3-1 Finals deficit", "chase-down block on Iguodala"]},
    {"id": "N2", "url": "https://www.nba.com/news/history-finals-moments-lebron-chasedown-block-2016", "cited": True, "tier": 1,
     "title": "NBA.com: LeBron's chasedown block", "excerpts": ["less than two minutes remaining, tied 89-89"]},
    {"id": "CK", "url": "https://www.cbssports.com/nba/news/lebron-james-passes-kareem-abdul-jabbar-to-become-nbas-all-time-leading-scorer",
     "cited": True, "tier": 1, "title": "CBS Sports: LeBron passes Kareem", "excerpts": ["Tuesday, February 7, 2023", "near 39-year run", "38,390 career points"]},
    {"id": "NP", "url": "https://www.npr.org/2023/02/07/1152839238/lebron-james-nba-scoring-record-kareem-abdul-jabbar", "cited": True, "tier": 1,
     "title": "NPR: LeBron breaks the NBA career scoring record", "excerpts": ["has stood for nearly 39 years", "38,387 points"]},
    {"id": "EF", "url": "https://global.espn.com/nba/story/_/id/41952303/lebron-bronny-make-history-take-court-together-lakers", "cited": True, "tier": 1,
     "title": "ESPN: LeBron, Bronny make history", "excerpts": ["the first father-son duo in NBA history to appear in a game together"]},
    {"id": "YG", "url": "https://sports.yahoo.com/nba/article/lebron-james-on-facing-son-bronny-on-christmas-ill-probably-take-my-christmas-gift-back-183725799.html",
     "cited": True, "tier": 1, "title": "Yahoo Sports: LeBron on facing Bronny on Christmas",
     "excerpts": ["I'll probably take my Christmas gift back from him that I gave him that morning", "first father-son duo to play together on Oct. 22, 2024"]},
    {"id": "IQ", "url": "https://www.inquirer.com/sixers/lebron-james-mind-the-game-christmas-day-bronny-lakers-20261222.html", "cited": True, "tier": 1,
     "title": "Philadelphia Inquirer: LeBron says he'll play the Grinch vs. Bronny", "excerpts": ["snatch it back like I'm the Grinch that day"]},
    {"id": "CP", "url": "https://clutchpoints.com/nba/philadelphia-76ers/76ers-news-lebron-james-ready-to-go-full-grinch-on-bronny-for-christmas",
     "cited": True, "tier": 2, "title": "ClutchPoints: LeBron ready to go full Grinch", "excerpts": ["snatch it back like I'm the Grinch that day"]},
    {"id": "SX", "url": "https://www.nba.com/sixers/news/sixers-at-lakers-christmas-game-preview-injury-report-and-how-to-watch-12-25-2026", "cited": True,
     "tier": 1, "title": "Sixers.com: Sixers at Lakers, Christmas Day 2026", "excerpts": ["Dec. 25, 5 p.m. ET, Crypto.com Arena", "signed with the Sixers in July"]},
    {"id": "FX", "url": "https://www.foxnews.com/outkick-sports/bronny-james-plays-coy-ahead-father-son-matchup-against-lebron-james-christmas-day",
     "cited": True, "tier": 2, "title": "Fox News: father-son matchup on Christmas Day", "excerpts": ["LeBron plays for Philadelphia, Bronny for the Lakers"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def toy(section, beat, kicker, text, narration, claims, extra=None, sfx="", team=TEAM, number=23):
    """One toy-style scene. Beats and their `extra` keys are listed in RUNBOOK.md. sfx is added on top of the scene's own sounds."""
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "toy3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": ST, "team": team, "number": number, "skin": SKIN, "extra": extra or {}}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're LeBron James", "logline": "The football kid who became basketball's top scorer, then met his own son on Christmas.",
    "format": "storyline", "mood": "hype", "narrated": True, "look": {"team": TEAM, "watermark": "23"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "pronunciations": {},
    "scenes": [
        toy("hook", "rule", "Guess who", "WHO ARE YOU?",
            "In this town, everybody plays basketball. You? You're the football kid! But stay for the plot twist.",
            [c("He played youth football before a football coach introduced him to basketball at nine", "WK", "ES", "BL")],
            {"mystery": True, "rule": ["IN THIS TOWN", "EVERYBODY HOOPS"], "crowd": {"prop": "ball"}, "kid": True}),
        toy("home", "home", "Akron, Ohio", "MOVING AGAIN",
            "Akron, Ohio. You and your mom keep moving. In fourth grade, you miss more than eighty days of school.",
            [c("He was raised in Akron by a single mother, moving from apartment to apartment and couch to couch", "AN", "WK"),
             c("He missed more than 80 days of school in fourth grade (sources say 82, 83 or almost 100)", "74", "BL", "AN", "ES")],
            {"mystery": True, "calm": True, "time": "sunset", "sign": ["AKRON", "OHIO"], "with": [{"s": 0.98, "tee": "#4f77c9", "hair": "#120d0a", "len": 0.1}]}),
        toy("carry", "run", "Youth football", "80 YARDS!",
            "Then, football. Your very first carry? Eighty yards. Touchdown!",
            [c("He took his first handoff for his youth football team 80 yards for a touchdown", "ES")],
            {"mystery": True, "kid": True, "tee": "#c8322b", "seed": 4}),
        toy("walkers", "dream", "First twist", "ZERO MISSED",
            "First twist: a football coach's family takes you in. Next year, you miss zero days!",
            [c("Youth football coach Frank Walker's family took him in, and he did not miss a day of fifth grade", "AN", "ES", "BL")],
            {"mystery": True, "poster": ["ZERO DAYS", "MISSED"]}),
        toy("hoops", "reps", "Age nine", "FIRST HOOPS",
            "And that same coach gets you into basketball. Oh, he cooked!",
            [c("Frank Walker, the football coach, introduced him to basketball when he was nine and got him onto his first rec-league team", "WK", "BL")],
            {"mystery": True, "pov": [0, 2], "kid": True, "kit": ["#2f6fb0", "#ffd45a"], "wall": ["REC LEAGUE", "AKRON"]}),
        toy("allstate", "podium", "High school", "ALL-STATE",
            "High school. You make all-state... in football! Even Notre Dame wants you!",
            [c("He was named first team all-state as a wide receiver in his sophomore year", "NB", "WK", "FB"),
             c("Notre Dame was among the colleges that wanted him for football", "FB")],
            {"mystery": True, "fit": "tee", "tee": "#1f7a4d", "cup": True, "screen": ["ALL-STATE", "WIDE RECEIVER"]}),
        toy("draft", "draft", "2003 draft", "PICK 1",
            "But you pick basketball. Straight from high school, pick number one, to Cleveland!",
            [c("Cleveland took him first overall in 2003, straight out of high school", "NB", "WK")],
            {"mystery": True, "jacket": "#e9e6df", "screen": ["2003 DRAFT", "PICK 1"]}),
        toy("miami", "travel", "Summer 2010", "THEY'RE MAD",
            "Seven years, no ring. You leave for Miami. Fans burn your jersey!",
            [c("He joined Cleveland in 2003 and won his first title in 2012, with none in his first seven seasons", "NB"),
             c("After he announced he was joining Miami in 2010, fans posted videos of themselves burning his jersey", "AB", "WK")],
            {"mystery": True, "from": "CLEVELAND", "to": "MIAMI"}),
        toy("rings", "trophy", "2012 and 2013", "TWO RINGS",
            "In Miami, you win two titles. So you stay, right?",
            [c("He won championships with Miami in 2012 and 2013", "NB", "EH")],
            {"mystery": True, "sb": ["CHAMPS", "X2"], "floor": "THE FINALS"}, team="Heat", number=6),
        toy("reveal", "reveal", "Plot twist", "WHO IS IT?",
            "Plot twist! You go back home to Cleveland. You are LeBron James!",
            [c("In 2014 LeBron James returned from Miami to Cleveland, where fans had burned his jersey in 2010", "EH", "WK", "AB")],
            {"screen": ["PLOT", "TWIST"], "at": 2.7, "text2": "IT'S LEBRON!"}),
        toy("block", "block", "2016 Finals", "THE BLOCK",
            "The Finals. Down three games to one. No team had ever come back from that! Then... the block! Champions!",
            [c("In 2016 Cleveland became the first team to win the Finals after trailing 3-1, against the 73-win Warriors", "CR", "N1"),
             c("His chase-down block came with Game 7 tied 89-89 inside the last two minutes", "N2", "N1")],
            {"oppKit": ["#24509a", "#ffc72c"], "sb": ["GAME 7", "89-89"], "sb2": ["CHAMPS", "2016"]}),
        toy("points", "shoot", "February 2023", "MOST POINTS EVER",
            "In 2023, the football kid passes Kareem: most points in NBA history!",
            [c("On February 7, 2023 he passed Kareem Abdul-Jabbar for the most career points in NBA history", "CK", "NP", "NB"),
             ],
            {"opp": False, "sb": ["ALL TIME", "NO. 2"], "sb2": ["ALL TIME", "NO. 1"]}, team="Lakers", number=6),
        toy("son", "dunk", "October 2024", "YOUR OWN SON",
            "Another twist! Your new teammate? Your own son! First father and son ever to play together in the NBA.",
            [c("In October 2024 LeBron and Bronny James became the first father-son duo to play together in an NBA game", "EF", "YG")],
            {"opp": False, "sb": ["FATHER + SON", "NBA FIRST"], "sb2": ["FATHER + SON", "NBA FIRST"]}, team="Lakers"),
        toy("xmas", "drive", "Christmas Day 2026", "DAD VS SON",
            "And now, you're a Sixer. So on Christmas Day, you visit your son's team. Awkward!",
            [c("He signed with the 76ers in July 2026", "SX", "WK"),
             c("The 76ers visit the Lakers, his son Bronny's team, on Christmas Day 2026", "SX", "FX", "IQ")],
            {"opp": False, "sb": ["CHRISTMAS", "PHI AT LA"], "sb2": ["CHRISTMAS", "PHI AT LA"]}, team="76ers"),
        toy("quote", "podium", "LeBron's real words", "DAD OR SON?",
            "And his Christmas gift? Quote: snatch it back, like I'm the Grinch that day. Dad or son: who you got?",
            [c("On his podcast he joked about taking back Bronny's Christmas gift: snatch it back like I'm the Grinch that day", "IQ", "CP", "YG")],
            {"screen": ["“SNATCH IT BACK LIKE", "I'M THE GRINCH”", "- LEBRON"], "party": True}, team="76ers"),
    ],
    "engagement_question": "Dad or son: LeBron's Sixers or Bronny's Lakers?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [ST]
META = {
    "title": "He Was The FOOTBALL Kid... Wait For The Plot Twist 🏈😳🏀",
    "description": ("In this town, everybody plays basketball... and you're the football kid. Live one NBA star's real life story through his eyes and guess "
                    "who you are before the reveal. Every twist is a real fact. Dad or son on Christmas Day: who you got? 👇\n\n"
                    "Facts from ESPN, NBA.com, NPR, CBS Sports, ABC News, Andscape, USA Football, Yahoo Sports and The Philadelphia Inquirer; checked Dec 25, 2026.\n"
                    "Animated retelling, not affiliated with any player or team. Music: Chopin, Nocturne Op. 9 No. 2. Narration: computer-generated voice.\n\n"
                    "#NBA #LeBron #PlotTwist #Christmas #Shorts"),
    "tags": ["plot twist", "guess the player", "in this town", "NBA story", "LeBron James", "Bronny James", "Sixers", "NBA"],
}
