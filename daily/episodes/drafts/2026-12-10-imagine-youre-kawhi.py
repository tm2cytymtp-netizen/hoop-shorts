"""THURSDAY Dec 10, 2026 (owner: "lets post the kawhi one today"; replaces the scrapped Kings-vs-ant special): "Imagine you're Kawhi Leonard".
Owner approved the rendered sample as-is ("it looks amazing"): keep the script, scenes and length (78 s, MAX_SECONDS 90).

Owner request Dec 9, 2026: "imagine you were this age" life story, Kawhi's whole life, very informative, lots of
scenes and 3D models, more movement + dynamic camera angles. APPROVED LONGER SPECIAL: MAX_SECONDS = 90.
Keep the age-16 scenes calm and respectful (no slang, no jokes, no boom sfx); slang is fine elsewhere.
Everything here is historical except the "now" line: today's run should re-check that Kawhi is still on the
Raptors (B-Ref player page) and keep the "back in Toronto" line only if so. Jersey numbers: #2 (Spurs, Raptors;
B-Ref + Getty captions), #15 at San Diego State (Getty captions via Bleacher Report).

Sources checked Dec 9, 2026 (see SRC). Body = 2011 Draft Combine: 6'6" barefoot, 7'3" wingspan; 225 lb (B-Ref).
"""
MAX_SECONDS = 90
KAWHI = "Kawhi Leonard"
SKIN = "#4a2c1e"
BODY = {"height_in": 78.0, "wingspan_in": 87.0, "weight_lb": 225}

