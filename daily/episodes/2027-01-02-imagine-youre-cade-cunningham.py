"""SATURDAY Jan 2, 2027: "Imagine you're Cade Cunningham" in the owner-approved TOY style, MYSTERY + PLOT TWIST format.
All facts fetched Jan 2, 2027. He is out with right knee tendinopathy since Nov 22, 2026 (the script makes no claim that he is playing now).
"""
MAX_SECONDS = 90
ST = "Cade Cunningham"
SKIN = "#c98d62"
TEAM = "Pistons"

SRC = [
    {"id": "WP", "url": "https://en.wikipedia.org/wiki/Cade_Cunningham", "cited": True, "tier": 2, "title": "Wikipedia: Cade Cunningham", "excerpts": ["Grew up as a quarterback", "Senior year: 25-0 team at Montverde", "2022-23: only 12 games, stress fracture in left shin, surgery ended his season", "2025-26: 60 wins", "Trailed Orlando 3-1 and won in seven; 45 points in Game 5", "Nov 12, 2026: 52 points, 11 assists, no turnovers"]},
    {"id": "BD", "url": "https://boardroom.tv/?p=123984", "cited": True, "tier": 1, "title": "Boardroom: Cade Cunningham", "excerpts": ["My dad was a football player, so I was growing up playing football", "I realized I didn't really care for football practice at all", "My brother was already hooping"]},
    {"id": "SK", "url": "https://widgets.sportskeeda.com/basketball/news-cade-cunningham-claims-replace-240-000-000-qb-cowboys-fueling-debate-nba-nfl-athletes-switching-sports", "cited": True, "tier": 2, "title": "Sportskeeda: Cade the quarterback", "excerpts": ["a quarterback before switching to basketball after watching his older brother play"]},
    {"id": "QB", "url": "https://www.si.com/nfl/lions/news/cade-cunningham-has-quarterback-mentality", "cited": True, "tier": 1, "title": "SI: Cade has a quarterback mentality", "excerpts": ["His father, Keith, was a standout high school quarterback in Texas"]},
    {"id": "NK", "url": "https://about.nike.com/en-GB/magazine/cade-cunninghams-composure-is-years-in-the-making", "cited": True, "tier": 1, "title": "Nike Magazine: Cade's composure", "excerpts": ["I was watching my brother play, and I just fell in love with the game", "All the losses have made me the player I am and have allowed me to win the way I have lately"]},
    {"id": "AO", "url": "https://www.aol.com/sports/rising-1-college-offer-potential-153223905.html", "cited": True, "tier": 1, "title": "Yahoo Sports: from 1 offer to No. 1", "excerpts": ["Boynton thought he was a senior", "I offered him on the spot", "Montverde went undefeated"]},
    {"id": "SO", "url": "https://www.si.com/college/oklahomastate/basketball/boynton-cunningham-underwood", "cited": True, "tier": 1, "title": "SI: Boynton's offer", "excerpts": ["It started my freshman year in a practice before any games"]},
    {"id": "CB", "url": "https://www.cbssports.com/college-basketball/news/no-1-recruit-cade-cunningham-sticking-with-oklahoma-state-commitment-despite-postseason-ban-in-2021", "cited": True, "tier": 1, "title": "CBS Sports: No. 1 recruit sticks with Oklahoma State", "excerpts": ["No. 1 prospect in the Class of 2020", "NCAA banned OSU from the postseason", "considered the G League, overseas and transferring, then stayed"]},
    {"id": "ES", "url": "https://africa.espn.com/mens-college-basketball/story/_/id/29430242/cade-cunningham-mike-boynton-reason-stayed-ok-state", "cited": True, "tier": 1, "title": "ESPN: why he stayed", "excerpts": ["He had considered going pro because of the postseason ban", "Coach Boynton's who I wanted to play for"]},
    {"id": "BIO", "url": "https://www.nba.com/player/1630595/cade-cunningham/bio", "cited": True, "tier": 1, "title": "NBA.com: Cade Cunningham bio", "excerpts": ["#2, guard, Detroit Pistons", "No. 1 overall pick in 2021"]},
    {"id": "RI", "url": "https://www.nba.com/news/cade-cunningham-fueling-pistons-rise", "cited": True, "tier": 1, "title": "NBA.com: Cunningham fueling Pistons' rise", "excerpts": ["Drafted No. 1 overall in 2021", "missed virtually all of 2022-23 with a fractured shin", "28 straight losses in 2023-24"]},
    {"id": "FS", "url": "https://www.flashscore.com/news/basketball-nba-the-story-of-cade-cunningham-how-hardships-fuelled-his-rise-to-become-detroit-s-superstar/l4RVE31E/", "cited": True, "tier": 2, "title": "Flashscore: the story of Cade Cunningham", "excerpts": ["Stress fracture in his left shin, requiring surgery", "60-22 and the No. 1 seed", "45 points in Game 5 against Orlando"]},
    {"id": "L27", "url": "https://www.nba.com/news/pistons-set-record-with-27th-straight-loss", "cited": True, "tier": 1, "title": "NBA.com: 27th straight loss", "excerpts": ["27th straight loss, 118-112 to Brooklyn, a single-season record", "Cunningham scored 41", "overall record is 28 straight"]},
    {"id": "C27", "url": "https://www.cbssports.com/nba/news/pistons-set-single-season-record-with-27th-straight-loss-as-cunninghams-41-not-enough-against-nets", "cited": True, "tier": 1, "title": "AP: 27th straight loss", "excerpts": ["41 points, 37 in the second half", "Detroit is 2-28"]},
    {"id": "TU", "url": "https://www.cbssports.com/nba/news/pistons-drastic-turnaround-losing-streak-first-place/", "cited": True, "tier": 1, "title": "CBS Sports: the drastic turnaround", "excerpts": ["an NBA-record-tying 28 games", "14-68, the worst season in franchise history"]},
    {"id": "SF", "url": "https://www.si.com/nba/pistons/onsi/final-takeaways-from-detroit-pistons-2026-campaign-01ks3mnpxhjs", "cited": True, "tier": 1, "title": "SI: Pistons' 2026 campaign", "excerpts": ["60-22, No. 1 seed in the East", "beat the Magic after trailing 3-1"]},
    {"id": "CD", "url": "https://www.cbsnews.com/detroit/news/pistons-cunningham-duren-all-nba-team/", "cited": True, "tier": 1, "title": "CBS Detroit: All-NBA", "excerpts": ["60-22, No. 1 seed in the East"]},
    {"id": "LU", "url": "https://www.nba.com/news/cade-cunningham-out-collapsed-lung", "cited": True, "tier": 1, "title": "NBA.com: collapsed lung", "excerpts": ["left lung pneumothorax (collapsed lung), March 2026"]},
    {"id": "LR", "url": "https://bleacherreport.com/articles/25416018-cade-cunningham-talks-return-collapsed-lung-pistons-star-has-double-double-win", "cited": True, "tier": 1, "title": "Bleacher Report: return from collapsed lung", "excerpts": ["returned April 8, 2026, his first game since March 17"]},
    {"id": "G7", "url": "https://www.foxsports.com/articles/nba/cunningham-and-harris-help-pistons-finish-comeback-for-first-playoff-series-win-in-18-years", "cited": True, "tier": 1, "title": "Fox Sports: first series win in 18 years", "excerpts": ["overcame a 3-1 series deficit", "first playoff series win in 18 years"]},
    {"id": "N52", "url": "https://www.nba.com/news/cade-cunningham-50-points-no-turnovers-pistons-wizards", "cited": True, "tier": 1, "title": "NBA.com: 52 points, no turnovers", "excerpts": ["first player in NBA history to record a 50+ point, 10+ assist game with zero turnovers"]},
    {"id": "E52", "url": "https://africa.espn.com/nba/recap/_/gameId/401909977", "cited": True, "tier": 1, "title": "ESPN: 52 points vs Wizards", "excerpts": ["first with 50 points, 10 assists and no turnovers since turnovers were tracked in 1977-78"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def toy(section, beat, kicker, text, narration, claims, extra=None, sfx="", team=TEAM, number=2):
    """One toy-style scene. Beats and their `extra` keys are listed in RUNBOOK.md. sfx is added on top of the scene's own sounds."""
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "toy3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": ST, "team": team, "number": number, "skin": SKIN,
                                 "extra": {"hairStyle": "afro", **(extra or {})}}},
            "claims": claims}


