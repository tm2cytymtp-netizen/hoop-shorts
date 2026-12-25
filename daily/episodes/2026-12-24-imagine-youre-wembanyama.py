"""THURSDAY Dec 24, 2026: "Imagine you're Victor Wembanyama" (owner asked: "Wemby next"). Toy style, mystery + plot twists, same format as
the Dec 23 Shai episode. All facts fetched Dec 24, 2026. The Christmas Day rematch line is only true through Dec 25, 2026.
"""
MAX_SECONDS = 90
ST = "Victor Wembanyama"
SKIN = "#c48b5f"
TEAM = "Spurs"

SRC = [
    {"id": "XR", "url": "https://www.nba.com/game/sas-vs-nyk-0022600010", "cited": True, "tier": 1, "title": "NBA.com/AP, Dec 25 2026: Spurs 93, Knicks 91",
     "excerpts": ["41 points and 13 rebounds", "93-91 victory over the New York Knicks"]},
    {"id": "XK", "url": "https://www.ksat.com/sports/2026/12/25/wembanyama-has-41-points-and-13-rebounds-to-lead-spurs-past-knicks-in-christmas-nba-finals-rematch/", "cited": True, "tier": 1,
     "title": "KSAT/AP, Dec 25 2026", "excerpts": ["41 points and 13 rebounds", "93-91 victory"]},
    {"id": "NP", "url": "https://www.kuow.org/2026-06-13/wembys-former-coach-remembers-spurs-star-players-start-in-france", "cited": True, "tier": 1,
     "title": "NPR/KUOW, Jun 13 2026: Wemby's former coach remembers his start in France",
     "excerpts": ["2014 trial practice at Nanterre 92, about 10 years old, already over six feet", "people mistook him for the assistant coach",
                  "I just coached the best player of my life", "drafted first overall, and he cried on draft night"]},
    {"id": "SC", "url": "https://www.sportscasting.com/victor-wembanyama-big-time-basketball-career-started-with-beautiful-coincidence-some-mistaken-identity/",
     "cited": True, "tier": 2, "title": "Sportscasting (citing the New York Times): mistaken identity",
     "excerpts": ["Allard thought the 10-year-old Wembanyama was an assistant coach because of his height"]},
    {"id": "ES", "url": "https://www.espn.com/nba/story/_/id/37651212", "cited": True, "tier": 1,
     "title": "ESPN: Inside the decade-long plan to bring Victor Wembanyama to NBA glory",
     "excerpts": ["grew up in Le Chesnay, a suburb near the Palace of Versailles", "mother Elodie, a former French pro; father Felix, a former competitive long jumper",
                  "at Nanterre's dorm the club special-ordered an extra-long bed for him"]},
    {"id": "OL", "url": "https://olympics.com/en/news/victor-wembanyama-fast-facts-player-star-nba-draft", "cited": True, "tier": 1,
     "title": "Olympics.com: Victor Wembanyama fast facts",
     "excerpts": ["As a child, Wembanyama played football, often as a goalkeeper", "tried out judo", "turned to basketball under his mother's guidance"]},
    {"id": "WK", "url": "https://en.wikipedia.org/wiki/Victor_Wembanyama", "cited": True, "tier": 2, "title": "Wikipedia: Victor Wembanyama",
     "excerpts": ["born in Le Chesnay; mother a basketball coach and former player who taught him the game; father a track athlete",
                  "10 days at the Shaolin Temple in June 2025", "2026 Finals: lost 4-1 to the Knicks; blew a 29-point lead in Game 4, lost 107-106"]},
    {"id": "SI", "url": "https://www.si.com/nba/2023/06/23/victor-wembanyama-emotional-interview-spurs-draft-no-1-pick", "cited": True, "tier": 1,
     "title": "Sports Illustrated: emotional draft-night interview", "excerpts": ["the first pick in the 2023 NBA draft", "I got to cry, man"]},
    {"id": "RY", "url": "https://www.cbssports.com/nba/news/victor-wembanyama-named-nba-rookie-of-the-year-spurs-star-unanimously-wins-honor-after-historic-season",
     "cited": True, "tier": 1, "title": "CBS Sports: 2024 Rookie of the Year", "excerpts": ["a unanimous winner, getting all 99 first-place votes"]},
    {"id": "FX", "url": "https://www.foxsports.com/articles/nba/spurs-victor-wembanyama-named-nba-rookie-of-the-year-after-a-recordsetting-season",
     "cited": True, "tier": 1, "title": "FOX Sports/AP: 2024 Rookie of the Year", "excerpts": ["Wembanyama got all 99 first-place votes"]},
    {"id": "BC", "url": "https://www.nba.com/news/victor-wembanyama-shoulder-out-for-season", "cited": True, "tier": 1,
     "title": "NBA.com, Feb 2025: out for the season", "excerpts": ["will miss the final 30 games of the regular season after a blood clot was located in his right shoulder"]},
    {"id": "CN", "url": "https://www.nba.com/news/victor-wembanyama-visits-china", "cited": True, "tier": 1, "title": "NBA.com, Jun 10 2025: at the Shaolin temple",
     "excerpts": ["expected 10-day stay at a Shaolin temple in Zhengzhou, China", "photos showed him with a shaved head"]},
    {"id": "KF", "url": "https://www.nbcsports.com/nba/news/victor-wembanyama-opens-up-about-great-experience-at-shaolin-temple-in-china", "cited": True, "tier": 1,
     "title": "NBC Sports: 'great experience' at the Shaolin Temple", "excerpts": ["Kung fu. Everyday. It was like a vegan temple, monastery."]},
    {"id": "DP", "url": "https://www.cbssports.com/nba/news/victor-wembanyama-unanimous-nba-defensive-player-of-the-year-2026/", "cited": True, "tier": 1,
     "title": "CBS Sports: first unanimous Defensive Player of the Year", "excerpts": ["received all 100 first-place votes", "the first unanimous winner in league history"]},
    {"id": "G7", "url": "https://www.ksat.com/sports/2026/05/30/wembanyama-spurs-win-the-west-topple-thunder-111-103-in-game-7-to-head-to-nba-finals/", "cited": True,
     "tier": 1, "title": "KSAT/AP: Spurs topple Thunder 111-103 in Game 7", "excerpts": ["The champions are dethroned", "111-103"]},
    {"id": "FL", "url": "https://sports.yahoo.com/nba/breaking-news/article/victor-wembanyama-calls-losing-nba-finals-the-biggest-lesson-of-my-life-054631089.html",
     "cited": True, "tier": 1, "title": "Yahoo Sports: 'the biggest lesson of my life'",
     "excerpts": ["I think compared to anything before, this is the biggest lesson of my life", "Knicks beat the Spurs 4-1", "The Knicks came back from 29 points down to win Game 4"]},
    {"id": "XM", "url": "https://www.nba.com/news/nba-christmas-day-spotlight-spurs-knicks", "cited": True, "tier": 1, "title": "NBA.com: Christmas Day spotlight, Finals rematch",
     "excerpts": ["Spurs vs. Knicks, Christmas Day (Dec. 25, 2026) at Madison Square Garden", "He is 7-foot-4", "New York rallied from 29 points down"]},
    {"id": "AP", "url": "https://sports.yahoo.com/nba/articles/spurs-soaring-knicks-stumbling-teams-153343553.html", "cited": True, "tier": 1,
     "title": "AP/Yahoo, Dec 24 2026: Finals rematch on Christmas", "excerpts": ["26-6 start, the best record in the league", "Jalen Brunson scored 45 points in Game 5"]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def toy(section, beat, kicker, text, narration, claims, extra=None, sfx="", team=TEAM, number=1):
    """One toy-style scene. Beats and their `extra` keys are listed in RUNBOOK.md. sfx is added on top of the scene's own sounds."""
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "toy3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": ST, "team": team, "number": number, "skin": SKIN, "extra": extra or {}}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Victor Wembanyama", "logline": "Mistaken for a coach at 10, Shaolin kung fu at 21, a Finals rematch on Christmas.",
    "format": "storyline", "mood": "hype", "narrated": True, "look": {"team": TEAM, "watermark": "1"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "pronunciations": {},
    "scenes": [
        toy("hook", "rule", "Guess who", "WHO ARE YOU?",
            "In this town, kids play and grown-ups coach. You? You're ten... and they think you're a coach! Stay for the plot twist.",
            [c("At about 10 years old he was mistaken for an assistant coach because of his height", "NP", "SC")],
            {"mystery": True, "rule": ["IN THIS TOWN", "KIDS PLAY"], "crowd": {"prop": "ball", "s": 0.72}, "kid": True, "size": 1.3}),
        toy("home", "home", "France", "TALL FAMILY",
            "You grow up in France. Mom played pro basketball. Dad was a long jumper.",
            [c("He grew up in Le Chesnay, near the Palace of Versailles; his mother is a former French pro and his father a former competitive long jumper", "ES", "WK")],
            {"mystery": True, "sign": ["LE CHESNAY", "FRANCE"], "with": [{"s": 1.04, "tee": "#e2574c", "len": 0.1}, {"s": 1.08, "tee": "#4f77c9"}]}),
        toy("goalie", "run", "First twist", "SOCCER GOALIE",
            "First twist: you start as a soccer goalie! Then judo. Then mom teaches you hoops.",
            [c("As a child he played football, often in goal, tried judo, then turned to basketball under his mother's guidance", "OL", "WK")],
            {"mystery": True, "pov": [1], "kid": True, "runner": {"tee": "#e2574c", "hair": "#120d0a", "pants": "#33507e", "len": 0.1, "s": 1.0, "skin": SKIN}, "time": "sunset", "seed": 7}),
        toy("trial", "reps", "Age 10", "OVER 6 FEET",
            "At ten, you're already over six feet! A coach tells your dad: I just coached the best player of my life.",
            [c("In 2014, aged about 10 and already over six feet, he came to a trial practice at Nanterre 92", "NP"),
             c("Coach Frederic Donnadieu told his father: I just coached the best player of my life", "NP")],
            {"mystery": True, "pov": [2], "kid": True, "size": 1.15, "kit": ["#2f9e6b", "#ffffff"], "wall": ["NANTERRE", "FRANCE"]}),
        toy("bed", "dream", "Club dorm", "XXL BED",
            "The club dorm has a small problem. They must special-order you an extra-long bed!",
            [c("At Nanterre's dorm the club special-ordered an extra-long bed for him", "ES")],
            {"mystery": True, "size": 1.12, "poster": ["TOO TALL", "FOR THIS BED"]}),
        toy("draft", "draft", "2023 draft", "PICK 1",
            "Draft night. Pick number one! And you cry.",
            [c("He was the No. 1 pick in the 2023 draft and cried on draft night", "SI", "NP")],
            {"mystery": True, "size": 1.15, "stage": "#1d4fa0", "screen": ["2023 DRAFT", "PICK 1"], "jacket": "#1f5a4a"}),
        toy("rookie", "shoot", "Rookie year", "99 OUT OF 99",
            "Rookie of the Year? Ninety-nine voters. All ninety-nine pick you!",
            [c("He won 2024 Rookie of the Year with all 99 first-place votes", "RY", "FX")],
            {"mystery": True, "size": 1.15, "opp": False, "sb": ["ROOKIE VOTES", "0/99"], "sb2": ["ROOKIE VOTES", "99/99"]}),
        toy("clot", "bench", "February 2025", "SEASON OVER",
            "Then, everything stops. A blood clot in your shoulder. Your season is over.",
            [c("In February 2025 a blood clot was found in his right shoulder, ending his season", "BC", "WK")],
            {"mystery": True, "size": 1.12, "calm": True, "fit": "tee", "tee": "#39434f"}),
        toy("china", "travel", "Summer 2025", "TO CHINA",
            "That summer, you go to a temple in China, shave your head, and train kung fu every day!",
            [c("In June 2025 he stayed at a Shaolin temple in China, with a shaved head", "CN", "WK"),
             c("He said he practised kung fu every day there", "KF")],
            {"mystery": True, "hairStyle": "bald", "tee": "#e0902c", "from": "TEXAS", "to": "SHAOLIN"}, team="Rockets"),
        toy("reveal", "reveal", "Plot twist", "WHO IS IT?",
            "Plot twist! That kung fu student is seven foot four. You are Victor Wembanyama!",
            [c("The player is Victor Wembanyama, who is 7-foot-4", "XM", "KF")],
            {"stage": "#1d4fa0", "screen": ["PLOT", "TWIST"], "at": 3.3, "text2": "IT'S WEMBY!", "size": 1.12}),
        toy("dpoy", "block", "2026", "100 OUT OF 100",
            "You come back. Defensive Player of the Year, with all one hundred votes. Nobody had ever done that!",
            [c("He won 2026 Defensive Player of the Year with all 100 first-place votes, the first unanimous winner ever", "DP", "WK")],
            {"size": 1.05, "oppKit": ["#2b3350", "#f0a52c"], "sb": ["DPOY VOTES", "0/100"], "sb2": ["DPOY VOTES", "100/100"]}),
        toy("west", "dunk", "Game 7", "CHAMPS OUT",
            "Game seven. You knock out the champs, and reach the NBA Finals!",
            [c("The Spurs beat the defending champion Thunder 111-103 in Game 7 in Oklahoma City to reach the 2026 Finals", "G7")],
            {"size": 1.12, "sb": ["GAME 7", "WEST FINALS"], "sb2": ["FINAL", "111-103"]}),
        toy("finals", "drive", "2026 Finals", "UP 29... LOST",
            "But one more twist. Up twenty-nine on New York... you lose by one! And the Knicks win the title.",
            [c("In Game 4 of the 2026 Finals the Knicks came back from 29 down to win 107-106", "FL", "WK", "XM"),
             c("The Knicks beat the Spurs 4-1 for the 2026 title", "FL", "WK")],
            {"faces": ["Jalen Brunson"], "oppKit": ["#1d5fb8", "#f58426"], "oppNum": 11, "sb": ["GAME 4", "UP 29"], "sb2": ["FINAL", "106-107"]}),
        toy("quote", "podium", "Wemby's real words", "THE LESSON",
            "Your real words? Quote: this is the biggest lesson of my life.",
            [c("After the Finals loss he said: this is the biggest lesson of my life", "FL")],
            {"stage": "#1d4fa0", "screen": ["“THE BIGGEST LESSON", "OF MY LIFE”", "- WEMBY"], "jacket": "#23262e"}),
        toy("rematch", "lineup", "Christmas Day", "THE REMATCH",
            "The rematch? Christmas Day, in New York. You drop forty-one, and win by two. Revenge! Wembanyama or Brunson: who you got?",
            [c("On Christmas Day 2026 Wembanyama scored 41 points as the Spurs beat the Knicks 93-91 at Madison Square Garden", "XR", "XK")],
            {"faces": ["Jalen Brunson"], "names": ["WEMBY", "BRUNSON"], "nums": [1, 11], "skins": ["#c48b5f", "#a8693f"], "kits": [["#c4ced3", "#061922"], ["#1d5fb8", "#f58426"]]}),
    ],
    "engagement_question": "Wembanyama or Brunson: who you got?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [ST]
META = {
    "title": "They Thought He Was The COACH... He Was 10 😳 Wait For The Plot Twist",
    "description": ("In this town, kids play and grown-ups coach... and you're ten, and they think you're a coach. Live one NBA star's real life story through "
                    "his eyes and guess who you are before the reveal. Every twist is a real fact. Wembanyama or Brunson: who you got? 👇\n\n"
                    "Facts from NPR, ESPN, NBA.com, CBS Sports, FOX Sports, NBC Sports, Sports Illustrated, Olympics.com, Yahoo Sports and AP; checked Dec 24-25, 2026.\n"
                    "Animated retelling, not affiliated with any player or team. Music: Chopin, Nocturne Op. 9 No. 2. Narration: computer-generated voice.\n\n"
                    "#NBA #Wembanyama #PlotTwist #Spurs #Shorts"),
    "tags": ["plot twist", "guess the player", "in this town", "NBA story", "Victor Wembanyama", "Wemby", "Spurs", "NBA"],
}