SRC = [
    {"id": "P1", "url": "https://www.basketball-reference.com/players/l/leonaka01.html", "cited": True, "tier": 2,
     "title": "Basketball-Reference: Kawhi Leonard (revised Dec 9, 2026)",
     "excerpts": ["Born: June 29, 1991 in Los Angeles, California", "Draft: Indiana Pacers, 1st round (15th pick, 15th overall), 2011 NBA Draft",
                  "Current team: Toronto Raptors, #2", "2x NBA Champ, 2x Finals MVP, 2x Def. POY", "6-6, 225lb"]},
    {"id": "N1", "url": "https://www.nbclosangeles.com/news/local/How-a-Southern-California-Kid-Overcame-Tragedy-Dethroned-Dynasties-and-Finally-Came-Home-513001041.html",
     "cited": True, "tier": 1, "title": "NBC Los Angeles: How a Southern California kid overcame tragedy",
     "excerpts": ["he was working at his father's car wash in Compton. Each and every summer he would hand wash car after car, from sunrise until sunset",
                  "It was January 18, 2008"]},
    {"id": "E1", "url": "https://www.espn.com/nba/story/_/id/9341509", "cited": True, "tier": 1,
     "title": "ESPN: Kawhi Leonard's quiet drive (2013)",
     "excerpts": ["When Kawhi Leonard was 16, his father was murdered.", "his dad murdered that Friday night five years ago at the Compton, Calif., car wash he owned"]},
    {"id": "A1", "url": "https://abc7.com/murder-of-kawhi-leonards-father-remains-a-mystery/5637192/", "cited": True, "tier": 1,
     "title": "ABC7 Los Angeles: murder of Kawhi Leonard's father remains a mystery",
     "excerpts": ["Leonard's murder in 2008 remains unsolved, and deputies are still searching for the gunman."]},
    {"id": "K1", "url": "https://www.ksat.com/sports/2018/07/18/denzel-washington-recalls-watching-kawhi-leonard-play-after-fathers-death",
     "cited": True, "tier": 1, "title": "KSAT (citing the Los Angeles Times): Kawhi's game after his father's death",
     "excerpts": ["King Riverside took on Compton Dominguez that evening and Leonard scored 17 points for his team, according to the Los Angeles Times.",
                  "Leonard, the Times reported, was informed his father, Mark Leonard, had been shot to death 24 hours before the game on Jan. 19, 2008."]},
    {"id": "B1", "url": "https://www.thedailybeast.com/spurs-kawhi-leonard-is-named-nba-finals-mvp-on-fathers-day-six-years-after-his-dads-murder",
     "cited": True, "tier": 2, "title": "The Daily Beast: Kawhi named Finals MVP on Father's Day, six years after his dad's murder",
     "excerpts": ["On Jan. 19, 2008, Kawhi Leonard, then a junior basketball phenom at Martin Luther King High School in Riverside, California, broke down in tears. He ran over to his mother and sobbed in her arms.",
                  "At just 22 years, 350 days, he was the third youngest NBA Finals MVP in history behind Magic Johnson and his teammate, Tim Duncan. And he was given the honor on Father's Day."]},
    {"id": "W1", "url": "https://en.wikipedia.org/wiki/Kawhi_Leonard", "cited": True, "tier": 3,
     "title": "Wikipedia: Kawhi Leonard",
     "excerpts": ["Leonard was named to the Second Team All-America and left San Diego State to enter the 2011 NBA draft.",
                  "He was selected by the Indiana Pacers with the 15th overall pick before being traded to the San Antonio Spurs on draft night."]},
    {"id": "S1", "url": "https://www.nba.com/spurs/features/120208_rodriguez_kawhi_leonard", "cited": True, "tier": 1,
     "title": "NBA.com/Spurs: draft night, the Spurs trade for Kawhi",
     "excerpts": ["When Kawhi remained available after the 14th pick, the Spurs called again. The trade is on. Select Kawhi Leonard."]},
    {"id": "H1", "url": "https://bleacherreport.com/articles/707832-2011-nba-draft-combine-day-2-athletic-tests-measurement-notes-and-analysis",
     "cited": True, "tier": 2, "title": "Bleacher Report: 2011 NBA Draft Combine measurements",
     "excerpts": ["Kawhi Leonard recorded the biggest set of hands in the Draft with 9.8\" in length and a width of 11.3\"."]},
    {"id": "H2", "url": "https://www.nbadraft.net/?p=85800", "cited": True, "tier": 2,
     "title": "NBADraft.net: 2011 combine notes",
     "excerpts": ["At 6'7 in sneakers, Leonard possesses good size for a small forward to go along with his massive 7'3 wingspan."]},
    {"id": "F1", "url": "https://www.espn.com/blog/statsinfo/post/_/id/91529/mvp-leonard-does-it-all", "cited": True, "tier": 1,
     "title": "ESPN Stats & Info: MVP Leonard does it all (2014 Finals)",
     "excerpts": ["At 22 years, 351 days old, he's the third-youngest recipient of that award since the NBA began handing it out in 1969."]},
    {"id": "G7", "url": "https://www.espn.com/nba/story/_/id/26735155/kawhi-ousts-sixers-unprecedented-shot", "cited": True, "tier": 1,
     "title": "ESPN: Kawhi ousts Sixers with unprecedented shot (May 12, 2019)",
     "excerpts": ["Raptors forward Kawhi Leonard made the first Game 7 buzzer-beater in NBA history after his fadeaway jumper bounced four times on the rim before falling through the net as time expired in Toronto's 92-90 win over the Philadelphia 76ers."]},
    {"id": "M2", "url": "https://www.nba.com/news/finals-mvps-more-one-team", "cited": True, "tier": 1,
     "title": "NBA.com: Finals MVPs with more than one team",
     "excerpts": ["In winning a second with the Raptors, he joins Abdul-Jabbar and James as the only players to earn Finals MVPs with two different franchises."]},
    {"id": "T1", "url": "https://www.ajc.com/news/2026/09/kawhi-leonards-return-to-toronto-is-official-as-raptors-and-clippers-complete-long-awaited-deal/",
     "cited": True, "tier": 1, "title": "AP: Kawhi Leonard's return to Toronto is official (Sept 2026)",
     "excerpts": ["He is coming off the highest-scoring season of his career, averaging 27.9 points for the Clippers in 65 games.",
                  "Leonard, 35, spent one season in Toronto — and led the Raptors to their lone title."]},
    {"id": "T2", "url": "https://www.nba.com/news/raptors-clippers-kawhi-leonard-trade", "cited": True, "tier": 1,
     "title": "NBA.com: Raptors acquire Kawhi Leonard from the Clippers",
     "excerpts": ["Kawhi Leonard averaged 27.9 points, 6.4 rebounds and 3.6 assists over 65 games with LA last season."]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def stick(section, kicker, text, action, team, number, narration, claims, sfx="whoosh", no_photo=False):
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "stickman", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"player": KAWHI, "team": team, "action": action, "no_photo": no_photo, "dynamic": True,
                                 "model": "athlete", "skin": SKIN, "number": number, "body": BODY, "title_from": 0.15}},
            "claims": claims}


