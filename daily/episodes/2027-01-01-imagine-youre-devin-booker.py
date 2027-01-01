"""FRIDAY Jan 1, 2027: "Imagine you're Devin Booker" in the owner-approved TOY style, MYSTERY + PLOT TWIST format.
All facts fetched Jan 1, 2027.
"""
MAX_SECONDS = 90
ST = "Devin Booker"
SKIN = "#c68e66"
TEAM = "Suns"

SRC = [
    {"id": "AS", "url": "https://andscape.com/features/devin-booker-suns-number-change-2026-father-age/", "cited": True, "tier": 1, "title": "Andscape: why Booker changed to No. 15", "excerpts": ["Melvin's 15 was retired at Moss Point; a state rule barred wearing retired jerseys", "Willie Cauley-Stein already wore 15 at Kentucky, so Devin chose No. 1", "Marcus Morris had 15. I was just a rookie.", "Devin wore 15 with USA Basketball", "Melvin was brought to tears"]},
    {"id": "CK", "url": "https://cronkitenews.azpbs.org/2026/06/22/phoenix-suns-devin-booker-jersey-number/", "cited": True, "tier": 1, "title": "Cronkite News: Booker's number change", "excerpts": ["He wouldn't take it out of the rafters for me.", "Cauley-Stein wore it at Kentucky; Morris had it in Phoenix"]},
    {"id": "N15", "url": "https://www.nba.com/news/suns-all-star-guard-devin-booker-changes-jersey-number-to-no-15-in-honor-of-his-dad-melvin", "cited": True, "tier": 1, "title": "NBA.com: Booker changes to No. 15", "excerpts": ["I've been chasing 15 my whole career.", "wore No. 15 for the United States, winning gold in 2020 and 2024", "announced on Father's Day, June 21, 2026"]},
    {"id": "SN", "url": "https://www.nba.com/suns/news/devin-booker-a-new-chapter", "cited": True, "tier": 1, "title": "Suns: I've been chasing 15 my whole career", "excerpts": ["He arrived at Moss Point in 2011", "Devin had wanted No. 15 since high school", "switching to No. 15 for the 2026-27 season"]},
    {"id": "ES", "url": "https://africa.espn.com/espn/feature/story/_/id/30800991/the-rise-devin-booker", "cited": True, "tier": 1, "title": "ESPN: The rise of Devin Booker", "excerpts": ["BOOK GREW UP with his mom, Veronica Gutierrez, in Grand Rapids, Michigan", "spent 11 years playing in Europe and Asia", "He didn't start a single game", "drafted him 13th overall"]},
    {"id": "AD", "url": "https://andscape.com/features/suns-devin-booker-dad-pushed-him-to-go-farther-go-further-go-harder/", "cited": True, "tier": 1, "title": "Andscape: his dad pushed him to go harder", "excerpts": ["Melvin played in Italy, Turkey and Russia from 1999 to 2008", "moved from Michigan to Moss Point as a high school sophomore"]},
    {"id": "BR", "url": "https://bleacherreport.com/articles/2415868-kentuckys-devin-booker-is-living-his-fathers-dream", "cited": True, "tier": 1, "title": "Bleacher Report: living his father's dream", "excerpts": ["They took thousands of shots", "They have never played one-on-one; they agreed not to when Devin moved to Mississippi", "did not start a single game for Kentucky"]},
    {"id": "T10", "url": "https://www.nba.com/news/devin-booker-10-things-to-know?amp=1", "cited": True, "tier": 1, "title": "NBA.com: 10 things to know", "excerpts": ["At Kentucky he never started a game", "youngest player to reach 70 points"]},
    {"id": "BIO", "url": "https://www.nba.com/player/1626164/devin-booker/bio", "cited": True, "tier": 1, "title": "NBA.com: Devin Booker bio", "excerpts": ["#15, guard, Phoenix Suns", "13th overall, 2015", "70 points at Boston on March 24, 2017"]},
    {"id": "LK", "url": "https://www.nba.com/lakers/news/160323_kobeshoes", "cited": True, "tier": 1, "title": "Lakers.com: Kobe's shoes", "excerpts": ["To Book Be Legendary", "28 points as a 19-year-old rookie, March 23, 2016"]},
    {"id": "BK", "url": "https://bleacherreport.com/articles/2627284-kobe-bryant-signs-shoes-for-suns-devin-booker-tells-rookie-to-be-legendary", "cited": True, "tier": 1, "title": "Bleacher Report: Be Legendary", "excerpts": ["Be Legendary, to the 19-year-old rookie", "Booker scored 28 points; Lakers lost 119-107"]},
    {"id": "N70", "url": "https://www.nba.com/news/phoenix-suns-devin-booker-makes-history-just-second-season", "cited": True, "tier": 1, "title": "NBA.com: 70 points at 20", "excerpts": ["At 20 years and 145 days, the youngest player to score 70", "Boston won 130-120"]},
    {"id": "E70", "url": "https://africa.espn.com/nba/story/_/id/18997459/devin-booker-phoenix-suns-scores-70-points-loss-boston-celtics", "cited": True, "tier": 1, "title": "ESPN: 70 points in loss to Celtics", "excerpts": ["youngest player to score 70, or even 60, points in a game", "Boston 130, Phoenix 120"]},
    {"id": "AP", "url": "https://www.news4jax.com/sports/2021/07/29/us-trio-puts-nba-finals-behind-turns-focus-to-olympic-gold/", "cited": True, "tier": 1, "title": "AP: US trio puts NBA Finals behind", "excerpts": ["Booker, Holiday and Middleton flew together to Tokyo", "The Bucks beat the Suns in Game 6 of the NBA Finals the Tuesday before"]},
    {"id": "YF", "url": "https://sports.yahoo.com/flight-of-antsy-suns-star-and-bucks-duo-flip-from-nba-finals-foes-to-olympic-teammates-093003090.html", "cited": True, "tier": 1, "title": "Yahoo Sports: from Finals foes to Olympic teammates", "excerpts": ["a private plane for Booker, Middleton and Holiday, all bound for Tokyo"]},
    {"id": "GL", "url": "https://arizonasports.com/empire-of-the-suns/devin-booker-wins-olympic-gold-medal-kevin-durant-leads-usa-over-france", "cited": True, "tier": 1, "title": "Arizona Sports: Booker wins Olympic gold", "excerpts": ["Booker won gold as the USA beat France 87-82"]},
    {"id": "YG", "url": "https://news.yahoo.com/summer-of-jrue-an-nba-title-and-olympic-gold-medal-in-17-days-064743604.html", "cited": True, "tier": 1, "title": "Yahoo Sports: an NBA title and Olympic gold", "excerpts": ["Holiday and Middleton won the NBA title with the Bucks, then Olympic gold"]},
    {"id": "DM", "url": "https://arizonasports.com/nba/phoenix-suns/devin-booker-december-playoff-mix", "cited": True, "tier": 1, "title": "Arizona Sports: Booker's elite December (Jan 1, 2027)", "excerpts": ["11 30-point games in the month, breaking his own Suns franchise record"]},
    {"id": "YB", "url": "https://www.yardbarker.com/nba/articles/watch_devin_booker_hits_30_for_the_11th_time_in_december_against_knicks/s1_17668_44784986", "cited": True, "tier": 2, "title": "Yardbarker: 30 for the 11th time in December", "excerpts": ["11 games of 30-plus points in December, a franchise record"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def toy(section, beat, kicker, text, narration, claims, extra=None, sfx="", team=TEAM, number=1):
    """One toy-style scene. Beats and their `extra` keys are listed in RUNBOOK.md. sfx is added on top of the scene's own sounds."""
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "toy3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": ST, "team": team, "number": number, "skin": SKIN,
                                 "extra": {"hairStyle": "cap", **(extra or {})}}},
            "claims": claims}


