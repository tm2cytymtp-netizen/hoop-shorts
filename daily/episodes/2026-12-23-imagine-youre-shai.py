"""WEDNESDAY Dec 23, 2026: "Imagine you're Shai Gilgeous-Alexander". First episode in the owner-approved TOY style (3d/toy) with the
cartoon-hype voice, opening with our own take on the "In this town..." format. MYSTERY + PLOT TWIST version (owner, Dec 23): lived through the player's eyes, face hidden until the reveal. Facts fetched Dec 22, 2026. Copy this file for new ones.
"""
MAX_SECONDS = 90
ST = "Shai Gilgeous-Alexander"
SKIN = "#7d4c34"
TEAM = "Thunder"

SRC = [
    {"id": "CE", "url": "https://thecanadianencyclopedia.ca/en/article/shai-gilgeous-alexander", "cited": True, "tier": 1,
     "title": "The Canadian Encyclopedia: Shai Gilgeous-Alexander",
     "excerpts": ["born 12 July 1998 in Toronto, ON", "moved to Hamilton, Ontario, at the age of 10 with his mother",
                  "Charmaine was a track athlete who represented Antigua and Barbuda at the 1992 Olympic Summer Games in Barcelona",
                  "he was cut from the school's basketball team in Grade 9",
                  "initially ranked seventh among seven players signed by Wildcats head coach John Calipari",
                  "picked 11th overall by Charlotte in 2018, then traded to the Clippers on draft night",
                  "traded to Oklahoma City on 10 July 2019 in the Paul George deal",
                  "fourth player to win the scoring title, regular season MVP, Finals MVP and a championship in the same season (Abdul-Jabbar, Jordan, O'Neal)",
                  "On 12 March 2026 he scored 20+ points in a 127th straight game, breaking Wilt Chamberlain's record from 1963"]},
    {"id": "ES", "url": "https://www.espn.com/nba/story/_/id/39895896/from-window-shopping-mvp-shortlist-shai-gilgeous-alexander-improbable-two-decade-rise",
     "cited": True, "tier": 1, "title": "ESPN: Inside Shai Gilgeous-Alexander's improbable two-decade rise",
     "excerpts": ["competing in the 400 meters at the 1992 Summer Olympics in Barcelona for Antigua and Barbuda",
                  "He didn't make his high school's varsity team as a freshman", "I've always just gotten better",
                  "he has dreamed of winning an MVP since he was 6 years old", "11th pick in the 2018 NBA draft"]},
    {"id": "EB", "url": "https://www.espn.com/nba/player/bio/_/id/4278073", "cited": True, "tier": 1, "title": "ESPN: Shai Gilgeous-Alexander bio",
     "excerpts": ["MVP: 2026, 2025", "Finals MVP: 2025", "2018: Rd 1, Pk 11 (CHA)", "#2", "Birthdate 7/12/1998"]},
    {"id": "BR", "url": "https://www.basketball-reference.com/players/g/gilgesh01.html", "cited": True, "tier": 1,
     "title": "Basketball-Reference: Shai Gilgeous-Alexander",
     "excerpts": ["2021-22: 24.5 PPG", "2022-23: 31.4 PPG", "2024-25: 32.7 PPG, scoring champion", "2025 NBA champion", "2x MVP"]},
    {"id": "CW", "url": "https://cbssports.com/nba/news/shai-gilgeous-alexander-sga-scoring-record-wilt-chamberlain", "cited": True, "tier": 1,
     "title": "CBS Sports: SGA breaks Wilt Chamberlain's 20-point streak record",
     "excerpts": ["scoring 20+ points in his 127th consecutive NBA game", "Shai: 127, Wilt: 126"]},
    {"id": "TS", "url": "https://www.pressreader.com/canada/toronto-star/20180315/282170766674074", "cited": True, "tier": 1,
     "title": "Toronto Star, Mar 15 2018: Grade 9 cut leads Kentucky into the tournament",
     "excerpts": ["He didn't make the junior team", "chosen as team MVP as the Knights won the city championship"]},
    {"id": "TS2", "url": "https://www.pressreader.com/canada/toronto-star/20190205/282441350332718", "cited": True, "tier": 1,
     "title": "Toronto Star, Feb 5 2019", "excerpts": ["cut from the second-best team at his high school in Hamilton"]},
    {"id": "CT", "url": "https://picks-s1.cbssports.com/nba/news/thunders-shai-gilgeous-alexander-reflects-on-trade-from-clippers-id-say-it-worked-out-in-my-favor/",
     "cited": True, "tier": 1, "title": "CBS Sports: SGA reflects on the trade",
     "excerpts": ["I'd say it worked out in my favor", "The Thunder added forward Jalen Williams with the No. 12 pick in the 2022 NBA Draft"]},
    {"id": "BL", "url": "https://bleacherreport.com/articles/25444934-full-paul-george-trade-return-after-2026-nba-draft-finalizes-thunder-clippers-blockbuster",
     "cited": True, "tier": 2, "title": "Bleacher Report: full Paul George trade return", "excerpts": ["Jalen Williams (No. 12 pick in 2022 NBA draft)"]},
    {"id": "E2", "url": "https://www.espn.com/nba/story/_/id/45443512/nba-finals-2025-how-paul-george-blockbusters-built-thunder-pacers", "cited": True,
     "tier": 1, "title": "ESPN: how the Paul George blockbusters built the finalists", "excerpts": ["draft picks that have yielded All-Star Jalen Williams"]},
    {"id": "SI", "url": "https://www.si.com/sportsperson/shai-gilgeous-alexander-is-2025-sportsperson-of-the-year", "cited": True, "tier": 1,
     "title": "Sports Illustrated: 2025 Sportsperson of the Year",
     "excerpts": ["cut from his high school's version of a junior varsity team", "MVP, scoring champion and Finals MVP"]},
    {"id": "CB", "url": "https://www.cbssports.com/nba/news/shai-gilgeous-alexander-mvp-thunder-back-to-back/", "cited": True, "tier": 1,
     "title": "CBS Sports: SGA named 2025-26 MVP", "excerpts": ["just 14th player to win back-to-back awards"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def toy(section, beat, kicker, text, narration, claims, extra=None, sfx="", team=TEAM, number=2):
    """One toy-style scene. Beats and their `extra` keys are listed in RUNBOOK.md. sfx is added on top of the scene's own sounds."""
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "toy3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": ST, "team": team, "number": number, "skin": SKIN, "extra": extra or {}}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Shai Gilgeous-Alexander", "logline": "Cut from the school team, now back-to-back MVP.",
    "format": "storyline", "mood": "hype", "narrated": True, "look": {"team": TEAM, "watermark": "2"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "pronunciations": {"favor": "/fˈeɪːvəɹ/"},
    "scenes": [
        toy("hook", "rule", "Guess who", "WHO ARE YOU?",
            "In this town, everybody wants to make the team. You try out, and you get cut! But stay for the plot twist.",
            [c("He was cut from the junior team at his Hamilton high school in Grade 9", "CE", "TS", "SI")],
            {"mystery": True, "rule": ["IN THIS TOWN", "EVERYBODY HOOPS"], "crowd": {"prop": "ball"}, "kid": True}),
        toy("cut", "cut", "Grade 9", "YOU GOT CUT",
            "Grade nine. You look for your name on the list. It's not there. Not even on the second-best team!",
            [c("He failed to make the second-best team at his high school", "TS2", "CE")],
            {"mystery": True, "pov": [0, 1], "list": ["TEAM LIST"]}),
        toy("home", "home", "Hamilton", "MOM SAYS STAY",
            "You want to leave, and move back to Toronto with your dad. But your mom says: stay! Play for the lower team.",
            [c("After being cut he wanted to move back to Toronto with his father; his mother encouraged him to stay and play on a lower-level squad", "CE")],
            {"mystery": True, "pov": [1], "sign": ["HAMILTON", "ONTARIO"], "with": [{"s": 0.96, "tee": "#e2574c", "hair": "#120d0a", "len": 0.1}]}),
        toy("mom", "run", "1992 Olympics", "LISTEN TO MOM",
            "And mom knows a thing or two. She ran the 400 at the 1992 Olympics!",
            [c("His mother competed in the 400 metres at the 1992 Olympics", "ES", "CE")],
            {"mystery": True, "pov": [1], "kid": True, "runner": {"tee": "#ffffff", "hair": "#120d0a", "pants": "#c8322b", "len": 0.1, "s": 0.96}, "time": "sunset", "seed": 5}),
        toy("reps", "reps", "First twist", "CITY CHAMPS",
            "First twist: that lower team? You win the city championship. And you're the team MVP!",
            [c("He guided that lower-level team to a city championship and was named its MVP", "CE", "TS")],
            {"mystery": True, "pov": [0, 2], "kid": True, "kit": ["#2b6e4f", "#ffd45a"], "wall": ["CITY", "CHAMPS"]}),
        toy("kentucky", "travel", "2017", "RANKED LAST",
            "Next, Kentucky calls. Seven new recruits, and you're ranked seventh. You're dead last, bro!",
            [c("He was initially ranked seventh of the seven players Kentucky signed", "CE")],
            {"mystery": True, "from": "CANADA", "to": "KENTUCKY"}),
        toy("draft", "draft", "2018 draft", "PICK 11",
            "Draft night. Pick eleven! Charlotte takes you, then trades you away the same night. Ouch!",
            [c("Charlotte picked him 11th in 2018 and traded him to the Clippers on draft night", "CE", "EB")],
            {"mystery": True, "screen": ["2018 DRAFT", "PICK 11"]}),
        toy("trade", "trade", "July 2019", "TRADED AGAIN",
            "One year later, the Clippers trade you too! They want a superstar: Paul George.",
            [c("In July 2019 the Clippers traded him to Oklahoma City in the deal for Paul George", "CE", "CT")],
            {"mystery": True, "from": "LOS ANGELES", "to": "OKLAHOMA CITY"}),
        toy("reveal", "reveal", "Plot twist", "WHO IS IT?",
            "Plot twist! They gave away the superstar. You are Shai Gilgeous-Alexander!",
            [c("The player the Clippers gave up was Shai Gilgeous-Alexander, later a two-time MVP", "CT", "EB")],
            {"screen": ["PLOT", "TWIST"], "at": 2.25, "text2": "IT'S SHAI!"}),
        toy("cook", "shoot", "2025", "32.7 A GAME",
            "Now look at you! 32.7 a game. Scoring champ. Most Valuable Player!",
            [c("He averaged 32.7 points in 2024-25, won the scoring title and the 2025 MVP", "BR", "EB", "SI")],
            {"sb": ["SCORING", "CHAMP"], "sb2": ["MVP", "2025"]}),
        toy("ring", "trophy", "Same season", "NBA CHAMPION",
            "Champion, and Finals MVP too! Only Kareem, Jordan and Shaq had done all that in one season.",
            [c("He won the 2025 title and Finals MVP", "BR", "EB", "CE"),
             c("He was the fourth player to win the scoring title, MVP, Finals MVP and a championship in one season", "CE")],
            {"sb": ["CHAMPS", "2025"], "floor": "THE FINALS"}),
        toy("twist2", "drive", "Another twist", "SAME TRADE!",
            "Wait, one more twist! That same trade gave Oklahoma City the draft pick that became Jalen Williams, your co-star!",
            [c("The No. 12 pick in 2022, used on Jalen Williams, came to Oklahoma City in the Paul George trade", "BL", "E2", "CT")],
            {"opp": False, "sb": ["ONE TRADE", "2 STARS"], "sb2": ["ONE TRADE", "2 STARS"]}),
        toy("streak", "dunk", "2026", "127 STRAIGHT",
            "Then you score 20 or more in 127 straight games, pass Wilt Chamberlain, and win MVP again!",
            [c("On March 12, 2026 he scored 20+ in a 127th straight game, passing Wilt Chamberlain's record from 1963", "CW", "CE"),
             c("He won the 2026 MVP, his second in a row", "EB", "CB")],
            {"sb": ["20+ PTS", "126"], "sb2": ["20+ PTS", "127"]}),
        toy("quote", "podium", "Shai's real words", "WHO WON IT?",
            "And what did he really say about that trade? Quote: I'd say it worked out in my favor. So, who won that trade? Comment below!",
            [c("Asked about the trade, Gilgeous-Alexander said it worked out in his favor", "CT")],
            {"screen": ["“I'D SAY IT WORKED", "OUT IN MY FAVOR”", "- SHAI"], "cup": True, "party": True}),
    ],
    "engagement_question": "Who won the Shai / Paul George trade?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [ST]
META = {
    "title": "He Got CUT In Grade 9... Wait For The Plot Twist 😳🏀",
    "description": ("In this town, everybody wants to make the team... and you get cut. Live one NBA star's real life story through his eyes and guess "
                    "who you are before the reveal. Every twist is a real fact. Who won that trade? 👇\n\n"
                    "Facts from Basketball-Reference, ESPN, CBS Sports, Toronto Star, The Canadian Encyclopedia, SI and Bleacher Report; checked Dec 22-23, 2026.\n"
                    "Animated retelling, not affiliated with any player or team. Music: Chopin, Nocturne Op. 9 No. 2. Narration: computer-generated voice.\n\n"
                    "#NBA #SGA #PlotTwist #InThisTown #Shorts"),
    "tags": ["plot twist", "guess the player", "in this town", "NBA story", "Shai Gilgeous-Alexander", "SGA", "Thunder", "NBA"],
}
