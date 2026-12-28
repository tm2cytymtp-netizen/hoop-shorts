"""MONDAY Dec 28, 2026: "Imagine you're Ray Allen" in the owner-approved TOY style, MYSTERY + PLOT TWIST format.
All facts fetched Dec 28, 2026.
"""
MAX_SECONDS = 90
ST = "Ray Allen"
SKIN = "#7d4f35"
TEAM = "Heat"

SRC = [
    {"id": "SI", "url": "https://www.si.com/nba/2016/11/02/ray-allen-career-retrospective-bucks-sonics-celtics-heat", "cited": True, "tier": 1,
     "title": "Sports Illustrated: Ray Allen career retrospective",
     "excerpts": ["as a young Bucks player he invented a drill: lies in the key, springs up, backpedals to the corner, where a coach passes to him",
                  "You never know when you'll be in a situation where you have to find the three-point line without looking down", "Drafted fifth by Minnesota, traded to Milwaukee for Stephon Marbury"]},
    {"id": "BL", "url": "https://bleacherreport.com/articles/2673450-former-teammates-opponents-still-vividly-recall-ray-allens-defining-moment", "cited": True, "tier": 1,
     "title": "Bleacher Report: Ray Allen's defining moment",
     "excerpts": ["He would lay on the floor, pop up, backpedal, have the presence of mind to have his feet set"]},
    {"id": "ES", "url": "https://africa.espn.com/nba/story/_/id/17947056/erik-spoelstra-ray-allen-nba", "cited": True, "tier": 1, "title": "ESPN: Spoelstra on Ray Allen",
     "excerpts": ["Allen was laying on his back under the basket", "get up off his back, backpedal to the corner as if being chased", "All without looking down"]},
    {"id": "WK", "url": "https://en.wikipedia.org/wiki/Ray_Allen", "cited": True, "tier": 2, "title": "Wikipedia: Ray Allen",
     "excerpts": ["born at Castle Air Force Base near Merced, California", "England, Oklahoma, Edwards Air Force Base in California, and Germany", "fifth overall in 1996, traded to the Bucks",
                  "won the title in 2008 with Boston and 2013 with Miami", "Jesus Shuttlesworth in the 1998 Spike Lee film"]},
    {"id": "FD", "url": "https://fadeawayworld.net/nba-media/ray-allen-reveals-his-dad-left-him-home-the-morning-he-dunked-on-him", "cited": True, "tier": 2,
     "title": "Fadeaway World: Ray Allen's military childhood", "excerpts": ["father a former U.S. Air Force member; living in California, Germany, England, Oklahoma, and South Carolina"]},
    {"id": "TP", "url": "https://www.theplayerstribune.com/articles/ray-allen-letter-to-my-younger-self", "cited": True, "tier": 1,
     "title": "The Players' Tribune: Ray Allen, Letter to My Younger Self",
     "excerpts": ["When you step off that school bus in South Carolina tomorrow and open your mouth", "the kids will treat him as an outsider because of how he talks",
                  "God will give you a lot of things in life, but he's not going to give you your jump shot. Only hard work will do that."]},
    {"id": "CB", "url": "https://www.cbsnews.com/amp/boston/news/ray-allen-announces-retirement-in-letter-to-13-year-old-self", "cited": True, "tier": 1,
     "title": "CBS Boston: Ray Allen's retirement letter", "excerpts": ["he's not going to give you your jump shot. Only hard work will do that."]},
    {"id": "TF", "url": "https://www.theplayerstribune.com/posts/ray-allen-nba-basketball-things-ill-never-forget", "cited": True, "tier": 1,
     "title": "The Players' Tribune: The Things I'll Never Forget", "excerpts": ["When I was a kid I would always say to myself stuff like", "If I can make three left-hand layups, then I can leave the court"]},
    {"id": "SC", "url": "https://scstatehouse.gov/sess110_1993-1994/bills/4191.htm", "cited": True, "tier": 1, "title": "South Carolina House Bill 4191 (1993)",
     "excerpts": ["Hillcrest High School Wildcats, AAAA State Championship for 1993", "Seniors: Ray Allen, Ronnie Morant"]},
    {"id": "JA", "url": "https://www.nba.com/news/ja-morant-10-things-to-know", "cited": True, "tier": 1, "title": "NBA.com: Ja Morant, 10 things to know",
     "excerpts": ["Tee Morant, Ja's father, was a high school teammate of Ray Allen at Hillcrest High"]},
    {"id": "FJ", "url": "https://fadeawayworld.net/ray-allen-ja-morant-father-high-school-teammates-championship-together", "cited": True, "tier": 2,
     "title": "Fadeaway World: Allen and Ja Morant's father won a title together", "excerpts": ["They won the 4A state championship in 1993"]},
    {"id": "SL", "url": "https://www.slamonline.com/?p=666176", "cited": True, "tier": 1, "title": "SLAM: the draft night trade",
     "excerpts": ["Minnesota took Allen fifth; within about five minutes he was told he had been traded to Milwaukee", "Everybody in Milwaukee at the time is booing the trade"]},
    {"id": "BB", "url": "https://behindthebuckpass.com/2021/04/12/milwaukee-bucks-ray-allen-recalls-draft-night-experience", "cited": True, "tier": 2,
     "title": "Behind the Buck Pass: Ray Allen recalls draft night", "excerpts": ["Milwaukee booed and everybody in Milwaukee was upset", "I felt like I was a man without a home"]},
    {"id": "AN", "url": "https://andscape.com/features/how-did-ray-allen-become-jesus-shuttlesworth-spike-lee-he-got-game/", "cited": True, "tier": 1,
     "title": "Andscape: how Ray Allen became Jesus Shuttlesworth",
     "excerpts": ["I'm doing a movie. I'd love for you to audition for it", "had never acted a single day in his life", "a third read opposite Denzel Washington"]},
    {"id": "NT", "url": "https://www.nba.com/news/history-top-moments-ray-allen-3-pointer-2013-finals", "cited": True, "tier": 1, "title": "NBA.com: Top Moments, Ray Allen's clutch 3",
     "excerpts": ["Allen's shot came with 5.2 seconds left", "The Heat still had to survive overtime, they did, winning 103-100"]},
    {"id": "NF", "url": "https://www.nba.com/news/history-finals-moments-ray-allen-3-pointer-game-6", "cited": True, "tier": 1, "title": "NBA.com: Finals moments, Game 6",
     "excerpts": ["With the Heat down three, LeBron James had missed a tying 3-pointer", "San Antonio Spurs lead Miami Heat, 3-2", "then take Game 7 for its second straight championship"]},
    {"id": "TS", "url": "https://en.wikipedia.org/wiki/The_Shot_(2013_NBA_Finals)", "cited": True, "tier": 2, "title": "Wikipedia: The Shot (2013 NBA Finals)",
     "excerpts": ["95-92 until Allen's three", "passed it to a backpedaling Ray Allen", "tie the game at 95 with just 5.2 seconds remaining"]},
    {"id": "LE", "url": "https://www.si.com/nba/2013/06/19/heat-fans-leave-early-miss-game-6-2013-nba-finals-san-antonio-spurs-miami-american-airlines-arena", "cited": True, "tier": 1,
     "title": "Sports Illustrated: Heat fans leave early, miss Game 6 ending", "excerpts": ["hundreds of fans pounding on the glass doors", "were told they couldn't go back inside"]},
    {"id": "KT", "url": "https://nba.com/news/klay-thompson-passes-ray-allen-3-pointers-made", "cited": True, "tier": 1, "title": "NBA.com: Klay Thompson passes Ray Allen",
     "excerpts": ["Klay Thompson 2,974", "Ray Allen 2,973", "Stephen Curry, James Harden", "December 4, 2026"]},
    {"id": "RT", "url": "https://www.nba.com/news/ray-allen-retirement-top-3-point-shooter", "cited": True, "tier": 1, "title": "NBA.com: Ray Allen retires as top 3-point shooter",
     "excerpts": ["2,973 3-pointers in regular-season games", "has more 3-pointers than anyone who ever played in the league"]},
    {"id": "KN", "url": "https://www.espn.com/nba/player/gamelog/_/id/6475/klay-thompson", "cited": True, "tier": 1, "title": "ESPN: Klay Thompson",
     "excerpts": ["Miami Heat, #11"]},
    {"id": "UC", "url": "https://www.cbsnews.com/boston/news/ray-allen-uconn-degree-boston-celtics", "cited": True, "tier": 1, "title": "CBS Boston: Ray Allen graduates from UConn",
     "excerpts": ["The 47-year-old basketball Hall of Famer", "bachelor's degree in general studies", "left school early for the NBA"]},
    {"id": "YH", "url": "https://www.yahoo.com/news/basketball-star-ray-allen-47-183017716.html", "cited": True, "tier": 1, "title": "Yahoo / TheGrio: Ray Allen, 47, receives degree from UConn",
     "excerpts": ["nearly 30 years after leaving the school for a professional basketball career"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def toy(section, beat, kicker, text, narration, claims, extra=None, sfx="", team=TEAM, number=34):
    """One toy-style scene. Beats and their `extra` keys are listed in RUNBOOK.md. sfx is added on top of the scene's own sounds."""
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "toy3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": ST, "team": team, "number": number, "skin": SKIN,
                                 "extra": {"hairStyle": "buzz" if (extra or {}).get("mystery") else "bald", **(extra or {})}}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Ray Allen", "logline": "The kid with the strange rules, and the strange drill that saved a Finals.",
    "format": "storyline", "mood": "hype", "narrated": True, "look": {"team": TEAM, "watermark": "34"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "pronunciations": {"Ja": "/dʒˈɑː/", "Morant": "/məɹˈænt/"},
    "scenes": [
        toy("hook", "rule", "Guess who", "WHO ARE YOU?",
            "In this league, everybody practices standing up. You? You start one drill lying on the floor! But stay for the plot twist.",
            [c("He had a shooting drill that began with him lying on the floor", "SI", "BL", "ES")],
            {"mystery": True, "rule": ["IN THIS LEAGUE", "PRACTICE STANDING"], "crowd": {"prop": "ball"}}),
        toy("home", "home", "Air Force kid", "ALWAYS MOVING",
            "You're an Air Force kid. California, Germany, England, Oklahoma. Always moving.",
            [c("He grew up around Air Force bases in California, Germany, England and Oklahoma", "WK", "FD")],
            {"mystery": True, "sign": ["AIR FORCE", "FAMILY"], "with": [{"s": 1.08, "tee": "#4f77c9", "hair": "#120d0a"}, {"s": 0.98, "tee": "#e2574c", "hair": "#120d0a", "len": 0.1}]}),
        toy("new", "bench", "South Carolina", "THE NEW KID",
            "Then, South Carolina. The new kids pick on the way you talk. You're the outsider.",
            [c("In South Carolina other kids treated him as an outsider because of the way he talked", "TP")],
            {"mystery": True, "calm": True, "fit": "school", "kid": True}),
        toy("rules", "reps", "Your own rules", "3 LEFTY LAYUPS",
            "You make up your own rules. Make three left-hand layups, or you can't leave the court!",
            [c("As a kid he told himself he could leave the court if he made three left-hand layups", "TF")],
            {"mystery": True, "pov": [0, 2], "kid": True, "kit": ["#2f6fb0", "#ffd45a"], "wall": ["3 LEFTY LAYUPS", "THEN GO HOME"]}),
        toy("state", "trophy", "First twist", "STATE CHAMPS",
            "First twist: you win the state title! And your teammate? His son grows up to be Ja Morant.",
            [c("Hillcrest High won the 1993 AAAA state title with him on the team", "SC", "FJ"), c("Ja Morant's father was his high school teammate", "JA", "FJ", "SC")],
            {"mystery": True, "mates": 2, "sb": ["STATE CHAMPS", "1993"], "floor": "HIGH SCHOOL"}, team="Kings"),
        toy("draft", "draft", "1996 draft", "PICK 5",
            "Draft night. Pick five, Minnesota! Minutes later... they trade you.",
            [c("Minnesota drafted him fifth in 1996 and traded him to Milwaukee minutes later", "SL", "SI", "WK")],
            {"mystery": True, "jacket": "#23262e", "screen": ["1996 DRAFT", "PICK 5"]}, team="Timberwolves"),
        toy("boo", "trade", "Same night", "THEY BOO YOU",
            "And Milwaukee? They boo! You feel like a man without a home.",
            [c("Milwaukee fans booed the trade", "BB", "SL"), c("He said he felt like a man without a home", "BB")],
            {"mystery": True, "from": "MINNESOTA", "to": "MILWAUKEE"}, team="Bucks"),
        toy("movie", "podium", "Wait, what?", "MOVIE STAR",
            "Then a director wants you in his movie. You've never acted! You get the part... next to Denzel Washington.",
            [c("Spike Lee asked him to audition; he had never acted, and got the role opposite Denzel Washington", "AN", "WK", "SI")],
            {"mystery": True, "party": True, "stage": "#7a1f2b", "jacket": "#23262e", "screen": ["MOVIE NIGHT", "DENZEL AND YOU"]}, team="Bucks"),
        toy("drill", "reps", "That weird drill", "DON'T LOOK DOWN",
            "And that weird drill? Lie down. Pop up. Run backwards to the corner. Shoot, without looking down!",
            [c("In the drill he lies down, springs up, backpedals to the corner and shoots without looking down", "SI", "ES", "BL")],
            {"mystery": True, "fit": "jersey", "wall": ["LIE DOWN, POP UP", "CORNER THREE"]}, team="Bucks"),
        toy("shot", "shoot", "2013 Finals, Game 6", "TIE GAME!",
            "2013 Finals. Down three! LeBron misses. You run backwards to the corner... Bang! Tie game, five seconds left!",
            [c("In Game 6 of the 2013 Finals, with Miami down 95-92, LeBron James missed and he backpedaled to the corner and tied it with 5.2 seconds left", "NF", "NT", "TS")],
            {"mystery": True, "oppKit": ["#14181f", "#c4ced3"], "sb": ["MIA 92", "SAS 95"], "sb2": ["MIA 95", "SAS 95"]}),
        toy("reveal", "reveal", "Plot twist", "WHO IS IT?",
            "Plot twist! That weird drill just saved the season. You are Ray Allen! Built different.",
            [c("Ray Allen's three forced overtime with Miami trailing the series 3-2", "NF", "NT", "TS")],
            {"screen": ["PLOT", "TWIST"], "at": 2.98, "text2": "IT'S RAY ALLEN!"}),
        toy("locked", "cut", "Meanwhile, the fans...", "LOCKED OUT!",
            "And the fans who left early? They're pounding on the doors to get back in. Nope!",
            [c("Hundreds of fans who left early pounded on the doors and were not let back in", "LE")],
            {"list": ["FANS WHO LEFT EARLY"], "stamp": ["LOCKED OUT"]}),
        toy("ring", "trophy", "Game 7", "RING NUMBER TWO",
            "You win in overtime, then win Game Seven. That's your second ring!",
            [c("Miami won Game 6 in overtime and then Game 7", "NT", "NF"), c("It was his second title, after 2008 with Boston", "WK")],
            {"sb": ["CHAMPS", "2013"], "floor": "THE FINALS"}),
        toy("threes", "drive", "Career threes", "2,973 THREES",
            "You retire with 2,973 threes, the most ever! Then Steph, Harden, and this month Klay... they all pass you.",
            [c("He retired as the all-time leader in three-pointers made, with 2,973", "RT", "KT"),
             c("Stephen Curry, James Harden and, in December 2026, Klay Thompson have passed him", "KT")],
            {"opp": False, "sb": ["CAREER 3s", "2,973"], "sb2": ["CAREER 3s", "2,973"]}),
        toy("grad", "podium", "Last twist", "CLASS OF 2023",
            "Last twist! At forty-seven years old, you finally graduate from college.",
            [c("He received his bachelor's degree from UConn in May 2023, at 47", "UC", "YH")],
            {"party": True, "stage": "#1d4fa0", "jacket": "#1b2a4a", "screen": ["CLASS OF 2023", "AGE 47"]}),
        toy("q", "lineup", "Ray's real words", "BEST SHOOTER?",
            "Your real words on that jump shot? Quote: only hard work will do that. So, best shooter after Steph? Ray, Klay or Harden?",
            [c("Allen wrote that God would not give him his jump shot: Only hard work will do that", "TP", "CB")],
            {"faces": ["Klay Thompson", "James Harden"], "names": ["RAY", "KLAY", "HARDEN"], "nums": [34, 11, 1], "skins": [SKIN, "#a8734f", "#7a4a30"],
             "kits": [["#98002e", "#f9a01b"], ["#17181f", "#d8304f"], ["#6f263d", "#ffb81c"]]}),
    ],
    "engagement_question": "Best shooter after Steph: Ray, Klay or Harden?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [ST]
META = {
    "title": "He Practiced LYING DOWN... Wait For The Plot Twist 😳🏀",
    "description": ("In this league, everybody practices standing up... and you start lying on the floor. Live one NBA legend's real life story through his eyes and "
                    "guess who you are before the reveal. Every twist is a real fact. Best shooter after Steph: Ray, Klay or Harden? 👇\n\n"
                    "Facts from Sports Illustrated, NBA.com, ESPN, The Players' Tribune, Andscape, SLAM, Bleacher Report, CBS Boston, the South Carolina House, "
                    "Behind the Buck Pass, Fadeaway World, Yahoo and Wikipedia; checked Dec 28, 2026.\n"
                    "Animated retelling, not affiliated with any player or team. Music: Chopin, Nocturne Op. 9 No. 2. Narration: computer-generated voice.\n\n"
                    "#NBA #RayAllen #PlotTwist #Heat #Shorts"),
    "tags": ["plot twist", "guess the player", "in this town", "NBA story", "Ray Allen", "Heat", "Celtics", "NBA"],
}
