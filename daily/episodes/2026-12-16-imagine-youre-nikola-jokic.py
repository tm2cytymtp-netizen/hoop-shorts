"""WEDNESDAY Dec 16, 2026 (prepared Dec 14): "Imagine you're Nikola Jokić", blocky life-story style.
Owner (Dec 14): more "Imagine You're" videos every day, posted automatically. Facts verified Dec 14, 2026; present-day lines (team, MVP count, All-Star count) re-checked Dec 16, 2026 (RealGM, StatMuse, Denver Gazette, CBS).
The cola is drawn as a generic red "COLA" bottle and the TV ad as a generic cartoon taco (no brand marks);
brand names appear only in narration as facts. His brothers are faceless generic figures (no photos).
MAX_SECONDS = 90.
"""
MAX_SECONDS = 90
NJ = "Nikola Jokić"
SKIN = "#f0c8a0"
HAIR = "#5a4632"

SRC = [
    {"id": "P1", "url": "https://www.basketball-reference.com/players/j/jokicni01.html", "cited": True, "tier": 1,
     "title": "Basketball-Reference: Nikola Jokić",
     "excerpts": ["Born: February 19, 1995, in Sombor, Serbia", "2014 NBA Draft, Denver Nuggets, 2nd round, 11th pick, 41st overall",
                  "3x MVP (2021, 2022, 2024)", "2022-23 Finals MVP", "2023 NBA Champion", "8x All Star (2019-2026)", "Team: Denver Nuggets (2026-27)"]},
    {"id": "N1", "url": "https://www.nba.com/nuggets/news/how-denver-nuggets-discovered-nikola-jokic-062019", "cited": True, "tier": 1,
     "title": "NBA.com / Nuggets: Discovering Nikola Jokić",
     "excerpts": ["When Nikola Jokić was announced as the 41st pick in the 2014 NBA Draft, the Serbian big man was fast asleep.",
                  "when Jokić's name was revealed on the bottom ticker of the screen during a Taco Bell commercial"]},
    {"id": "F1", "url": "https://fadeawayworld.net/nba/denver-nuggets/nikola-jokic-reveals-he-was-sleeping-when-nuggets-picked-him-in-2014-nba-draft",
     "cited": True, "tier": 3, "title": "Fadeaway World: Jokić was asleep when drafted",
     "excerpts": ["he was actually asleep when he was drafted, with his brother waking him up with a phone call from New York."]},
    {"id": "C1", "url": "https://www.cbssports.com/nba/news/nuggets-nikola-jokic-used-to-drink-three-liters-of-coca-cola-every-day", "cited": True, "tier": 1,
     "title": "CBS Sports: Jokić used to drink three liters of Coca-Cola every day", "excerpts": ["Yeah. Maybe three liters or so. It was a lot."]},
    {"id": "J1", "url": "https://japantimes.co.jp/sports/2022/01/03/basketball/nba/jokic-early-nba-days", "cited": True, "tier": 1,
     "title": "Japan Times (AFP): Jokić's early NBA days",
     "excerpts": ["\"I used to drink two or three liters of Coca-Cola every day and I had my last can on the flight to the United States, Jokic said."]},
    {"id": "Y1", "url": "https://ca.news.yahoo.com/joki-brothers-everything-know-nikola-180000811.html", "cited": True, "tier": 2,
     "title": "People (via Yahoo): The Jokić brothers",
     "excerpts": ["the Jokić brothers, their parents and their grandmother lived in a small apartment in Sombor"]},
    {"id": "G1", "url": "https://grunge.com/1304672/untold-truth-nikola-jokic", "cited": True, "tier": 3, "title": "Grunge: The untold truth of Nikola Jokić",
     "excerpts": ["the pair — Strahinja, the eldest, and Nemanja, two years younger — who helped to introduce their baby brother to basketball, via a toy hoop in the apartment"]},
    {"id": "D1", "url": "https://denvergazette.com/sports/denver-nuggets/nikola-jokic-fun-facts-information/article_5052e7b8-0090-11ee-ba62-9386d4b2905e.html",
     "cited": True, "tier": 1, "title": "Denver Gazette: Nikola Jokić facts",
     "excerpts": ["He told SLAM he did competitive horse racing as a teenager, and he now owns several. Jokic even accepted one of his MVP awards at his stable in Serbia."]},
    {"id": "B1", "url": "https://businessinsider.in/sports/news/nba-superstar-nikola-jokic-was-such-an-afterthought-in-the-draft-a-commercial-was-shown-when-he-was-picked/amp_articleshow/100856405.cms",
     "cited": True, "tier": 1, "title": "Business Insider: lowest-drafted MVP",
     "excerpts": ["Drafted 41st in 2014, Jokic is the lowest-picked player to win NBA MVP.", "Now he has the Nuggets on the verge of their first championship."]},
    {"id": "R1", "url": "https://basketball.realgm.com/player/Nikola-Jokic/Summary/49571", "cited": True, "tier": 1,
     "title": "RealGM: Nikola Jokić summary (fetched Dec 16, 2026)",
     "excerpts": ["Current Team: Denver Nuggets", "Nikola Jokic C #15", "2026-27: 24 games", "MVP: 2021, 2022, 2024",
                  "All-Star: 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026"]},
    {"id": "S1", "url": "https://www.statmuse.com/nba/ask/jokic-this", "cited": True, "tier": 2,
     "title": "StatMuse: Jokić this season", "excerpts": ["Team: DEN (2026-27)"]},
    {"id": "D2", "url": "https://www.denvergazette.com/2026/01/19/nikola-jokic-named-starter-for-nba-all-star-game-nuggets-stars-eighth-selection/",
     "cited": True, "tier": 1, "title": "Denver Gazette: Jokić named All-Star starter, eighth selection",
     "excerpts": ["Jokic was selected as an All-Star for the eighth time when the starters were announced Monday."]},
    {"id": "M1", "url": "https://www.cbssports.com/nba/news/shai-gilgeous-alexander-mvp-thunder-back-to-back/", "cited": True, "tier": 1,
     "title": "CBS Sports: Shai Gilgeous-Alexander wins back-to-back MVP (2026)",
     "excerpts": ["Shai Gilgeous-Alexander won back-to-back MVP awards (2025, 2026)"]},
    {"id": "E1", "url": "https://www.espn.com/nba/story/_/id/37757464/heat-stomp-celtics-game-7-carry-dream-run-nba-finals", "cited": True, "tier": 1,
     "title": "ESPN: Heat reach the 2023 Finals vs. Jokić's Nuggets",
     "excerpts": ["they are now set to face their biggest test in Nikola Jokic and the Denver Nuggets starting on Thursday in Game 1 of the NBA Finals."]},
]