OSU = ["#f26a1b", "#15151a"]
OPP = ["#e9e9ee", "#3a3f55"]

SCRIPT = {
    "title": "Imagine you're Cade Cunningham", "logline": "The No. 1 pick who lost 28 in a row, then won 60.",
    "format": "storyline", "mood": "hype", "narrated": True, "look": {"team": TEAM, "watermark": "2"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "pronunciations": {},
    "scenes": [
        toy("hook", "rule", "Guess who", "WHO ARE YOU?",
            "In this league, the number one pick saves the team. You? You lose twenty-eight in a row! But wait for the plot twist.",
            [c("He was the No. 1 pick in 2021 and he and his team lost 28 straight games in 2023-24", "RI", "TU", "BIO")],
            {"mystery": True, "rule": ["THE NO. 1 PICK", "SAVES THE TEAM"], "crowd": {"prop": "ball", "s": 1.05}}),
        toy("home", "home", "Rewind", "TEXAS",
            "Rewind! Arlington, Texas. You're a quarterback, like dad. One problem. You don't like practice!",
            [c("He grew up in Arlington, Texas, playing quarterback; his father played quarterback; he did not care for football practice", "BD", "WP", "SK", "QB")],
            {"mystery": True, "sign": ["ARLINGTON", "TEXAS"], "pov": [1], "with": [{"s": 1.04, "tee": "#3f6fb0", "hair": "#120d0a"}]}),
        toy("brother", "run", "Big brother", "BYE, FOOTBALL",
            "Your big brother hoops. You fall in love with it. Goodbye, football!",
            [c("He fell in love with basketball watching his older brother play and switched from football", "NK", "BD", "SK")],
            {"mystery": True, "kid": True, "runner": {"tee": "#d8572f", "pants": "#2f3a55", "hair": "#120d0a", "s": 1.0}, "seed": 5}),
        toy("offer", "reps", "Ninth grade", "A SENIOR?",
            "Ninth grade. A college coach thinks you're a senior. Nope! Freshman! Scholarship offer, on the spot!",
            [c("An Oklahoma State assistant thought he was a senior and offered him a scholarship on the spot as a high school freshman", "AO", "SO")],
            {"mystery": True, "kid": True, "pov": [1], "kit": ["#1f4f9e", "#ffffff"], "num": 2, "wall": ["SENIOR?", "FRESHMAN!"]}),
        toy("florida", "travel", "New school", "25 AND 0",
            "New school in Florida. Your senior team? Twenty-five and zero! Absolute menace!",
            [c("He moved to Montverde Academy in Florida, where his senior team went 25-0", "WP", "AO")],
            {"mystery": True, "from": "TEXAS", "to": "FLORIDA"}),
        toy("ban", "podium", "Top recruit", "YOU STAY!",
            "You're the top recruit in America. Then your college gets a postseason ban! You could leave. You stay!",
            [c("The No. 1 recruit of 2020 stayed with Oklahoma State after the NCAA gave it a postseason ban, having considered other options", "CB", "ES")],
            {"mystery": True, "fit": "school", "kit": OSU, "num": 2, "screen": ["POSTSEASON", "BAN"]}),
        toy("draft", "draft", "2021", "PICK 1!",
            "The pros? Pick number one! Easy, right?",
            [c("Detroit drafted him No. 1 overall in 2021", "BIO", "RI")],
            {"mystery": True, "screen": ["2021 DRAFT", "PICK 1"]}),
        toy("shin", "cut", "Year two", "12 GAMES",
            "Nope! Year two, your shin fractures. Surgery. Done after twelve games.",
            [c("In 2022-23 he played 12 games before a stress fracture in his shin needed season-ending surgery", "WP", "FS", "RI")],
            {"mystery": True, "list": ["SEASON TWO"], "stamp": ["OVER"]}),
        toy("losing", "drive", "Year three", "41... AND LOSE",
            "Year three. You lose. And lose. One night, you score forty-one! And lose again. Pain!",
            [c("He scored 41 points in the 27th straight loss, 118-112 to Brooklyn", "L27", "C27")],
            {"mystery": True, "oppKit": OPP, "sb": ["LOSSES", "26 STRAIGHT"], "sb2": ["41 POINTS", "27 STRAIGHT"]}),
        toy("reveal", "reveal", "Plot twist", "WHO IS IT?",
            "Twenty-eight straight losses. That ties the record! Who are you? You are Cade Cunningham! Now, the plot twist.",
            [c("The 28-game losing streak tied the NBA record", "TU", "L27")],
            {"screen": ["28 STRAIGHT", "LOSSES"], "at": 3.85, "text2": "IT'S CADE!"}),
        toy("sixty", "dunk", "Two years later", "60 WINS!",
            "Two years later, Detroit wins sixty games! First place in the East!",
            [c("Detroit went from 14-68 in 2023-24, the worst season in its history, to 60-22 and the No. 1 seed in the East in 2025-26", "TU", "SF", "CD")],
            {"oppKit": OPP, "sb": ["2024", "14 WINS"], "sb2": ["2026", "60 WINS"]}),
        toy("lung", "bench", "March 2026", "3 WEEKS OUT",
            "But in March, you chase a loose ball. Your lung collapses. Three weeks later, you're back.",
            [c("He suffered a collapsed lung on March 17, 2026 after diving for a loose ball and returned on April 8", "LU", "LR", "WP")],
            {"calm": True, "wall": ["MARCH 2026", "OUT"]}),
        toy("comeback", "shoot", "Playoffs", "45 POINTS!",
            "Playoffs. Down three games to one. You score forty-five! And you win the series. Detroit's first in eighteen years!",
            [c("Down 3-1 to Orlando, he scored 45 in Game 5 and Detroit won in seven, its first playoff series win in 18 years", "WP", "FS", "G7", "SF")],
            {"oppKit": OPP, "sb": ["SERIES", "DOWN 3-1"], "sb2": ["SERIES", "WON 4-3"]}),
        toy("fiftytwo", "podium", "November 2026", "52 - 11 - 0",
            "And this November? Fifty-two points, eleven assists, zero turnovers. Nobody ever did that before!",
            [c("On Nov 12, 2026 he became the first player on record with 50+ points, 10+ assists and no turnovers in a game", "N52", "E52")],
            {"fit": "jersey", "screen": ["52 PTS 11 AST", "0 TURNOVERS"], "party": True}),
        toy("quote", "run", "His real words", "THE LOSSES",
            "Your real words? Quote: All the losses have made me the player I am.",
            [c("He said: All the losses have made me the player I am", "NK")],
            {"fit": "jersey", "city": True, "time": "sunset", "runner": {"tee": "#4f7fb8", "pants": "#2f3a55", "hair": "#120d0a", "s": 1.02}, "seed": 9}),
        toy("q", "lineup", "You pick", "WHO YOU GOT?",
            "So, who's the best guard in the East? Cade, or Jalen Brunson?",
            [c("He was drafted by and plays guard for Detroit", "BIO")],
            {"faces": ["Jalen Brunson"], "names": ["CADE", "BRUNSON"], "nums": [2, 11], "skins": [SKIN, "#b07a55"],
             "kits": [["#1d42ba", "#c8102e"], ["#006bb6", "#f58426"]]}),
    ],
    "engagement_question": "Best guard in the East: Cade or Brunson?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [ST]
META = {
    "title": "He Lost 28 Games IN A ROW... Wait For The Plot Twist 😳📉🏀",
    "description": ("In this league, the number one pick saves the team... and yours loses 28 in a row. Live one NBA star's real life story through his eyes and "
                    "guess who you are before the reveal. Every twist is a real fact. Best guard in the East: Cade or Brunson? 👇\n\n"
                    "Facts from NBA.com, ESPN, AP, CBS Sports, Sports Illustrated, Yahoo Sports, Fox Sports, Boardroom, Nike Magazine, Bleacher Report, Flashscore, Sportskeeda and Wikipedia; "
                    "checked Jan 2, 2027.\n"
                    "Animated retelling, not affiliated with any player or team. Music: Chopin, Nocturne Op. 9 No. 2. Narration: computer-generated voice.\n\n"
                    "#NBA #CadeCunningham #PlotTwist #Pistons #Shorts"),
    "tags": ["plot twist", "guess the player", "in this town", "NBA story", "Cade Cunningham", "Pistons", "Detroit", "NBA"],
}
