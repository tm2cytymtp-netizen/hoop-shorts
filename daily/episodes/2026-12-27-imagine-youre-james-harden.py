"""SUNDAY Dec 27, 2026: "Imagine you're James Harden" in the owner-approved TOY style, MYSTERY + PLOT TWIST format.
All facts fetched Dec 27, 2026.
"""
MAX_SECONDS = 90
ST = "James Harden"
SKIN = "#7a4a30"
TEAM = "Rockets"

SRC = [
    {"id": "SI", "url": "https://www.si.com/nba/2015/02/18/james-harden-houston-rockets-mvp-midseason-report", "cited": True, "tier": 1,
     "title": "Sports Illustrated: James Harden, midseason MVP",
     "excerpts": ["If Harden shot more than six free throws in a game, Pera owed him a hamburger. If he shot fewer than six, Harden owed Pera sprints",
                  "a final four-year, $54 million deal and gave Harden an hour to decide"]},
    {"id": "SC", "url": "https://www.sportscasting.com/?p=1184446", "cited": True, "tier": 2, "title": "Sportscasting: free throws for hamburgers",
     "excerpts": ["If Harden shot more than six free throws in a game, Pera owed him a hamburger", "If Harden shot fewer than six, he owed Pera sprints"]},
    {"id": "AN", "url": "https://andscape.com/features/rockets-james-harden-and-mom-sports-shaped-mvp-candidate/", "cited": True, "tier": 1,
     "title": "Andscape: James Harden and mom", "excerpts": ["Imma be a star", "raised by his mother, Monja Willis, in Compton", "He overcame asthma"]},
    {"id": "TM", "url": "https://www.texasmonthly.com/arts-entertainment/star-rocket-flight/", "cited": True, "tier": 1, "title": "Texas Monthly: Star Rocket Flight",
     "excerpts": ["Harden grew up in Compton, California", "Imma Be a Star, taken from the letter his mother still keeps"]},
    {"id": "CH", "url": "https://blog.chron.com/ultimaterockets/2012/11/harvey-harden%e2%80%99s-beard-only-part-of-intriguing-story", "cited": True, "tier": 1,
     "title": "Houston Chronicle: Harden's beard only part of intriguing story",
     "excerpts": ["As a freshman, Harden was a 6-1 set shooter who often had to take breaks because of asthma"]},
    {"id": "BI", "url": "https://www.biography.com/athletes/james-harden", "cited": True, "tier": 2, "title": "Biography.com: James Harden",
     "excerpts": ["hampered by bouts of asthma", "back-to-back state championships", "third overall in the 2009 NBA draft", "Sixth Man of the Year Award in 2011-12"]},
    {"id": "PI", "url": "https://inquirer.com/sixers/james-harden-sixers-rockets-nba-career-arizona-state-20220323.html", "cited": True, "tier": 1,
     "title": "Philadelphia Inquirer: James Harden's path",
     "excerpts": ["nothing special", "a midseason list of the area's top freshmen, which Pera taped inside Harden's locker",
                  "By his junior year, I think I had 'X'd them all out"]},
    {"id": "NF", "url": "https://nfhs.org/stories/it-all-started-here-james-harden", "cited": True, "tier": 1, "title": "NFHS: It all started here, James Harden",
     "excerpts": ["back-to-back California Interscholastic Federation state championships"]},
    {"id": "NB", "url": "https://www.nba.com/player/201935/james-harden", "cited": True, "tier": 1, "title": "NBA.com: James Harden",
     "excerpts": ["2009 R1 Pick 3", "1 NBA Most Valuable Player", "1 NBA Sixth Man of the Year", "Cleveland Cavaliers, #1, Guard"]},
    {"id": "PR", "url": "https://pr.nba.com/james-harden-2011-12-kia-nba-sixth-man-award", "cited": True, "tier": 1, "title": "NBA: Harden wins the 2011-12 Sixth Man Award",
     "excerpts": ["came off the bench in 60 of 62 games", "led all NBA reserves in scoring at 16.8 points per game"]},
    {"id": "NE", "url": "https://nesn.com/2012/11/james-harden-upset-thunder-only-gave-him-one-hour-to-consider-contract-offer", "cited": True, "tier": 1,
     "title": "NESN: Harden upset Thunder gave him one hour", "excerpts": ["four-year, $54 million", "you give me an hour?"]},
    {"id": "ST", "url": "https://www.si.com/nba/2012/10/28/report-thunder-trade-james-harden-to-rockets", "cited": True, "tier": 1,
     "title": "Sports Illustrated: Thunder trade James Harden to Rockets", "excerpts": ["We were unable to reach a mutual agreement", "rejected a four-year offer worth up to $54 million"]},
    {"id": "MV", "url": "https://www.cbsnews.com/dfw/news/james-harden-nba-mvp/", "cited": True, "tier": 1, "title": "CBS News: James Harden is NBA MVP",
     "excerpts": ["Harden won, with 965 points and 86 first-place votes"]},
    {"id": "NM", "url": "https://www.nbcsports.com/nba/news/james-harden-wins-nba-mvp-award", "cited": True, "tier": 1, "title": "NBC Sports: James Harden wins NBA MVP award",
     "excerpts": ["NBA-best 30.4 points per game", "Sixth Man of the Year before his MVP"]},
    {"id": "60", "url": "https://www.nba.com/article/2018/01/30/amazing-stats-james-hardens-historic-60-point-game", "cited": True, "tier": 1,
     "title": "NBA.com: Harden's historic 60-point game", "excerpts": ["60 points, 10 rebounds, 11 assists", "first 60-point triple-double in NBA history"]},
    {"id": "FX", "url": "https://www.foxsports.com/stories/nba/harden-has-first-60-point-triple-double-in-nba-history-jan-30-2018", "cited": True, "tier": 1,
     "title": "FOX Sports: first 60-point triple-double", "excerpts": ["first player in NBA history to score 60 points in a triple-double"]},
    {"id": "BR", "url": "https://www.basketball-reference.com/players/h/hardeja01.html", "cited": True, "tier": 1, "title": "Basketball-Reference: James Harden",
     "excerpts": ["Oklahoma City, Houston, Brooklyn, Philadelphia, LA Clippers, Cleveland", "2017-18 MVP", "2011-12 Sixth Man", "9,068 assists", "29,897 points", "3 scoring titles", "2018-19: 36.1 PPG"]},
    {"id": "WK", "url": "https://en.wikipedia.org/wiki/James_Harden", "cited": True, "tier": 2, "title": "Wikipedia: James Harden",
     "excerpts": ["traded to Houston on October 27, 2012", "won three straight scoring titles (2018-2020)", "traded to Brooklyn, Philadelphia, the Clippers, then Cleveland on February 4, 2026"]},
    {"id": "YA", "url": "https://sports.yahoo.com/nba/breaking-news/article/james-harden-passes-isiah-thomas-joins-lebron-james-as-only-other-player-in-top-10-all-time-in-nba-points-and-assists-010544768.html",
     "cited": True, "tier": 1, "title": "Yahoo Sports: Harden joins LeBron in top 10 of points and assists",
     "excerpts": ["joined all-time scoring king LeBron James as the only player to rank in the top 10 in both points and assists"]},
    {"id": "BL", "url": "https://www.thebiglead.com/james-harden-joins-lebron-james-top-10-points-assists-nba-history/", "cited": True, "tier": 1,
     "title": "The Big Lead: LeBron and only one other player", "excerpts": ["only TWO players in NBA history who are Top 10 in all-time points and assists"]},
    {"id": "LB", "url": "https://larrybrownsports.com/basketball/james-harden-reacts-joining-lebron-james-exclusive-nba-history/783609", "cited": True, "tier": 1,
     "title": "Larry Brown Sports: Harden reacts", "excerpts": ["Not the top two, the only two", "December 24, 2026"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def toy(section, beat, kicker, text, narration, claims, extra=None, sfx="", team=TEAM, number=13):
    """One toy-style scene. Beats and their `extra` keys are listed in RUNBOOK.md. sfx is added on top of the scene's own sounds."""
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "toy3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": ST, "team": team, "number": number, "skin": SKIN, "extra": extra or {}}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're James Harden", "logline": "The kid who played for hamburgers, sat on the bench, and now shares a list only with LeBron.",
    "format": "storyline", "mood": "hype", "narrated": True, "look": {"team": TEAM, "watermark": "13"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "pronunciations": {"Imma": "/ˈaɪmə/"},
    "scenes": [
        toy("hook", "rule", "Guess who", "WHO ARE YOU?",
            "In this town, everybody plays for trophies. You? You play for hamburgers! But stay for the plot twist.",
            [c("His high school coach owed him a hamburger whenever he shot more than six free throws in a game", "SI", "SC")],
            {"mystery": True, "rule": ["IN THIS TOWN", "ALL FOR TROPHIES"], "crowd": {"prop": "ball"}, "kid": True}),
        toy("home", "home", "Compton, California", "A NOTE TO MOM",
            "Compton, California. It's you and your mom. You write her a note, and sign it: Imma be a star.",
            [c("He was raised by his mother in Compton and wrote her a note signed Imma be a star", "AN", "TM")],
            {"mystery": True, "time": "sunset", "sign": ["COMPTON", "CALIFORNIA"], "with": [{"s": 0.98, "tee": "#e2574c", "hair": "#120d0a", "len": 0.1}]}),
        toy("asthma", "bench", "High school", "TAKE A BREAK",
            "But in high school, asthma keeps making you stop for breaks. Your coach first sees... nothing special.",
            [c("As a freshman he often had to take breaks because of asthma", "CH", "BI", "AN"), c("His coach Scott Pera described the incoming freshman as nothing special", "PI")],
            {"mystery": True, "calm": True, "fit": "school", "kid": True}),
        toy("list", "cut", "Your locker", "NOT ON THE LIST",
            "There's a list of the best freshmen around. You're not on it! So coach tapes it inside your locker.",
            [c("He was left off a list of the area's top freshmen, and his coach taped it inside his locker", "PI")],
            {"mystery": True, "list": ["TOP FRESHMEN"], "stamp": ["NOT YOU"]}),
        toy("burger", "reps", "The deal", "BURGER BET",
            "Then, the bet. More than six free throws in a game? Free hamburger! Fewer? You run sprints.",
            [c("More than six free throws in a game earned a hamburger; fewer than six meant sprints", "SI", "SC")],
            {"mystery": True, "pov": [0, 2], "kid": True, "kit": ["#2f6fb0", "#ffd45a"], "wall": ["7 FREE THROWS", "= 1 BURGER"]}),
        toy("state", "trophy", "First twist", "ALL X'D OUT",
            "First twist: it works! You pass every name on that list, and win two state titles in a row.",
            [c("By his junior year his coach had crossed out every name on the list", "PI"), c("He led Artesia High to back-to-back state championships", "NF", "BI")],
            {"mystery": True, "sb": ["STATE CHAMPS", "X2"], "floor": "HIGH SCHOOL"}, team="Warriors"),
        toy("draft", "draft", "2009 draft", "PICK 3",
            "Draft night. Pick number three, Oklahoma City! So, now you're a star, right?",
            [c("Oklahoma City drafted him third overall in 2009", "NB", "BI", "WK")],
            {"mystery": True, "jacket": "#23262e", "screen": ["2009 DRAFT", "PICK 3"]}, team="Thunder"),
        toy("sixth", "shoot", "2012", "OFF THE BENCH",
            "Nope. You come off the bench! But you're cooking: best sixth man in the league.",
            [c("He won the 2011-12 Sixth Man Award, coming off the bench in 60 of 62 games", "PR", "NB", "BR")],
            {"mystery": True, "sb": ["SIXTH MAN", "2012"], "sb2": ["SIXTH MAN", "2012"]}, team="Thunder"),
        toy("offer", "podium", "October 2012", "ONE HOUR",
            "Then your team makes a final offer: fifty-four million dollars. You get one hour to decide!",
            [c("The Thunder's final offer was four years and 54 million dollars, with one hour to decide", "SI", "NE")],
            {"mystery": True, "screen": ["$54 MILLION", "1 HOUR LEFT"]}, team="Thunder"),
        toy("trade", "trade", "Same month", "TRADED!",
            "You don't sign. So they trade you to Houston. Goodbye!",
            [c("With no agreement on an extension, Oklahoma City traded him to Houston on October 27, 2012", "ST", "WK", "NE")],
            {"mystery": True, "from": "OKLAHOMA CITY", "to": "HOUSTON"}),
        toy("reveal", "reveal", "Plot twist", "WHO IS IT?",
            "Plot twist! That sixth man becomes the league MVP. You are James Harden!",
            [c("James Harden, a former Sixth Man of the Year, won the 2018 MVP with Houston", "MV", "NM", "BR")],
            {"screen": ["PLOT", "TWIST"], "at": 3.47, "text2": "IT'S HARDEN!"}),
        toy("sixty", "dunk", "January 30, 2018", "60 POINTS",
            "One night, you drop sixty points with a triple-double. First ever in the NBA! That's a lot of hamburgers.",
            [c("On January 30, 2018 he had the first 60-point triple-double in NBA history", "60", "FX")],
            {"opp": False, "sb": ["POINTS", "58"], "sb2": ["POINTS", "60"]}),
        toy("titles", "shoot", "2018 to 2020", "36 A GAME",
            "Then, three scoring titles in a row. One season, you average thirty-six a game. Absolute menace!",
            [c("He won three straight scoring titles, 2018 to 2020", "WK", "BR"), c("He averaged 36.1 points in 2018-19", "BR")],
            {"oppKit": ["#24509a", "#ffffff"], "sb": ["SCORING TITLES", "2"], "sb2": ["SCORING TITLES", "3"]}),
        toy("move", "travel", "Keep packing", "SIX TEAMS",
            "And you keep moving. Brooklyn, Philadelphia, L.A., Cleveland. Six teams! Bro, unpack.",
            [c("After Houston he played for Brooklyn, Philadelphia, the Clippers and now Cleveland, six teams in all", "BR", "WK", "NB")],
            {"from": "HOUSTON", "to": "CLEVELAND"}, team="Cavaliers", number=1),
        toy("club", "drive", "December 2026", "TOP 10 TWICE",
            "Last twist! This week, you're top ten ever in points and assists. Only one other player is on both lists: LeBron!",
            [c("On December 23, 2026 he joined LeBron James as the only players in the all-time top 10 in both points and assists", "YA", "BL", "LB")],
            {"opp": False, "sb": ["ALL TIME", "TOP 10"], "sb2": ["PTS + AST", "TOP 10"]}, team="Cavaliers", number=1),
        toy("q", "lineup", "Harden's real words", "THE ONLY TWO",
            "Your real words? Quote: not the top two, the only two. So, who's the better passer? Harden or LeBron?",
            [c("Harden posted: Not the top two, the only two", "LB")],
            {"faces": ["LeBron James"], "names": ["HARDEN", "LEBRON"], "nums": [1, 23], "skins": [SKIN, "#6f452e"],
             "kits": [["#6f263d", "#ffb81c"], ["#1d56b8", "#ffffff"]]}, team="Cavaliers", number=1),
    ],
    "engagement_question": "Better passer: Harden or LeBron?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [ST]
META = {
    "title": "He Played For HAMBURGERS... Wait For The Plot Twist 🍔😳🏀",
    "description": ("In this town, everybody plays for trophies... and you play for hamburgers. Live one NBA star's real life story through his eyes and "
                    "guess who you are before the reveal. Every twist is a real fact. Better passer: Harden or LeBron? 👇\n\n"
                    "Facts from Sports Illustrated, NBA.com, Basketball-Reference, Yahoo Sports, The Philadelphia Inquirer, Houston Chronicle, Andscape, Texas Monthly, "
                    "NESN, CBS News, NBC Sports, FOX Sports, NFHS, Larry Brown Sports and Biography.com; checked Dec 27, 2026.\n"
                    "Animated retelling, not affiliated with any player or team. Music: Chopin, Nocturne Op. 9 No. 2. Narration: computer-generated voice.\n\n"
                    "#NBA #JamesHarden #PlotTwist #Cavs #Shorts"),
    "tags": ["plot twist", "guess the player", "in this town", "NBA story", "James Harden", "Rockets", "Cavaliers", "NBA"],
}