NAVY = ["#16285c", "#ffffff"]
LAKERS = ["#f5b82e", "#552583"]

SCRIPT = {
    "title": "Imagine you're Devin Booker", "logline": "The star who chased his dad's jersey number for fifteen years.",
    "format": "storyline", "mood": "hype", "narrated": True, "look": {"team": TEAM, "watermark": "15"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "pronunciations": {},
    "scenes": [
        toy("hook", "rule", "Guess who", "WHO ARE YOU?",
            "In this league, everybody picks a number. You? The one you want is taken... for fifteen years! But stay for the plot twist.",
            [c("He wanted No. 15 since arriving at his father's high school in 2011 and first wore it in the NBA in 2026-27", "SN", "N15", "AS")],
            {"mystery": True, "rule": ["IN THIS LEAGUE", "PICK A NUMBER"], "crowd": {"prop": "none", "s": 1.05}}),
        toy("home", "home", "Rewind", "MICHIGAN",
            "Rewind! You grow up in Michigan with mom. Your dad plays pro ball overseas.",
            [c("He grew up with his mother in Grand Rapids, Michigan, while his father played professionally overseas", "ES", "AD")],
            {"mystery": True, "sign": ["GRAND RAPIDS", "MICHIGAN"], "snow": True, "pov": [1], "with": [{"s": 0.98, "tee": "#c75a86", "hair": "#2a1a12", "len": 0.1}]}),
        toy("move", "travel", "Tenth grade", "MOVE TO DAD",
            "Tenth grade. You move to Mississippi to live with dad.",
            [c("As a sophomore he moved to Moss Point, Mississippi, to live with his father", "AD", "BR", "ES")],
            {"mystery": True, "from": "MICHIGAN", "to": "MISSISSIPPI"}),
        toy("work", "reps", "Every day", "1,000s OF SHOTS",
            "Thousands of shots together. One deal: you never play one on one.",
            [c("They took thousands of shots together and agreed never to play one-on-one", "BR")],
            {"mystery": True, "kid": True, "pov": [1], "kit": ["#2c5f9e", "#ffd45a"], "num": 2, "wall": ["THOUSANDS", "OF SHOTS"]}),
        toy("school", "cut", "New school", "NO. 15?",
            "New team. You want number fifteen. Nope! It's retired. For who? Your own dad!",
            [c("His father's No. 15 was retired at the high school, so he could not wear it there", "AS", "CK")],
            {"mystery": True, "kid": True, "pov": [0], "list": ["NUMBER 15"], "stamp": ["RETIRED"]}),
        toy("college", "bench", "College", "TAKEN AGAIN",
            "College? Fifteen is taken again! So you wear number one. And you never start a game.",
            [c("A teammate already wore 15 at Kentucky, so he chose No. 1", "AS", "CK"),
             c("He did not start a single game at Kentucky", "ES", "T10", "BR")],
            {"mystery": True, "fit": "school", "kit": ["#1f4fbf", "#ffffff"], "num": 1}),
        toy("draft", "draft", "2015", "PICK 13",
            "The pros? Pick thirteen! And fifteen? A veteran has it. Pain!",
            [c("Phoenix drafted him 13th in 2015; a veteran team-mate had No. 15", "BIO", "AS", "CK")],
            {"mystery": True, "screen": ["2015 DRAFT", "PICK 13"]}),
        toy("kobe", "drive", "Rookie year", "28 AT AGE 19",
            "You're nineteen. Kobe Bryant's last visit. You score 28! He signs his shoes for you: Be Legendary.",
            [c("At 19 he scored 28 in Kobe Bryant's last game in Phoenix, and Bryant signed shoes for him with the words Be Legendary", "LK", "BK")],
            {"mystery": True, "faces": ["Kobe Bryant"], "oppNum": 24, "oppKit": LAKERS, "sb": ["ROOKIE", "AGE 19"], "sb2": ["28 POINTS", "BE LEGENDARY"]}),
        toy("reveal", "reveal", "Plot twist", "WHO IS IT?",
            "One year later, the kid who never started in college scores seventy! Youngest ever! You are Devin Booker! And your team still loses!",
            [c("On March 24, 2017, at 20, he became the youngest player to score 70 in a game, in a 130-120 loss at Boston", "N70", "E70", "BIO"),
             c("He never started a college game", "T10", "ES")],
            {"screen": ["70 POINTS", "AGE 20"], "at": 4.45, "text2": "IT'S BOOKER!"}),
        toy("finals", "bench", "2021 Finals", "SO CLOSE...",
            "Then, your first Finals! You lose to Milwaukee. That hurts!",
            [c("Phoenix lost the 2021 Finals to Milwaukee in six games", "AP", "YF")],
            {"wall": ["2021 FINALS", "LOST IN 6"]}),
        toy("flight", "travel", "Days later", "AWKWARD!",
            "Days later, you fly to the Olympics with two guys who just beat you. Awkward!",
            [c("He flew to the Tokyo Olympics with two Milwaukee players days after losing the Finals to them", "AP", "YF")],
            {"from": "FINALS", "to": "TOKYO"}),
        toy("gold", "podium", "Tokyo", "GOLD!",
            "But together, you win gold! And your Team USA number? Fifteen!",
            [c("He won Olympic gold with both Milwaukee players as team-mates", "GL", "YG"),
             c("He wore No. 15 for Team USA", "N15", "AS")],
            {"fit": "school", "kit": NAVY, "num": 15, "screen": ["GOLD MEDAL", "TOKYO"], "party": True}, number=15),
        toy("fathersday", "home", "Father's Day 2026", "FOR DAD",
            "Then, Father's Day, 2026. You surprise dad with your new jersey. Fifteen! He's in tears.",
            [c("On Father's Day 2026 he surprised his father with a No. 15 Suns jersey, and his father was brought to tears", "AS", "N15")],
            {"kid": False, "calm": True, "fit": "jersey", "time": "sunset", "sign": ["FATHER'S DAY", "NO. 15"], "with": [{"s": 1.02, "tee": "#4f7fb8", "hair": "#120d0a"}]}, number=15),
        toy("quote", "run", "His real words", "FINALLY 15!",
            "Your real words? Quote: I've been chasing fifteen my whole career.",
            [c("He said: I've been chasing 15 my whole career", "N15", "SN")],
            {"fit": "jersey", "city": True, "runner": {"tee": "#4f7fb8", "pants": "#2f3a55", "hair": "#120d0a", "s": 1.02}, "seed": 9}, number=15),
        toy("december", "dunk", "December 2026", "TEAM RECORD",
            "And December, wearing fifteen? You score thirty or more eleven times! Team record for a month!",
            [c("He had 11 games of 30 or more points in December 2026, a Suns record for a month", "DM", "YB"),
             c("He wears No. 15 this season", "BIO", "SN")],
            {"oppKit": ["#e9e9ee", "#3a3f55"], "sb": ["DECEMBER", "30+ POINTS"], "sb2": ["11 TIMES", "RECORD"]}, number=15),
        toy("q", "lineup", "You pick", "BEST SCORER?",
            "So, who's the best scorer? Is it Booker, Luka, or Shai?",
            [c("Booker set a Suns record with 11 games of 30 or more points in December 2026", "DM", "YB")],
            {"faces": ["Luka Doncic", "Shai Gilgeous-Alexander"], "names": ["BOOKER", "LUKA", "SHAI"], "nums": [15, 77, 2], "skins": [SKIN, "#e3b48f", "#7d4c34"],
             "kits": [["#1d1160", "#e56020"], ["#552583", "#fdb927"], ["#007ac1", "#ef3b24"]]}, number=15),
    ],
    "engagement_question": "Who's the best scorer: Booker, Luka or Shai?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [ST]
META = {
    "title": "His Number Was ALWAYS TAKEN... Wait For The Plot Twist 🔢😳🏀",
    "description": ("In this league, everybody picks a number... and the one you want is taken for 15 years. Live one NBA star's real life story through his eyes and "
                    "guess who you are before the reveal. Every twist is a real fact. Who's the best scorer: Booker, Luka or Shai? 👇\n\n"
                    "Facts from NBA.com, ESPN, Andscape, Cronkite News, AP, Yahoo Sports, Arizona Sports, Bleacher Report, Lakers.com and Yardbarker; "
                    "checked Jan 1, 2027 (December stats through Dec 31, 2026).\n"
                    "Animated retelling, not affiliated with any player or team. Music: Chopin, Nocturne Op. 9 No. 2. Narration: computer-generated voice.\n\n"
                    "#NBA #DevinBooker #PlotTwist #Suns #Shorts"),
    "tags": ["plot twist", "guess the player", "in this town", "NBA story", "Devin Booker", "Suns", "Kobe Bryant", "NBA"],
}