def blk(section, beat, kicker, text, team, number, narration, claims, sfx="whoosh"):
    """Blocky toy-figure 3D scene ("In This Town" style, owner request Dec 9)."""
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "blocky3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": KAWHI, "team": team, "number": number, "skin": SKIN}},
            "claims": claims}


def card(section, kicker, text, narration, claims, sfx="pop", players=None):
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "hype_text", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"players": players or []}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Kawhi Leonard", "logline": "His whole life, one age at a time.",
    "format": "storyline", "mood": "epic", "narrated": True,
    "pronunciations": {"Kawhi": "Kuh-why"},
    "look": {"team": "Raptors", "watermark": "KL"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        blk("hook", "hook", "Age 0 → 35", "IMAGINE YOU'RE KAWHI", "Raptors", 2,
            "Imagine you're Kawhi Leonard. Your whole life, one age at a time.", [], sfx="boom"),
        blk("age0", "born", "Age 0 · June 29, 1991", "BORN IN L.A.", "", None,
            "Age zero. You're born in Los Angeles, June twenty-ninth, 1991.",
            [c("Kawhi Leonard was born June 29, 1991 in Los Angeles", "P1")], sfx="pop"),
        blk("kid", "carwash", "Every summer · Dad's car wash · Compton", "SUNRISE TO SUNSET", "", None,
            "Every summer, you hand-wash cars at your dad's car wash in Compton. Sunrise to sunset.",
            [c("As a kid Kawhi hand-washed cars every summer at his father's car wash in Compton, sunrise to sunset", "N1")]),
        blk("age16", "night", "Age 16 · January 2008", "EVERYTHING CHANGES", "", None,
            "Age sixteen. Your dad, Mark, is shot and killed at that car wash. The case is still unsolved.",
            [c("When Kawhi was 16, his father Mark was shot and killed at the Compton car wash he owned (January 2008)", "E1", "N1"),
             c("The murder remains unsolved", "A1")], sfx=""),
        blk("next_night", "game16", "Age 16 · the next night", "17 POINTS", "", None,
            "The next night, you play anyway. Seventeen points. Then you cry in your mom's arms.",
            [c("The next night (Jan 19, 2008) Kawhi scored 17 points for King High of Riverside", "K1"),
             c("After the game he broke down in tears and sobbed in his mother's arms", "B1")], sfx=""),
        blk("college", "college", "Age 19 · San Diego State", "ALL-AMERICAN", "", 15,
            "Age nineteen. San Diego State. Second-team All-American, then straight to the league.",
            [c("Kawhi was a Second Team All-American at San Diego State before entering the 2011 draft", "W1")]),
        blk("draft", "draft", "2011 draft · pick 15", "7'3\" WINGSPAN", "Spurs", 2,
            "Draft night: Indiana takes you fifteenth, and trades you to the Spurs that same night. "
            "Seven-three wingspan, and the biggest hands in the draft. Bro has claws.",
            [c("Kawhi was drafted 15th overall by the Indiana Pacers in 2011 and traded to the Spurs on draft night", "P1", "W1", "S1"),
             c("He measured a 7'3\" wingspan and the biggest hands in the 2011 draft", "H1", "H2")]),
        blk("finals14", "trophy", "Age 22 · 2014 NBA Finals", "FINALS MVP", "Spurs", 2,
            "Age twenty-two. You win Finals MVP, the third-youngest ever. On Father's Day.",
            [c("Kawhi won 2014 Finals MVP at 22, the third-youngest ever", "F1", "B1"),
             c("He received it on Father's Day", "B1")], sfx="riser"),
        blk("dpoy", "claw", "Ages 23–24", "2× DEFENSIVE PLAYER OF THE YEAR", "Spurs", 2,
            "Then you lock everybody up. Two Defensive Player of the Year awards.",
            [c("Kawhi won Defensive Player of the Year twice", "P1")]),
        blk("bounce", "bounce", "Age 27 · Game 7 vs Philly", "4 BOUNCES", "Raptors", 2,
            "Age twenty-seven, Toronto. Game seven, tie game, the buzzer. Fadeaway. "
            "One bounce, two, three, four. It drops! The first Game 7 buzzer-beater in NBA history.",
            [c("Kawhi's fadeaway bounced four times on the rim and fell at the buzzer of Game 7 vs the 76ers, "
               "the first Game 7 buzzer-beater in NBA history", "G7")], sfx="riser"),
        card("two_teams", "2019 · Raptors' first title", "FINALS MVP WITH 2 TEAMS",
             "Then the Raptors' first title, and your second Finals MVP. Only Kareem and LeBron had won it with two different teams.",
             [c("Kawhi won 2019 Finals MVP with the Raptors, joining Kareem Abdul-Jabbar and LeBron James as the only players "
                "with Finals MVPs for two franchises", "M2")], sfx="boom",
             players=["Kareem Abdul-Jabbar", "LeBron James", KAWHI]),
        blk("career_high", "score", "Age 34 · 2025–26 · Clippers", "27.9 PPG", "Clippers", 2,
            "Age thirty-four: 27.9 points a game. The best scoring season of your career.",
            [c("Kawhi averaged 27.9 points per game in 2025-26, the highest-scoring season of his career", "T1", "T2")]),
        blk("now", "toronto", "Age 35 · now", "BACK IN TORONTO", "Raptors", 2,
            "And now you're thirty-five, and you're back in Toronto. Where you got your ring.",
            [c("Kawhi, 35, was traded back to the Toronto Raptors in 2026, where he won the 2019 title", "T1", "P1")], sfx="riser"),
        card("question", "Pick a side 👇", "TOP 25 ALL-TIME?",
             "So where does Kawhi rank all-time? Top twenty-five, or nah?", [], players=[KAWHI]),
    ],
    "engagement_question": "Is Kawhi a top-25 player of all time?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [KAWHI, "Kareem Abdul-Jabbar", "LeBron James"]
META = {
    "title": "Imagine You're Kawhi Leonard 🦾🏀",
    "description": ("Kawhi Leonard's whole life, one age at a time: the car wash in Compton, losing his dad at 16, "
                    "San Diego State, the draft-night trade, Finals MVP at 22, the four-bounce Game 7 buzzer-beater, "
                    "two Finals MVPs with two teams, and his return to Toronto. Top 25 all-time or nah? 👇\n\n"
                    "Sources: Basketball-Reference, ESPN, NBA.com, AP, LA Times (via KSAT), NBC Los Angeles, ABC7.\n"
                    "Music: Frédéric Chopin, Nocturne Op. 9 No. 2.\n\n"
                    "#NBA #KawhiLeonard #Raptors #Shorts"),
    "tags": ["Kawhi Leonard", "Raptors", "Spurs", "NBA", "NBA history", "Finals MVP", "Kawhi story"],
}
