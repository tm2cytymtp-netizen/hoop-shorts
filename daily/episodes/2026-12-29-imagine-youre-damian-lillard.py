"""TUESDAY Dec 29, 2026: "Imagine you're Damian Lillard" in the owner-approved TOY style, MYSTERY + PLOT TWIST format.
All facts fetched Dec 29, 2026.
"""
MAX_SECONDS = 90
ST = "Damian Lillard"
SKIN = "#8a5a3c"
TEAM = "Trail Blazers"

SRC = [
    {"id": "SL", "url": "https://www.slamonline.com/?p=380278", "cited": True, "tier": 1, "title": "SLAM: Damian Lillard", "excerpts": ["We had tree branches that were shaped like a hoop", "Shooting on milk crates on telephone poles."]},
    {"id": "NA", "url": "https://api-hub.nba.com/news/archive-75-damian-lillard", "cited": True, "tier": 1, "title": "NBA.com: Archive 75, Damian Lillard", "excerpts": ["After landscapers eventually took down the tree, Lillard's grandfather nailed milkcrates on a nearby telephone pole.", "2014 series-clinching 3 against Houston", "37-foot series-clinching 3-pointer in Game 5 against Oklahoma City"]},
    {"id": "N7", "url": "https://nuweluruluwi.pages.dev/nba75-at-no-68-damian-lillard-went-from-milk-crate-hoops-to-dame-time", "cited": True, "tier": 2, "title": "NBA75 at No. 68: from milk crate hoops to Dame Time", "excerpts": ["I used to shoot on a tree.", "The city cut the oak tree down", "The nails were hammered by Lillard's grandfather Albert to secure a plastic milk crate"]},
    {"id": "CO", "url": "https://www.columbian.com/news/2013/jan/10/damian-lillard-portland-trailblazers-from-oaktown/", "cited": True, "tier": 1, "title": "The Columbian: Lillard, from Oaktown", "excerpts": ["Every Sunday morning, Gamble showed up to unlock the doors at 9, and Lillard would be there waiting.", "he wasn't playing that much", "Lillard found a home at Oakland High"]},
    {"id": "SI", "url": "https://www.si.com/more-sports/2012/12/05/damian-lillard-trail-blazers", "cited": True, "tier": 1, "title": "Sports Illustrated: Lillard's unlikely rise", "excerpts": ["I wasn't playing at all", "transferred to Oakland High"]},
    {"id": "WK", "url": "https://en.wikipedia.org/wiki/Damian_Lillard", "cited": True, "tier": 2, "title": "Wikipedia: Damian Lillard", "excerpts": ["Arroyo, St. Joseph Notre Dame, Oakland High", "two-star recruit; scholarship from Weber State in Ogden, Utah", "sixth overall in 2012; 2013 Rookie of the Year, unanimous", "traded to Milwaukee September 27, 2023; waived July 2025", "won the Three-Point Contest in 2023, 2024 and 2026"]},
    {"id": "AN", "url": "https://andscape.com/features/from-oakland-to-ogden-how-damian-lillard-became-the-pride-of-weber-state/", "cited": True, "tier": 1, "title": "Andscape: from Oakland to Ogden", "excerpts": ["247Sports listed him a distant 214th."]},
    {"id": "RY", "url": "https://www.nba.com/blazers/news/damian-lillard-named-kia-nba-rookie-year", "cited": True, "tier": 1, "title": "NBA.com: Lillard named Rookie of the Year", "excerpts": ["Lillard becomes just the fourth unanimous NBA Rookie of the Year in league history", "the sixth overall pick in the 2012 NBA Draft"]},
    {"id": "E4", "url": "https://www.espn.com/nba/recap/_/gameId/400553108", "cited": True, "tier": 1, "title": "ESPN: Rockets at Trail Blazers, Game 6, 2014", "excerpts": ["Portland 99-98; Houston led 98-96 with 0.9 seconds left", "series 4-2"]},
    {"id": "S4", "url": "https://www.si.com/nba/2014/05/03/damian-lillard-buzzer-beater-blazers-rockets-nba-playoffs", "cited": True, "tier": 1, "title": "Sports Illustrated: Lillard eliminates Rockets", "excerpts": ["after scoring with 0.9 seconds remaining in Game 6", "win the series 4-2"]},
    {"id": "E9", "url": "https://global.espn.com/nba/story/_/id/26592185/lillard-37-foot-buzzer-shot-last-word", "cited": True, "tier": 1, "title": "ESPN: Lillard's 37-foot buzzer shot", "excerpts": ["a 37-foot shot", "an even 50 points", "118-115", "I was just waving goodbye to them."]},
    {"id": "C9", "url": "https://www.cbsnews.com/news/damian-lillard-game-winner-nba-playoffs-trail-blazers-defeat-oklahoma-city-thunder-2019-04-24", "cited": True, "tier": 1, "title": "CBS News: Lillard's game-winner", "excerpts": ["tied at 115", "scored 50 points", "waved goodbye"]},
    {"id": "NB", "url": "https://www.nbcsports.com/nba/news/damian-lillard-says-paul-george-being-a-poor-sport-if-anything-it-was-bad-defense", "cited": True, "tier": 1, "title": "NBC Sports: Lillard answers the 'bad shot' line", "excerpts": ["It was a good shot."]},
    {"id": "NN", "url": "https://www.nbcnews.com/sports/nba/damian-lillard-returns-trail-blazers-3-year-deal-42-million-rcna219517", "cited": True, "tier": 1, "title": "NBC News: Lillard returns to the Trail Blazers", "excerpts": ["The Bucks had waived him earlier this month", "Lillard tore his left Achilles tendon", "signed a three-year deal to return to the Portland Trail Blazers"]},
    {"id": "T3", "url": "https://www.nba.com/news/2026-3-point-contest?lid=xvajco5n735f", "cited": True, "tier": 1, "title": "NBA.com: 2026 3-Point Contest", "excerpts": ["Damian Lillard isn't playing in any NBA games this season, having suffered a torn Achilles tendon in April.", "Lillard won the final round"]},
    {"id": "E3", "url": "https://africa.espn.com/nba/story/_/id/47932930/lillard-returns-win-record-tying-third-3-point-shootout", "cited": True, "tier": 1, "title": "ESPN: Lillard returns, wins record-tying third 3-point shootout", "excerpts": ["has not played in a game this season", "tying Larry Bird and Craig Hodges for the most titles"]},
    {"id": "GM", "url": "https://www.nba.com/news/damian-lillard-accepts-role-as-weber-state-general-manager", "cited": True, "tier": 1, "title": "NBA.com: Lillard accepts role as Weber State general manager", "excerpts": ["returning to his alma mater, Weber State, to serve as the general manager"]},
    {"id": "GE", "url": "https://africa.espn.com/mens-college-basketball/story/_/id/45888911/weber-state-hires-damian-lillard-basketball-gm", "cited": True, "tier": 1, "title": "ESPN: Weber State hires Lillard as GM", "excerpts": ["this time as general manager of Weber State, where he once starred"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def toy(section, beat, kicker, text, narration, claims, extra=None, sfx="", team=TEAM, number=0):
    """One toy-style scene. Beats and their `extra` keys are listed in RUNBOOK.md. sfx is added on top of the scene's own sounds."""
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "toy3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": ST, "team": team, "number": number, "skin": SKIN,
                                 "extra": {"hairStyle": "buzz", **(extra or {})}}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Damian Lillard", "logline": "The kid who shot at a tree, and the shots that ended two playoff series.",
    "format": "storyline", "mood": "hype", "narrated": True, "look": {"team": TEAM, "watermark": "0"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "pronunciations": {"Weber": "/wˈiːbɚ/", "Damian": "/dˈeɪmiən/", "Lillard": "/lˈɪlɚd/", "Achilles": "/əkˈɪliːz/"},
    "scenes": [
        toy("hook", "rule", "Guess who", "WHO ARE YOU?",
            "In this town, everybody shoots at a hoop. You? You shoot at a tree! But stay for the plot twist.",
            [c("As a kid he shot at tree branches shaped like a hoop", "SL", "NA", "N7")],
            {"mystery": True, "kid": True, "rule": ["IN THIS TOWN", "SHOOT AT A HOOP"], "crowd": {"prop": "ball", "s": 0.85}}),
        toy("tree", "run", "Oakland", "BYE, TREE",
            "One branch looks just like a rim. Perfect! Then, they cut it down.",
            [c("The branch was shaped like a rim, and the tree was later cut down", "NA", "N7", "SL")],
            {"mystery": True, "kid": True, "pov": [1]}),
        toy("crate", "home", "Grandpa to the rescue", "MILK CRATE HOOP",
            "Your grandpa nails a milk crate to a telephone pole. Boom. Home court!",
            [c("His grandfather nailed milk crates to a telephone pole as a hoop", "NA", "N7", "SL")],
            {"mystery": True, "sign": ["MILK CRATE", "ARENA"], "with": [{"s": 1.06, "tee": "#4f77c9", "hair": "#b9b9b9"}]}),
        toy("early", "reps", "Sunday, 9 am", "FIRST ONE HERE",
            "Every Sunday, before the gym opens, you're already waiting at the door.",
            [c("On Sunday mornings he was waiting when the recreation center was unlocked at 9", "CO")],
            {"mystery": True, "pov": [2], "kid": True, "kit": ["#2f6fb0", "#ffd45a"], "wall": ["SUNDAY", "9 AM"]}),
        toy("bench", "bench", "High school", "STUCK ON THE BENCH",
            "High school number two. You barely play. So, on to number three.",
            [c("At his second high school he was not playing much, and he transferred to a third, Oakland High", "SI", "CO", "WK")],
            {"mystery": True, "calm": True, "fit": "school", "kid": True}),
        toy("rank", "cut", "The scouts", "NUMBER 214",
            "The scouts give you two stars. One list ranks you two hundred fourteenth. Ouch!",
            [c("He was a two-star recruit", "WK"), c("247Sports listed him 214th", "AN")],
            {"mystery": True, "list": ["TOP RECRUITS"], "stamp": ["No. 214"]}),
        toy("utah", "travel", "College", "HELLO, UTAH",
            "So you fly to a small school in Utah: Weber State.",
            [c("He accepted a scholarship from Weber State in Ogden, Utah", "WK", "AN")],
            {"mystery": True, "from": "OAKLAND", "to": "OGDEN"}),
        toy("draft", "draft", "First twist", "PICK 6",
            "First twist: you go pick six! Then, Rookie of the Year. Every single vote!",
            [c("He was the sixth pick in 2012 and the unanimous Rookie of the Year", "RY", "WK")],
            {"mystery": True, "jacket": "#23262e", "screen": ["2012 DRAFT", "PICK 6"]}),
        toy("shot14", "shoot", "2014 playoffs", "0.9 SECONDS",
            "2014 playoffs. Down two. Under one second left... Bang! Series over!",
            [c("In Game 6 in 2014, down 98-96 with 0.9 seconds left, his three beat Houston 99-98 and won the series", "E4", "S4", "NA")],
            {"mystery": True, "oppKit": ["#e9e9ee", "#ba0c2f"], "sb": ["POR 96", "HOU 98"], "sb2": ["POR 99", "HOU 98"]}),
        toy("reveal", "reveal", "Plot twist", "WHO IS IT?",
            "Plot twist! The kid who shot at a tree just won a playoff series. You are Damian Lillard! Absolute menace.",
            [c("Damian Lillard's three clinched the series against Houston", "E4", "S4"), c("He shot at a tree as a kid", "SL", "N7")],
            {"screen": ["PLOT", "TWIST"], "at": 4.15, "text2": "IT'S DAME!"}),
        toy("shot19", "shoot", "2019 playoffs", "37 FEET!",
            "Five years later. Tie game. Thirty-seven feet away... Bang! Fifty points! And you wave goodbye.",
            [c("In Game 5 in 2019, tied at 115, his 37-foot three gave him 50 points and won the series 118-115; he waved goodbye", "E9", "C9", "NA")],
            {"oppKit": ["#0b6fb8", "#ef6a32"], "sb": ["POR 115", "OKC 115"], "sb2": ["POR 118", "OKC 115"]}),
        toy("quote", "podium", "Your real words", "BAD SHOT?",
            "Their star calls it a bad shot. Your real answer? Quote: it was a good shot.",
            [c("Paul George called it a bad shot; Lillard answered: It was a good shot", "NB", "E9", "C9")],
            {"jacket": "#23262e", "screen": ["BAD SHOT?", "GOOD SHOT"]}),
        toy("back", "trade", "2023 to 2025", "COMING HOME",
            "You get traded to Milwaukee. You tear your Achilles, and they let you go. Then Portland brings you home.",
            [c("Portland traded him to Milwaukee in 2023; he tore his Achilles in 2025, was waived, and signed back with Portland", "NN", "WK")],
            {"calm": True, "from": "MILWAUKEE", "to": "PORTLAND"}),
        toy("contest", "trophy", "Next twist", "ZERO GAMES. CHAMP!",
            "Next twist! You haven't played one game all season... and you win the three-point contest!",
            [c("He won the 2026 3-Point Contest without having played a game that season", "T3", "E3", "WK")],
            {"mates": 0, "sb": ["3-PT CONTEST", "2026 CHAMP"], "floor": "ALL-STAR"}),
        toy("gm", "home", "Last twist", "PLAYER AND BOSS",
            "Last twist! While you still play, your old college makes you general manager!",
            [c("Weber State named him general manager in August 2025, weeks after he re-signed with Portland", "GM", "GE")],
            {"kid": False, "fit": "suit", "jacket": "#4b2a83", "sign": ["WEBER STATE", "THE NEW GM"], "with": [{"s": 1.05, "tee": "#4b2a83", "hair": "#120d0a"}]}),
        toy("q", "lineup", "You pick", "LAST SHOT?",
            "One shot left. Who takes it? Damian? Kobe? Or Luka?",
            [c("Lillard has two series-ending buzzer-beaters", "E9", "E4", "NA")],
            {"faces": ["Luka Doncic", "Kobe Bryant"], "names": ["DAME", "LUKA", "KOBE"], "nums": [0, 77, 24], "skins": [SKIN, "#e3b48f", "#7d4f35"],
             "kits": [["#e03a3e", "#101014"], ["#fdb927", "#552583"], ["#552583", "#fdb927"]]}),
    ],
    "engagement_question": "Last shot: Dame, Luka or Kobe?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [ST]
META = {
    "title": "He Shot At A TREE... Wait For The Plot Twist 🌳😳🏀",
    "description": ("In this town, everybody shoots at a hoop... and you shoot at a tree. Live one NBA star's real life story through his eyes and "
                    "guess who you are before the reveal. Every twist is a real fact. Last shot of the game: Dame, Luka or Kobe? 👇\n\n"
                    "Facts from NBA.com, ESPN, Sports Illustrated, SLAM, Andscape, The Columbian, CBS News, NBC News, NBC Sports and Wikipedia; checked Dec 29, 2026.\n"
                    "Animated retelling, not affiliated with any player or team. Music: Chopin, Nocturne Op. 9 No. 2. Narration: computer-generated voice.\n\n"
                    "#NBA #DamianLillard #PlotTwist #Blazers #Shorts"),
    "tags": ["plot twist", "guess the player", "in this town", "NBA story", "Damian Lillard", "Dame Time", "Trail Blazers", "NBA"],
}
