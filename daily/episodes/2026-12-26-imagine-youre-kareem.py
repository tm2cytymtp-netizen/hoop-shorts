"""SATURDAY Dec 26, 2026: "Imagine you're Kareem Abdul-Jabbar" in the owner-approved TOY style, MYSTERY + PLOT TWIST format.
All facts fetched Dec 26, 2026. Bruce Lee has no licensed photo in the repo, so he is spoken about but never drawn.
"""
MAX_SECONDS = 90
ST = "Kareem Abdul-Jabbar"
SKIN = "#8a5a3c"
TEAM = "Bucks"

SRC = [
    {"id": "WK", "url": "https://en.wikipedia.org/wiki/Kareem_Abdul-Jabbar", "cited": True, "tier": 2, "title": "Wikipedia: Kareem Abdul-Jabbar",
     "excerpts": ["he learned the move in fifth grade after practicing with the ambidextrous Mikan Drill",
                  "After the season, the dunk was banned in college basketball in an attempt to curtail his dominance", "71-game winning streak",
                  "having trained in Jeet Kune Do under Bruce Lee and appeared in his film Game of Death (1972)"]},
    {"id": "NB", "url": "https://www.nba.com/news/history-nba-legend-kareem-abdul-jabbar", "cited": True, "tier": 1, "title": "NBA.com: Kareem Abdul-Jabbar",
     "excerpts": ["won the coin toss for the first selection over the Phoenix Suns", "the first overall choice in the 1969 NBA Draft",
                  "On April 5, 1984, Kareem Abdul-Jabbar passed Wilt Chamberlain for No. 1 spot on NBA's all-time scoring list", "38,387 career points"]},
    {"id": "BI", "url": "https://www.biography.com/athletes/kareem-abdul-jabbar", "cited": True, "tier": 2, "title": "Biography.com: Kareem Abdul-Jabbar",
     "excerpts": ["71 consecutive games", "three national titles from 1967 to 1969", "Game of Death", "six NBA championships, five with the Los Angeles Lakers"]},
    {"id": "EN", "url": "https://www.encyclopedia.com/people/sports-and-games/sports-biographies/kareem-abdul-jabbar", "cited": True, "tier": 2,
     "title": "Encyclopedia.com: Kareem Abdul-Jabbar",
     "excerpts": ["he was six feet, eight inches tall and could dunk", "Alcindor's dunk was so potent that the NCAA outlawed the shot",
                  "Milwaukee defeated the Baltimore Bullets for the 1971 NBA championship"]},
    {"id": "AN", "url": "https://andscape.com/features/kareem-abdul-jabbar-i-owe-this-man-everything-george-hejduk-skyhook/", "cited": True, "tier": 1,
     "title": "Andscape: 'I owe this man everything'", "excerpts": ["When Kareem was in the sixth grade, he was 6 feet, 6 inches tall", "Step, look, hook"]},
    {"id": "NC", "url": "https://ncaanewsarchive.s3.amazonaws.com/2007/Association-wide/chronicle-of-the-jam---07-30-07-ncaa-news.html", "cited": True, "tier": 1,
     "title": "NCAA News: Chronicle of the jam",
     "excerpts": ["was banned from college basketball the following season, and it remained outlawed until the 1976-77 season",
                  "Some on the committee told me Lewis' name did come up in the discussion, but he wasn't the reason"]},
    {"id": "SC", "url": "https://www.sportscasting.com/news/kareem-abdul-jabbar-destroyed-ncaa-no-dunking-rule/", "cited": True, "tier": 2,
     "title": "Sportscasting: Kareem and the no-dunking rule", "excerpts": ["It was a high-percentage shot", "I think he just saw that I could put it in regularly"]},
    {"id": "CF", "url": "https://www.si.com/nba/2015/03/12/lew-alcindor-coin-flip-kareem-abdul-jabber-milwaukee-bucks", "cited": True, "tier": 1,
     "title": "Sports Illustrated: the coin flip", "excerpts": ["The Suns called heads, and the flip came up tails"]},
    {"id": "FX", "url": "https://www.foxsports.com/stories/nba/milwaukee-bucks-the-coin-toss-that-brought-kareem-abdul-jabbar-to-milwaukee", "cited": True, "tier": 1,
     "title": "FOX Sports: the coin toss", "excerpts": ["The Suns called heads, the flip came up tails"]},
    {"id": "GT", "url": "https://www.gulf-times.com/story/574841/kareem-on-his-conversion", "cited": True, "tier": 1, "title": "Gulf Times: Kareem on his conversion",
     "excerpts": ["the day after leading the Milwaukee Bucks to their only NBA championship", "the former Lew Alcindor became Kareem Abdul-Jabbar"]},
    {"id": "NE", "url": "https://www.neh.gov/article/kareem-abdul-jabbar-changed-rules-black-athletes", "cited": True, "tier": 1, "title": "NEH: Kareem changed the rules",
     "excerpts": ["June 1971", "the 7-foot-2 center", "had stood for nearly 39 years"]},
    {"id": "BL", "url": "https://andscape.com/features/actor-bruce-lees-connection-to-the-black-community-50-years-after-his-death/", "cited": True, "tier": 1,
     "title": "Andscape: Bruce Lee's connection to the Black community", "excerpts": ["studied martial arts under Bruce Lee", "Game of Death"]},
    {"id": "GD", "url": "https://en.wikipedia.org/wiki/Game_of_Death", "cited": True, "tier": 2, "title": "Wikipedia: Game of Death",
     "excerpts": ["the fight scene between Bruce Lee and Kareem Abdul-Jabbar"]},
    {"id": "NP", "url": "https://www.npr.org/2023/02/07/1152839238/lebron-james-nba-scoring-record-kareem-abdul-jabbar", "cited": True, "tier": 1,
     "title": "NPR: LeBron breaks the scoring record", "excerpts": ["has stood for nearly 39 years", "career 38,387 points"]},
    {"id": "SI", "url": "https://www.si.com/nba/lakers/news/lakers-kareem-abdul-jabbar-drops-unbelievable-fact-about-all-time-scoring-record-as13",
     "cited": True, "tier": 1, "title": "Sports Illustrated: Kareem on his only three", "excerpts": ["And it was an accident", "1-for-18 from three-point range"]},
    {"id": "TS", "url": "https://www.thescore.com/nba/news/438497/amp", "cited": True, "tier": 1, "title": "theScore: Kareem's only three",
     "excerpts": ["finally hit the first -- and only -- three-pointer of his career", "Feb. 24, 1987"]},
    {"id": "NC5", "url": "https://www.nbcchicago.com/news/sports/how-many-nba-seasons-did-kareem-abdul-jabbar-play/3067331/", "cited": True, "tier": 1,
     "title": "NBC Chicago: Kareem's NBA seasons", "excerpts": ["1-for-18 from beyond the arc", "five more titles with the Lakers"]},
    {"id": "LK", "url": "https://www.nba.com/lakers/history/alumni/kareem-abdul-jabbar", "cited": True, "tier": 1, "title": "Lakers.com: #33 Kareem Abdul-Jabbar",
     "excerpts": ["won six NBA championships and six regular season MVP awards", "patented sky hook shot regarded as unstoppable"]},
    {"id": "RN", "url": "https://www.nba.com/news/la-lakers-retired-numbers", "cited": True, "tier": 1, "title": "NBA.com: Lakers retired numbers",
     "excerpts": ["No. 33", "No. 8 and No. 24"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def toy(section, beat, kicker, text, narration, claims, extra=None, sfx="", team=TEAM, number=33):
    """One toy-style scene. Beats and their `extra` keys are listed in RUNBOOK.md. sfx is added on top of the scene's own sounds."""
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "toy3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": ST, "team": team, "number": number, "skin": SKIN, "extra": extra or {}}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Kareem Abdul-Jabbar", "logline": "The kid whose college lost the dunk, whose team was picked by a coin, and who made one three.",
    "format": "storyline", "mood": "hype", "narrated": True, "look": {"team": TEAM, "watermark": "33"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "pronunciations": {},
    "scenes": [
        toy("hook", "rule", "Guess who", "WHO ARE YOU?",
            "In this league, everybody shoots threes. You? You make one... in your whole career! But stay for the plot twist.",
            [c("He made one three-pointer in his whole NBA career (1-for-18)", "SI", "TS", "NC5")],
            {"mystery": True, "rule": ["IN THIS LEAGUE", "EVERYBODY SHOOTS 3s"], "crowd": {"prop": "ball"}, "size": 1.15}),
        toy("home", "home", "New York City", "TALL KID",
            "New York City. In eighth grade, you're already six foot eight. Back row for the class photo, champ!",
            [c("He grew up in New York City and was 6 feet 8 inches tall by eighth grade", "EN", "AN", "NB")],
            {"mystery": True, "size": 1.35, "time": "sunset", "sign": ["NEW YORK", "CITY"], "with": [{"s": 0.85, "tee": "#e2574c", "len": 0.1}, {"s": 0.9, "tee": "#4f77c9"}]}),
        toy("hook1", "reps", "Grade school", "ONE LITTLE SHOT",
            "You practice one little shot, again and again. The hook. Remember that one!",
            [c("He learned and practised the hook shot in grade school", "WK", "AN", "SC")],
            {"mystery": True, "pov": [2], "kid": True, "size": 1.15, "kit": ["#2f9e6b", "#ffffff"], "wall": ["STEP LOOK", "HOOK"]}),
        toy("streak", "drive", "High school", "71 IN A ROW",
            "High school. Your team wins seventy-one games in a row. Absolute menace!",
            [c("His high school team, Power Memorial, won 71 straight games", "BI", "WK")],
            {"mystery": True, "size": 1.0, "opp": False, "sb": ["WINS IN A ROW", "70"], "sb2": ["WINS IN A ROW", "71"]}, team="Nets"),
        toy("ban", "cut", "First twist", "DUNKS BANNED",
            "First twist: college basketball bans the dunk! And many people say it's because of you.",
            [c("College basketball banned the dunk after his first varsity season; many believed it targeted him, though coach John Wooden said he wasn't the reason", "NC", "WK", "EN")],
            {"mystery": True, "size": 1.1, "tee": "#2f6fb0", "list": ["COLLEGE RULES"], "stamp": ["NO DUNKS"]}),
        toy("ucla", "shoot", "College", "3 FOR 3",
            "So what do you do? That little hook shot! Three seasons, three college titles.",
            [c("He relied on his hook shot during the dunk ban", "SC", "WK"), c("He won three national titles in three varsity seasons, 1967 to 1969", "BI", "NB")],
            {"mystery": True, "size": 1.12, "oppKit": ["#7d2f3b", "#ffffff"], "sb": ["COLLEGE TITLES", "2"], "sb2": ["COLLEGE TITLES", "3"]}, team="Warriors"),
        toy("coin", "draft", "1969", "HEADS OR TAILS?",
            "Then two teams flip a coin for you. Phoenix calls heads... it's tails! You go to Milwaukee.",
            [c("In 1969 Phoenix called heads, the coin came up tails, and Milwaukee won the first pick and drafted him", "CF", "FX", "NB")],
            {"mystery": True, "size": 1.12, "jacket": "#1f5a4a", "screen": ["COIN FLIP", "1969"]}),
        toy("champ", "trophy", "1971", "YEAR TWO: CHAMPS",
            "And in your second season, you win it all. NBA champions!",
            [c("The Bucks won the 1971 NBA championship in his second season", "NB", "EN", "GT")],
            {"mystery": True, "size": 1.12, "sb": ["CHAMPS", "1971"], "floor": "THE FINALS"}),
        toy("reveal", "reveal", "Plot twist", "WHO IS IT?",
            "Plot twist! Soon after that title, the world learns your new name. You are Kareem Abdul-Jabbar!",
            [c("Soon after the 1971 title, Lew Alcindor publicly became Kareem Abdul-Jabbar", "GT", "WK", "NE")],
            {"screen": ["PLOT", "TWIST"], "at": 4.0, "text2": "IT'S KAREEM!", "size": 1.12}),
        toy("bruce", "podium", "Wait, what?", "MOVIE FIGHT",
            "And your martial arts teacher? Bruce Lee! You even fight him in a movie. No cap.",
            [c("He studied martial arts under Bruce Lee and fought him on screen in Game of Death", "BL", "WK", "GD", "BI")],
            {"party": True, "stage": "#7a1f2b", "jacket": "#23262e", "screen": ["GAME OF DEATH", "BRUCE LEE VS YOU"]}),
        toy("la", "travel", "Next stop", "FIVE MORE RINGS",
            "Next stop: Los Angeles. Five more rings. That makes six!",
            [c("After one title with the Bucks he won five with the Lakers, six in all", "BI", "NC5", "LK")],
            {"from": "MILWAUKEE", "to": "LOS ANGELES"}, team="Lakers"),
        toy("record", "dunk", "April 5, 1984", "MOST POINTS EVER",
            "And in 1984, you become the top scorer in NBA history. That record stands for almost thirty-nine years!",
            [c("On April 5, 1984 he became the NBA's all-time leading scorer", "NB", "NC5"), c("The record stood for nearly 39 years", "NP", "NE")],
            {"size": 1.0, "opp": False, "sb": ["ALL TIME", "NO. 2"], "sb2": ["ALL TIME", "NO. 1"]}, team="Lakers"),
        toy("three", "shoot", "Kareem's real words", "THE ONLY THREE",
            "Last twist: all those points, and one single three. Your real words? Quote: it was an accident.",
            [c("He made one three-pointer in his career and said of it: it was an accident", "SI", "TS")],
            {"size": 1.12, "opp": False, "sb": ["CAREER THREES", "0"], "sb2": ["CAREER THREES", "1"]}, team="Lakers"),
        toy("q", "lineup", "Pick a side", "GREATEST LAKER?",
            "So, who is the greatest Laker ever? Kareem, Kobe, or LeBron?",
            [c("Kareem Abdul-Jabbar and Kobe Bryant have retired Lakers numbers, 33 and 8 and 24", "RN", "LK"), c("Kareem won five titles with the Lakers", "NC5")],
            {"faces": ["Kobe Bryant", "LeBron James"], "names": ["KAREEM", "KOBE", "LEBRON"], "nums": [33, 24, 23], "skins": [SKIN, "#6e452e", "#6f452e"],
             "kits": [["#fdb927", "#552583"], ["#552583", "#fdb927"], ["#fdb927", "#552583"]]}, team="Lakers"),
    ],
    "engagement_question": "Greatest Laker ever: Kareem, Kobe or LeBron?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [ST]
META = {
    "title": "He Made ONE Three In His Career... Wait For The Plot Twist 😳🏀",
    "description": ("In this league, everybody shoots threes... and you make one in your whole career. Live one NBA legend's real life story through his eyes and "
                    "guess who you are before the reveal. Every twist is a real fact. Greatest Laker ever: Kareem, Kobe or LeBron? 👇\n\n"
                    "Good to know: the NBA had no three-point line for his first 10 seasons. The NCAA banned the dunk from 1967 to 1976; many people blamed his "
                    "dominance, but his coach John Wooden said he wasn't the reason.\n\n"
                    "Facts from NBA.com, NCAA News, NPR, Sports Illustrated, FOX Sports, Andscape, NEH, NBC Chicago, theScore, Biography.com, Encyclopedia.com and Wikipedia; checked Dec 26, 2026.\n"
                    "Animated retelling, not affiliated with any player or team. Music: Chopin, Nocturne Op. 9 No. 2. Narration: computer-generated voice.\n\n"
                    "#NBA #Kareem #PlotTwist #Lakers #Shorts"),
    "tags": ["plot twist", "guess the player", "in this town", "NBA story", "Kareem Abdul-Jabbar", "Lakers", "Bucks", "NBA"],
}
