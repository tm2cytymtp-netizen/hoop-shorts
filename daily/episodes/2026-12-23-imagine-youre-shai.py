"""WEDNESDAY Dec 23, 2026: "Imagine you're Shai Gilgeous-Alexander". First episode in the owner-approved TOY style (3d/toy) with the
cartoon-hype voice, opening with our own take on the "In this town..." format. Facts fetched Dec 22, 2026. Copy this file for new ones.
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
    "scenes": [
        toy("hook", "rule", "Imagine you're", "SHAI",
            "In this town, everybody wants to make the team. You? You get cut! Imagine you're Shai Gilgeous-Alexander.",
            [c("Gilgeous-Alexander was cut from his school basketball team in Grade 9", "CE", "ES", "SI")],
            {"rule": ["IN THIS TOWN", "EVERYBODY HOOPS"], "crowd": {"prop": "ball"}, "kid": True}),
        toy("home", "home", "1998", "TORONTO KID",
            "Start at zero. Born in Toronto, 1998. At ten, you move to Hamilton, Ontario.",
            [c("He was born in Toronto on July 12, 1998", "CE", "EB"), c("He moved to Hamilton at age 10", "CE")],
            {"sign": ["HAMILTON", "ONTARIO"], "with": [{"s": 0.96, "tee": "#e2574c", "len": 0.1}]}),
        toy("mom", "run", "1992 Olympics", "MOM IS FAST",
            "Your mom? An Olympic sprinter! She ran the 400 at the 1992 Games. So yeah, you got wheels.",
            [c("His mother competed in the 400 metres at the 1992 Olympics", "ES", "CE")],
            {"kid": True, "runner": {"tee": "#ffffff", "hair": "#120d0a", "pants": "#c8322b", "len": 0.1, "s": 0.96}, "time": "sunset", "seed": 5}),
        toy("dream", "dream", "Age 6", "DREAM: MVP",
            "At six years old, you're already dreaming about winning MVP. Big dreams, tiny bed!",
            [c("He has said he dreamed of winning MVP since he was 6", "ES")], {"poster": ["FUTURE", "MVP"]}),
        toy("cut", "cut", "Grade 9", "CUT!",
            "Then, grade nine. You check the team list. Your name's not on it. Brutal!",
            [c("He was cut from his school team in Grade 9", "CE", "SI")], {"list": ["TEAM LIST"]}),
        toy("reps", "reps", "Get better", "ONE MORE REP",
            "So you hit the gym. Again. And again. And you just keep getting better.",
            [c("He says he has always just gotten better", "ES")],
            {"kid": True, "kit": ["#2b6e4f", "#ffd45a"], "wall": ["ONE MORE", "REP"]}),
        toy("kentucky", "travel", "2017", "KENTUCKY",
            "Kentucky calls! Seven new recruits, and you're ranked seventh. Dead last!",
            [c("He was initially ranked seventh of the seven players Kentucky signed", "CE")],
            {"from": "CANADA", "to": "KENTUCKY"}),
        toy("draft", "draft", "2018 draft", "PICK 11",
            "Draft night. Pick eleven! Charlotte takes you, then ships you to the Clippers the same night.",
            [c("Charlotte picked him 11th in 2018 and traded him to the Clippers on draft night", "CE", "EB")],
            {"screen": ["2018 DRAFT", "PICK 11"]}),
        toy("trade", "trade", "July 2019", "TRADED AGAIN",
            "One year later? Traded again! The Clippers get Paul George. You get Oklahoma City.",
            [c("He was traded to Oklahoma City in July 2019 in the Paul George deal", "CE")],
            {"from": "LOS ANGELES", "to": "OKLAHOMA CITY"}),
        toy("cook", "shoot", "Scoring champ", "32.7 A GAME",
            "Oops! Because now you're cooking. 24.5 a game. The next year, 31.4! Then 32.7, and the scoring title!",
            [c("He averaged 24.5 points in 2021-22, 31.4 in 2022-23 and 32.7 in 2024-25", "BR"),
             c("He won the 2024-25 scoring title", "BR", "CE", "SI")],
            {"sb": ["OKC", "COOKING"], "sb2": ["SHAI", "32.7"]}),
        toy("mvp", "podium", "2025", "MVP!",
            "2025. The kid who got cut? Most Valuable Player!",
            [c("He won the 2025 MVP", "EB", "BR", "CE")], {"screen": ["MVP", "2025"], "cup": True, "party": True}),
        toy("ring", "trophy", "Same season", "NBA CHAMPION",
            "And the same season? Champion, and Finals MVP! Only Kareem, Jordan and Shaq had done it all in one year.",
            [c("He won the 2025 title and Finals MVP", "BR", "EB"),
             c("He was the fourth player to win the scoring title, MVP, Finals MVP and a championship in one season", "CE")],
            {"sb": ["CHAMPS", "2025"], "floor": "THE FINALS"}),
        toy("streak", "dunk", "Record breaker", "127 STRAIGHT",
            "Then you drop 20 or more in 127 straight games, and pass Wilt Chamberlain's record from 1963. Different breed!",
            [c("On March 12, 2026 he scored 20+ in a 127th straight game, passing Wilt Chamberlain's record from 1963", "CW", "CE")],
            {"sb": ["20+ PTS", "126"], "sb2": ["20+ PTS", "127"]}),
        toy("again", "podium", "2026", "MVP AGAIN",
            "And in 2026? You win MVP again. Back to back!",
            [c("He won the 2026 MVP, his second in a row", "EB", "CB")],
            {"screen": ["BACK 2 BACK", "MVP 2026"], "cup": True, "party": True, "jacket": "#7a1f3d", "stage": "#ef6b20"}),
        toy("question", "lineup", "Your call", "WHO'S THE BEST?",
            "So who's the best player alive? Shai Gilgeous-Alexander, Nikola Jokić, or Victor Wembanyama? Drop it below!", [],
            {"faces": ["Nikola Jokić", "Victor Wembanyama"], "names": ["SHAI", "JOKIC", "WEMBY"], "skins": [SKIN, "#e8bd9c", "#8a5a3c"],
             "hairs": ["#120d0a", "#7a5a3a", "#3a2418"], "nums": [2, 15, 1], "kits": [["#007dc3", "#ef6b20"], ["#0e2240", "#fec524"], ["#c4ced4", "#111111"]]}),
    ],
    "engagement_question": "Best player alive: Shai, Jokić or Wemby?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [ST]
META = {
    "title": "Imagine You're Shai: Cut From The Team 😳🏀",
    "description": ("In this town, everybody hoops... except you got cut. Shai Gilgeous-Alexander's life, one chapter at a time: Toronto and "
                    "Hamilton, an Olympic sprinter mom, cut in grade 9, last-ranked recruit at Kentucky, traded twice, then scoring champ, MVP, "
                    "Finals MVP and champion in 2025, a 127-game scoring streak past Wilt, and MVP again in 2026. "
                    "Best player alive: Shai, Jokić or Wemby? 👇\n\n"
                    "Facts from Basketball-Reference, ESPN, The Canadian Encyclopedia, SI and CBS Sports; checked Dec 22, 2026.\n"
                    "Music: Frédéric Chopin, Nocturne Op. 9 No. 2. Narration: computer-generated voice.\n\n"
                    "#NBA #SGA #Thunder #InThisTown #Shorts"),
    "tags": ["Shai Gilgeous-Alexander", "SGA", "Thunder", "OKC", "NBA MVP", "in this town", "NBA"],
}