def c(claim, *ids):
    return {"claim": claim, "source_ids": list(ids), "certainty": "established"}


def blk(section, beat, kicker, text, team, number, narration, claims, sfx="whoosh", extra=None):
    x = {"hair": HAIR, **(extra or {})}
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "blocky3d", "camera": "none", "kicker": kicker, "text": text,
                       "chart": {"beat": beat, "player": NJ, "team": team, "number": number, "skin": SKIN, "extra": x}},
            "claims": claims}


def card(section, kicker, text, narration, claims, sfx="pop", players=None):
    return {"section": section, "sfx": sfx, "narration": narration,
            "visual": {"type": "hype_text", "camera": "none", "kicker": kicker, "text": text, "chart": {"players": players or []}},
            "claims": claims}


SCRIPT = {
    "title": "Imagine you're Nikola Jokić", "logline": "Drafted during a taco ad, now a three-time MVP.",
    "format": "storyline", "mood": "hype", "narrated": True,
    "look": {"team": "Nuggets", "watermark": "NJ"},
    "style_bible": {"art_direction": "", "characters": [], "locations": []},
    "scenes": [
        blk("hook", "horse", "Age 0 → 31", "IMAGINE YOU'RE JOKIĆ", "", None,
            "Imagine you're Nikola Jokić. Three MVPs, a ring, and your favourite thing in the world? Horses.",
            [c("Jokić is a three-time MVP and a champion", "P1", "R1", "M1"), c("He raced horses as a teen and owns several", "D1")], sfx="boom",
            extra={"pop": "HORSE GUY", "pop2": "WINNER"}),
        blk("age0", "born", "Age 0 · Feb 19, 1995", "BORN IN SOMBOR", "", None,
            "Age zero. Born in Sombor, Serbia, 1995. You share a tiny apartment with your parents, your grandma, and two big brothers.",
            [c("Jokić was born February 19, 1995 in Sombor, Serbia", "P1"), c("The family, including his grandmother, lived in a small apartment in Sombor", "Y1")],
            sfx="pop", extra={"noPalms": True}),
        blk("toyhoop", "toyhoop", "Kid · Sombor", "THE TOY HOOP", "", None,
            "Your big brothers, Strahinja and Nemanja, get you into hoops with a toy hoop right there in the apartment.",
            [c("His older brothers introduced him to basketball with a toy hoop in the apartment", "G1")]),
        blk("cola", "soda", "Teens · Serbia", "THE COLA ERA", "", None,
            "As a teenager, you drink about three liters of Coca-Cola a day. Not a typo.",
            [c("Jokić said he used to drink about three liters of Coca-Cola a day", "C1", "J1")], sfx="pop"),
        blk("draft", "tvdraft", "Age 19 · June 2014", "PICK 41", "", None,
            "2014 draft. Pick forty-one, Denver. The TV is showing a Taco Bell commercial, and you're asleep. Your brother calls to wake you up.",
            [c("Denver drafted Jokić 41st in 2014", "P1"), c("His pick was announced on the ticker during a Taco Bell commercial while he was asleep", "N1"),
             c("His brother woke him with a phone call", "F1")], sfx="ding"),
        blk("flight", "soda", "Age 20 · 2015", "LAST CAN", "", None,
            "Then the flight to America. Your last can of Coke? Right there on the plane.",
            [c("Jokić had his last can of Coca-Cola on the flight to the United States", "J1")], extra={"mode": "plane"}),
        blk("mvp", "oscar", "Ages 26–29", "MVP x3", "", None,
            "Then you become the lowest-drafted MVP ever. Three of them: 2021, 2022, 2024.",
            [c("Jokić won MVP in 2021, 2022 and 2024", "P1", "R1", "M1"), c("He is the lowest-drafted player to win MVP", "B1")], sfx="riser",
            extra={"big": "MVP x3", "small": "2021 · 2022 · 2024", "jacket": "#0e2240"}),
        blk("title", "trophy", "Age 28 · June 2023", "CHAMPION", "Nuggets", 15,
            "2023: Denver's first title, against Jimmy Butler's Heat, and you're Finals MVP.",
            [c("Jokić's Nuggets won the 2023 title, the franchise's first, against the Heat", "P1", "B1", "E1"), c("He was 2023 Finals MVP", "P1")], sfx="riser",
            extra={"sb": ["CHAMPS", "FINALS MVP"], "paint": "#0e2240", "pop": "FIRST TITLE"}),
        blk("stable", "horse", "MVP night", "AT THE STABLE", "", None,
            "And the celebration? You accept one of your MVPs at your horse stable back in Serbia.",
            [c("Jokić accepted one of his MVP awards at his stable in Serbia", "D1")], sfx="ding", extra={"mode": "stable", "pop": "MVP AT THE STABLE"}),
        blk("now", "score", "Age 31 · 2026-27", "STILL THE JOKER", "Nuggets", 15,
            "Eight straight All-Star nods, and you're still in Denver. Joker don't miss.",
            [c("Jokić has made 8 All-Star teams, 2019 through 2026", "P1", "R1", "D2"), c("He plays for the Denver Nuggets in 2026-27", "P1", "R1", "S1")], sfx="boom",
            extra={"sb": ["ALL-STAR", "8x"]}),
        card("question", "Your call", "BEST 2ND-ROUND PICK EVER?",
             "Greatest second-round pick ever? Joker, or someone else? Drop it below.", [], players=[NJ]),
    ],
    "engagement_question": "Greatest second-round pick ever: Jokić or someone else?", "trending_sound_fit": False,
}

FORMAT = "storyline"
PLAYERS = [NJ]
META = {
    "title": "Imagine You're Nikola Jokić 🐎🏀",
    "description": ("Nikola Jokić's whole life, one age at a time: a tiny apartment in Sombor, a toy hoop, three liters of cola a day, "
                    "drafted 41st during a taco commercial while he slept, the last can on the plane, three MVPs, the 2023 title, "
                    "and an MVP at the horse stable. Best second-round pick ever? 👇\n\n"
                    "Facts from Basketball-Reference, NBA.com, ESPN, CBS, Denver Gazette, AFP.\n"
                    "Music: Frédéric Chopin, Nocturne Op. 9 No. 2.\n\n"
                    "#NBA #Jokic #NikolaJokic #Nuggets #Shorts"),
    "tags": ["Nikola Jokic", "Joker", "Nuggets", "MVP", "Taco Bell draft", "Sombor", "Serbia", "NBA"],
}
