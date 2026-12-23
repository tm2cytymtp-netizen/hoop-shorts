# Daily run: one fact-checked NBA Short a day for umbr3off

> ## FROM DEC 23, 2026: THE "TOY" LOOK + CARTOON VOICE (look approved Dec 22, voice updated Dec 23). THIS SECTION WINS OVER EVERYTHING BELOW
> Still an "Imagine you're <player>" life story every day, posted automatically. What changed is how it looks and sounds.
> **Template: copy `daily/episodes/2026-12-23-imagine-youre-shai.py`** (same helpers `c()` and `toy()`, SRC with excerpts, MAX_SECONDS 90).
> Never use `blocky3d`, `stickman` or `hype_text` scenes any more.
>
> **Order of work** (rendering takes 45-75 min on 2 cores, so start it as soon as the script is checked):
> 1. If `daily/episodes/<today>-*.py` AND `videos/<today>-*.mp4` + `.json` already exist, the video is finished: re-check anything about the
>    present, look at a contact sheet, then go straight to step 6.
>    **Always `git pull --ff-only` again right before publishing** (step 6). If the owner's chat pushed a newer version of today's episode in the
>    meantime, look at a contact sheet of that one and publish it with `--publish-ready` instead of the older one. (Dec 23: the new Shai version, "MYSTERY + PLOT TWIST", is in the repo
>    since 12:40 pm. Publish that one, titled "He Got CUT In Grade 9... Wait For The Plot Twist", never the earlier one.)
> 2. Pick the player (queue below), research (section 3 rules: every fact from a page fetched today, big or surprising ones on 2 sources).
> 3. Write 13-16 scenes, 190-220 words, 60-85 s. **Open with our own "In this town" twist** (beat `rule`): one line about what everybody in
>    town/this league does, then "You? ..." with the TRUE thing that made him different, then "Imagine you're <first name>."
>    e.g. "In this league, big men don't shoot threes. You? You're seven feet and you never stop." Vary the rule every day. It must be fair to
>    the facts. Original wording only: never copy another channel's story, characters, sounds or thumbnails, and don't write "Roblox".
>    Last scene = `lineup` with a pick-a-side question. Funny slang in reactions; punchy short sentences.
> 4. `python daily/runner.py <episode> --no-publish > /tmp/run.log 2>&1 &` in the background; poll the log. Read **VOICE CHECK** in it: it shows
>    what a transcriber heard for every line. Any player or place name heard wrong, or a LOW line that is really a wrong word: fix its IPA in
>    `pronunciations` in `backend/app/settings_store.py` or reword, and restart. CUT stops the build.
>    ("MVP", spelling and homophones like Shai/Shay are fine.) Finished scenes and voice lines are cached, so a restart only redoes what changed.
>    If the container kills it, run the same command again: it resumes frame by frame.
> 5. Must print FACT CHECK n/n and QC PASSED. Make a contact sheet (24+ frames) and LOOK: right face in every scene, nothing cut off, text readable.
> 6. Publish the exact file you checked, no second render: `python daily/runner.py <episode> --publish-ready`, then
>    `git add videos feed.xml daily assets/photos backend/app/settings_store.py && git commit -m "Daily Short: <title>" && git push`.
>    Slots: 3:00 pm Central Mon-Fri, 12:00 pm Central Sat-Sun. The run starts about 3-4 hours early on purpose: when the video is ready, wait (sleep in
>    steps of 10 minutes or less) and push ~15 min before the slot. If the render runs late, post when it is ready (up to 3 hours late) rather than skipping.
>
> **Voice (owner, Dec 23 afternoon):** `michael_capcut`: Kokoro's Michael read naturally, then the whole clip sped up 1.35x WITH its pitch (the CapCut
> trick the "In this town..." creators use), so it is deep, fast and high at once. The runner sets it. It refuses to build if any sentence is clipped;
> the owner complained about cut-off words, so never shorten the pauses or trim tighter in `michael_tts.py`. Names use the IPA list
> `pronunciations` in settings_store.py (or `"pronunciations"` in SCRIPT for one episode). LOW = reword the line or fix the IPA. Use full names.
> **Music:** the owner's Chopin Nocturne Op. 9 No. 2, `chopin-nocturne-level.mp3`, in EVERY video (owner, Dec 23 after the Shai video went out: "loving this format, let's do this from now on"). The library and
> runner already pick it and set the level (HOOP_MUSIC_DB 0 = the Shai video's loudness); don't change either. This wins over every older music note below. Never add a commercial song (e.g. Temporex): Shorts over 60 s with a
> copyright claim are blocked by YouTube.
>
> **Story format (owner, Dec 23): MYSTERY + PLOT TWISTS, every day.** Template: the Dec 23 Shai episode. Rules:
> * You live the player's life through his eyes. Keep "you" narration with point-of-view shots (`"pov": [shot indexes]` on cut, home, run, reps).
>   Don't write "I" lines for the player: invented words in a real person's mouth. His REAL published quotes are welcome, word for word, said as a
>   quote and with the source in SRC. A great real quote is a perfect last line.
> * His face is a "?" badge (`"mystery": True`) and his name is never said, in scenes 1 to ~9. Then beat `reveal` (extra: screen, at = the second his
>   name is spoken, text2 = the title after the reveal) shows his real photo. After that, his face is in every scene. Reveal at 50-65% of the video.
> * At least 3 real twists: a small one early, the reveal, and one surprising fact near the end. EVERY twist is a verified fact (2 sources for the big
>   ones). Never invent, exaggerate or guess a twist, feeling or motive. If the life has no good twist, use an ironic true contrast.
> * Title and first scene must not name him ("He Got CUT In Grade 9... Wait For The Plot Twist"); description and tags may.
>
> **Beats** (`toy(section, beat, kicker, text, narration, claims, extra)`; `text` = big yellow title, max ~14 characters):
> | beat | shows | extra |
> |---|---|---|
> | rule | town where everybody does X, then him | rule [2 sign lines], crowd {prop: ball/none, s: size, tee, kit [c1,c2]}, kid |
> | home | hometown, dribbling, family waving | sign [2 lines], with [{s, tee, len}] faceless family, kid False for adult |
> | dream | bedroom at night, tossing a ball | poster [2 lines] |
> | cut | team list, stamp slams on it | list [title], stamp [text] |
> | reps | gym jumpers | kit [c1,c2], num, kid, wall [2 lines] |
> | run | running through town | runner {tee, pants, hair, s} faceless, kid, fit |
> | travel | toy plane with a banner | from, to |
> | draft | draft stage, suit, confetti | screen [2 lines] |
> | trade | suitcase, sign flips | from, to |
> | drive / shoot / block / dunk | arena action | sb [2] scoreboard before, sb2 [2] after; oppKit, oppNum, opp False; faces [name] = real opponent with his photo |
> | bench | alone in a dim gym (injury, loss) | calm True for a soft voice, fit |
> | podium | speech or award | screen [2 lines], cup, party, jacket, stage |
> | trophy | gold cup, confetti, team-mates | sb [2], mates (0-4), floor |
> | reveal | dark stage, "?" man spins, flash, real face | screen, at, text2 |
> | lineup | 2-4 real faces on blocks | faces [others], names, skins, hairs, nums, kits, nostar |
> When the star's team wears white/silver (e.g. Spurs), set oppKit to a dark colour so the two players look different.
> Any town beat also takes time (day/sunset/night), snow, city, seed. Any beat takes size (1.15 = very tall), hair, hairStyle
> (cap/buzz/afro/fade/bald), jacket, tee, pants, fit (jersey/school/tee/suit), ring. Don't repeat the same beat back to back; use 10+ different ones.
> If a story needs a setting that isn't here, use the closest beat with different signs/colours. Don't write new 3D code in an unattended run.
>
> **Faces:** the render stops if the star or anyone in `faces` has no licensed photo. For a NEW photo, look at the crop; if the face isn't centred add
> `"face": [cx, cy, r]` (fractions of image width) to its json in assets/photos.
> **Sensitive scenes** (death, illness, violence, poverty): `extra: {"calm": True}`, no slang, beat `bench`, `dream` or `home`.
> **NEXT, Dec 24: Victor Wembanyama (owner asked for him by name: "Wemby next").** Don't swap him for anyone else.
> **The owner approved this whole format on Dec 23 (look, voice, mystery + plot twists, Chopin): keep it the same every day.**
> **Queue (all have a cached photo):** Victor Wembanyama, LeBron James, Kareem Abdul-Jabbar, James Harden, Ray Allen, Damian Lillard, Klay Thompson,
> Jalen Brunson, Devin Booker, Cade Cunningham, Bam Adebayo, A'ja Wilson, Amen & Ausar Thompson, Tyler Herro. After that, the older queue below if
> a photo can be downloaded. Skip anyone already in feed.xml as a life story.
> End every description with the sources line, "Music: Chopin, Nocturne Op. 9 No. 2. Narration: computer-generated voice." and hashtags.

# (older notes)

> Dec 10, 2026: "Imagine you're Kawhi Leonard" was approved by the owner and published by hand. Normal rules from Dec 11.
> ## FROM DEC 15, 2026: EVERY DAY IS AN "IMAGINE YOU'RE <PLAYER>" LIFE STORY (owner, Dec 14)
> The owner wants these every day, posted automatically (no approval step). This **replaces** the weekly
> rhythm in section 2 and the 30–55 s length rule: life stories run 70–90 s (`MAX_SECONDS = 90`).
> 1. **Prepared episode first:** if `daily/episodes/<today>-imagine-youre-*.py` exists, use it. Its facts are
>    historical: re-check any line about the present (current team, injury, award counts) against today's
>    sources, keep the rest, render, check, publish. Don't shorten or reformat it.
> 2. **Otherwise write one** by copying the newest `daily/episodes/*-imagine-youre-*.py` exactly (same helpers,
>    `blk()`/`card()`, SRC with excerpts, `c()` claims, MAX_SECONDS 90, ~190–230 words, 10–13 scenes, a
>    question card last). Pick the next unused player from this queue (skip anyone already in feed.xml):
>    Allen Iverson's Hampton/Georgetown/MVP years (keep legal history out), Ben Wallace, Dikembe Mutombo, Hakeem Olajuwon,
>    Larry Bird, Pascal Siakam, Isaiah Thomas, Tim Duncan, Dirk Nowitzki, Steph Curry, Shaquille O'Neal,
>    Dwyane Wade, Luka Dončić, Shai Gilgeous-Alexander, Victor Wembanyama, Anthony Edwards, Draymond Green,
>    Magic Johnson, Yao Ming, Manute Bol. Done so far: Kawhi, Kobe, Rodman, Giannis, Butler, Jokić, Iverson, Luka (Dec 20).
> 3. **Scenes = existing `blocky3d` beats with params** (see 3d/blocky.js): hook, born (`set: athens`, `noPalms`),
>    carwash, night, game16, college (`paint`, `trim`, `sb`), draft (`year`,`pick`,`by`,`to`), trophy (`sb`,`paint`,`pop`),
>    claw, bounce, score (`sb`), toronto, italy, rings, micdrop, oscar (`big`,`small`,`jacket`), banners, sunset (tribute),
>    janitor, rebounds, hair, wedding, wrestling, northkorea, athens (`mode` hook/hustle), papers (`mode` no/yes),
>    sepolia, snowrun, finals (`faces`,`oppNum`,`oppShirt`,`oppTrim`), brothers (`faces`,`names`,`kits`), miami
>    (`truck`,`banner`,`pop`), coffee (`price`,`sub`), couches (calm), family, rehab (`sb`), horse (`mode` stable),
>    toyhoop, soda (`mode` plane), tvdraft (`ticker`,`ad`). Reuse and re-skin these; don't build new 3D beats in an
>    unattended run. Every scene's narration must be backed by `claims` with sources fetched today.
> 4. **People:** the star's head is his licensed Commons photo (pin namesakes in `commons.PINNED`). Other real
>    players appear only via `extra.faces` with their own licensed photo, otherwise faceless. Private people
>    (family, friends, coaches) are always faceless generic figures. Deaths, abuse, homelessness, illness: calm
>    narration, `sfx: ""`, no slang. Brand names may be said as facts but never drawn (generic labels only).
> 6. **FACES IN EVERY VIDEO (owner, Dec 15, hard rule):** the star must have his real photo badge in every scene, and
>    every other real player shown must have his own photo badge too. Before writing, check `assets/photos/<slug>.jpg`.
>    If the star has no cached photo and the download fails (Wikimedia often refuses this network), **pick the next
>    queued player whose photo IS cached** instead. Never publish a star with an initials badge. Other real players
>    without a cached photo are simply left out of the script (don't show them faceless). Private people (family,
>    friends, coaches) stay faceless generic figures. Cached so far: Giannis, Thanasis, Kostas, Alex Antetokounmpo,
>    Devin Booker, Dennis Rodman, Jimmy Butler, Nikola Jokić, Allen Iverson (+ older ones in assets/photos).
> 5. Hook in the first 2 s, funny slang elsewhere, Chopin bed at -8 dB, pronunciations added to
>    `settings_store.py` for every hard name. QC 22/22 + FACT CHECK n/n + contact-sheet look, then publish.

> **Sun Dec 13, 2026:** the owner chose `daily/episodes/2026-12-13-imagine-youre-giannis.py` (a finished life-story
> episode, MAX_SECONDS = 90, ~86 s) for this slot. Post it in place of the usual Sunday format: re-check its facts
> (all historical; nothing season-based), do NOT shorten it or convert it to "week in numbers", render, check the
> contact sheet and publish as normal. The brothers' and Devin Booker's photos are pinned in commons.PINNED; if
> Wikimedia refuses the download those figures stay faceless (that's acceptable, never use a different person's photo).


This file is the standing instruction for the scheduled daily run. The owner asked for one Short every day,
made and posted automatically and **public** (owner's choice, 2026-11-25). Posting is done by the owner's own
Zap ("Hoop Shorts: feed → YouTube"), which uploads every new `feed.xml` item publicly. **Adding an item to
`feed.xml` and pushing therefore publishes the video.** Only do that when every check below has passed.

## 0. Setup (fresh session)
```bash
git clone https://github.com/tm2cytymtp-netizen/hoop-shorts /home/claude/hoop-shorts   # or use the attached repo
cd /home/claude/hoop-shorts
pip install -r backend/requirements.txt --break-system-packages -q
which ffmpeg || (apt-get update -qq && apt-get install -y -qq ffmpeg)
```
The runner downloads the Kokoro voice model from GitHub on first use.

## 1. Should today run?
* Date in America/Rankin_Inlet (Central). **Skip** these dates (videos already scheduled by hand):
  2026-11-26, 2026-11-27, 2026-11-28.
* Skip if `feed.xml` already has an item whose guid starts with today's date.

### Prepared episodes
If `daily/episodes/<today's date>-*.py` already exists, it was prepared in advance with older data (its
docstring says what to refresh). Use it as the plan, but **re-fetch every number and claim today**: update
SRC, the narration, claims, `THRU` date and description to match today's sources (add anything new, e.g.
another 50-point game, and keep the video 30–55 s). Then continue at step 5. Never publish it unrefreshed.

## 2. Today's format (weekly rhythm)
| Day | Format | Slot (Central) |
|---|---|---|
| Mon | Weekend standouts in the numbers | 3:00 pm |
| Tue | Head-to-head comparison (2–3 players, one question) | 3:00 pm |
| Wed | Breakout or slump: this season vs last season | 3:00 pm |
| Thu | History / GOAT-style debate by the numbers | 3:00 pm |
| Fri | Storyline: injury, trade, streak, milestone in the news | 3:00 pm |
| Sat | Top-5 ranking (with an all-time or league context) | 12:00 pm |
| Sun | Week in numbers: the week's biggest stat lines and leaders, extra-flashy | 12:00 pm |

Pick the most timely topic that fits the format (search today's NBA news). Avoid repeating a player who led
one of the last 3 videos unless the news demands it.

### If you skip a day, leave a note (added 2026-12-01)
The Nov 29 and Nov 30 runs skipped without saying why. If you skip, write `daily/logs/<YYYY-MM-DD>.md` with the
exact step that failed and the error text, commit it and push it (do NOT touch feed.xml). The owner reads these.

### Getting stats pages (added 2026-12-01)
Fetching a page can be refused when its URL didn't come from the task prompt or a search result, and nobody is
around to approve it. So: start from the Basketball-Reference URLs listed in the task prompt (league per-game,
standings, leaders); for a player page, run a WebSearch first and fetch the URL it returns. If B-Ref is refused,
NBA.com / ESPN / StatMuse pages from search results are acceptable primary-ish sources, cross-checked against one
another. Only skip if no number can be verified two ways.

### BUILD VIDEOS EVERY DAY (owner request, 2026-12-07: "these type of videos from now on")
Every daily video is now a build video (blueprint mannequin, parts snap on, each tested). The old daily formats
(head-to-head, ranking, etc.) are retired; their research rules still apply. Two alternating series:
* **Dec 8, 2026 and every second day after (days since 2026-12-08 even): "How to Build a Hall of Famer"** (below).
* **The days in between: "How to Build <current star>"** (format `star_build`): same template, but each part is
  a skill backed by THIS SEASON's verified numbers (per-game page in the task prompt), e.g. "How to Build Wemby"
  (block: BPG; three: 3P%; dunk; head = MVP-level PPG). Pick stars fans know instantly and rotate (Luka, Wemby,
  Shai, Giannis, Jokić, Curry, LeBron, Edwards, Brunson, Cade, Flagg...); a star in the news this week goes first.
  Don't repeat a player within 14 days.
* If a huge milestone happens (e.g. a record broken last night), it's OK to frame it as a build of that player.

* Prepared episodes live in `daily/episodes/hof/NN-name.py`. Post the lowest-numbered one whose slug is not yet
  in feed.xml (`python daily/runner.py daily/episodes/hof/NN-name.py`). Re-verify every number first.
* If none is left, write the next one yourself by copying `hof/01-kobe-bryant.py` exactly: hook hype_text
  ("HOW TO BUILD <NAME>", face), then 4 build steps (`stickman` with `chart.build`: part order arms → torso → legs
  → head, so the head/face is the final reveal), each with a signature skill + one verified career stat + a fitting
  move (shooters: fadeaway/three; bigs: block/dunk; guards: crossover/layup; last step: celebrate), then
  "WHO DO WE BUILD NEXT?". 30–40 s, slang in the reactions only.
* Order: Kobe Bryant, Michael Jordan, Shaquille O'Neal, Allen Iverson, Dirk Nowitzki, Tim Duncan,
  Hakeem Olajuwon, Magic Johnson, Larry Bird, Dwyane Wade, Kevin Garnett, Ray Allen. If comments on earlier
  builds ask for someone (Hall of Famers only), move them up. Only inducted Hall of Famers.

### Retention rules (from the first week's analytics, 2026-11-29)
90% of views come from the Shorts feed, so the first second decides everything.
* **Famous face + high stakes in the first second.** Lead with a star most fans know instantly (Luka, LeBron,
  Wemby, Shai, Giannis, Curry, Jokić...), on screen from frame one (hype_text `chart.players`). If the story is
  about lesser-known players, frame it through a star ("Five guys are outscoring LeBron this year...").
  Avoid low-stakes framings like "could be" / "what happens after".
* **30–45 seconds.** QC fails anything over 50 s. Cut side stories before cutting the payoff.
* **End on a pick-a-side question** naming the options ("Luka, Wemby or Cade?", "Over or under 19.2?"),
  matching hype_text text and META description. It drives comments.
* Prefer debate topics (GOAT-style, X vs Y, best ever at...) over lists of fringe names.
* On big US holidays (Thanksgiving, Christmas), still post, but pick the most famous names available.

### 3D (owner request, 2026-12-07: "replace all the 2d ones with 3d")
Every `stickman` scene now renders in 3D (backend/app/pipeline/stickman3d.py + 3d/): rigged body, build-step
dissolve, real court/hoop, same stats/labels. It needs Chrome (/usr/bin/google-chrome) and installs three.js +
Playwright itself; ~3 min per scene, so a full video takes ~15 min: start rendering early. If 3D fails the scene
falls back to 2D automatically (the log says "using 2D"); that is fine, post anyway.

### Voice and humour (owner request, 2026-11-28)
The owner loves the funny style. Add 2–4 bits of light hoops slang per video, e.g. "no cap", "cooking",
"built different", "absolute menace", "different breed", "he's HIM", "ankles? gone", "that's video-game numbers".
Put slang in the reactions around the numbers, never inside a claim or a number, and keep stats exactly as
sourced. No profanity, slurs, or jokes about anyone's looks, family or personal life (Bam/A'ja-style joke math is fine).

### Voice, delivery and flow (owner request, 2026-12-08: "keep this from now on")
* **Every video uses the debate-show host voice** (`debate_host` = Kokoro `am_fenrir*0.65+am_onyx*0.35`, broadcast
  polish `fx: broadcast`, speed 1.15). The runner sets it; don't switch to other voices. It's an ORIGINAL loud,
  emphatic hot-take host: never imitate a real broadcaster's voice or catchphrases.
* **Human pacing is automatic** (`phrased` mode): each sentence is voiced on its own and joined with a pause
  chosen by its ending: "." short breath, "!" a beat, "?" a longer beat, "..." a dramatic hold. Captions and
  scene cuts are timed from the real audio. Real pauses make videos ~15% longer than before: write ~10% fewer
  words (about 25-30 words per 10 seconds).
* **Flashy, fast intro:** open on motion (a 3D `stickman` dunk with `dynamic: true`, or b-roll), not a static
  card (set `chart.title_from: 0.25` so the hook title is on screen from the first frame), and keep the hook line pause-free: no "..." and no question until the last sentence of the hook.
* **Write for the ear, as one connected take:**
  - One idea per sentence; mostly short sentences, with a longer one now and then for rhythm.
  - Link the scenes with transitions so it's a story, not a list: "So the bodies match. But the brains?",
    "Now defense. This is where it gets serious.", "Side by side...".
  - Use "..." for a dramatic beat right before a payoff ("Ausar grades out at 4.4... Amen at 2.1."), and
    ":" to set up a number ("Amen is the scorer: 16.7 points a game"). Max 2-3 "..." per video.
  - Debate energy: rhetorical questions, punchy reactions ("Not close.", "Efficient!", "Now that's a debate."),
    and a closing pick-a-side question. No ALL-CAPS words (the voice spells them out).
* **Longer specials** (e.g. "How to Build the Thompson Twins", daily/episodes/2026-12-09-how-to-build-thompson-twins.py) may set
  `MAX_SECONDS = 90` in the episode file. Defense (SPG, BPG, DBPM) and advanced (TS%, PER, BPM, WS/48) sections
  use `tally` charts; label Basketball-Reference-only metrics with "Basketball-Reference" in the subtitle.
* **Real bodies + dynamic camera for builds:** stickman build scenes can take `chart.body` = {height_in (barefoot),
  wingspan_in, weight_lb} from the NBA Draft Combine (2 sources) so the 3D body matches the player, and
  `chart.dynamic: true` for the sweeping orbit + low-angle payoff camera. Prefer moves without an opponent for
  the final reveal (the 2-player camera can lose the hero on a crossover).

### 3D characters: realistic athlete bodies (owner request, from 2026-12-09)
Every 3D `stickman` scene uses the realistic, stylized athlete body by default (`3d/models/athlete.glb`, built by
`3d/tools/make_body.py` from MakeHuman/MPFB, CC0): a muscular basketball build with a separate baggy jersey
(V-neck, trim, side panels), loose knee-length shorts with side stripes, socks and rigid high-top sneakers, all in
the team's colours, cel-shaded with ink outlines. The defender uses the same body in a neutral white uniform.
For every player scene set, in `chart`:
* `number`: the player's CURRENT jersey number, verified today on two sources (e.g. StatMuse + ESPN). Skip it if
  it can't be verified. Retired legends: the number they're best known for, verified the same way.
* `skin`: one hex tone close to the player's skin in their licensed photo (e.g. "#4a2c1e"); default "#5a3a28".
* `team`: nickname or city ("Rockets" and "Houston" both work) so the uniform gets the real team colours.
* `body`: combine measurements when building a player (see above).
Rules that don't change: the head is ALWAYS the licensed photo badge (never a modelled face); no team names,
logos or wordmarks on the uniform, only numbers and colours. Set `"model": "ybot"` only to get the old grey
mannequin back. Don't regenerate `athlete.glb` during a daily run (that needs Blender; see `3d/tools/README.md`).

### Photos and clips in every video (owner request, from 2026-11-29)
Every video uses licensed media when Wikimedia Commons is reachable (the runner checks automatically,
`HOOP_PHOTOS=auto`; it prints "licensed photos/clips: ON"):
* Player photos appear automatically on `big_number` (when its source is a player), `all_time_rank` rows,
  `head_to_head`, `comeback_card`.
* Every `hype_text` scene gets `chart.players` (2–4 names whose faces pop in) over the animated background.
  **No stock b-roll** (owner request, 2026-11-28: it looked awkward). Never set `chart.broll`.
* The runner adds every photo/clip credit to the YouTube description (CC BY / BY-SA licences require it).
* After rendering, open 2–3 frames with photos and check each face is plausibly the named player. Look up the
  Commons file title in the run log. If a photo looks wrong (a different person, a logo or a crowd), set
  `HOOP_PHOTOS=off` for that video rather than risk the wrong face.
* **Stickman moments (owner request):** every video gets 1–2 `stickman` scenes for its biggest moment:
  a cartoon stick body in team colours with the player's licensed photo as a bobblehead, doing
  `chart.action` = `shoot` (jumper + swish), `three` (step-back three), `dunk` (drive, slam, hang on the rim),
  `layup` (finger roll), `block` (swats a faceless grey shooter: "REJECTED"), `crossover` (grey defender falls:
  "ANKLES: GONE") or `celebrate` (jump + flex, confetti). Match the move to the stat: scoring → shoot/three/dunk,
  blocks → block, assists/handles → crossover, wins/awards → celebrate. Don't repeat the same move twice in a video.
  `text` pops on the payoff (e.g. "53 POINTS"), `kicker` gives the date/opponent. Sound cues (dribbles,
  swish, rim clang, crowd) are added automatically and timed to the animation. Use `camera: "none"`.
  It's an obvious cartoon (no realistic likeness), so it isn't "altered/synthetic" content for YouTube's label.
* **No NBA game footage or highlight clips, ever**: broadcast footage is copyrighted (Content ID claims,
  strikes). The licensed Commons b-roll is the "clips" part.

Sunday is the flashiest video of the week: 7–9 scenes, mostly motion charts, all with photos.

## 3. Research rules (hard)
* Every number on screen or in narration comes from a source fetched **today**: Basketball-Reference first
  (player pages, league per-game page, leaders pages), Wikipedia/AP/ESPN for news facts. Cross-check
  anything surprising against a second source.
* Season stats are live: label them "through <date>" and say "so far" when the season is in progress.
* No fabricated quotes, no predictions stated as fact, no rumours as fact.
* No NBA game footage, broadcast clips, logos, or copyrighted music (copyright, Content ID strikes). The ONLY music
  allowed is a public-domain recording of a public-domain piece listed in `assets/music/library.json` (see
  "Background music" below). No AI images or
  likenesses of real players. Player visuals = team-colour badges (or Wikimedia Commons photos with
  attribution if that domain is reachable). No impersonating real broadcasters.

## 3b. The first 2 seconds (owner rule, every video)
Viewers decide to swipe in about 2 seconds, so **don't open on a bare number** ("Luka is averaging 36.6...").
Open with a high-stakes hook or a visual question that makes them need the answer, and keep it true:
* "Only TWO players in NBA history have scored like this..."
* "Luka is doing something even Kobe never did."
* "This hasn't happened since 1974."
The number comes in the next sentence as the payoff. The scene 1 `hype_text` should be a short question or
claim (≤6 words), with faces (`players`) and b-roll, so the very first frame already has a face and motion.
Every hook still has to be backed by a claim in SRC (check "only", "never" and "first" especially hard).

## 4. Write the episode
Create `daily/episodes/YYYY-MM-DD-<slug>.py` with the same shape as `daily/episodes/_example_luka.py`:
`SRC` (every number the video shows), `SCRIPT` (scenes with narration, visual, claims), `META`
(title, description, tags), `FORMAT`, `PLAYERS`.
* 30–55 s of narration, 6–9 scenes, hook first, one clear question at the end (either/or questions get more
  comments, e.g. "Luka or Jordan? Pick one 👇").
* Chart types (data-linked; renderer reads numbers from SRC): `hype_text`, `all_time_rank` (L# source),
  `head_to_head` (2–5 players, career or `season`), `tally`, `comeback_card` (tone positive/injury,
  before_head/after_head), `season_bars`, `line_compare`, `big_number`, `slope`, `leaderboard`.
* `SCRIPT["look"] = {"team": "<main team>", "watermark": "<jersey number>"}` tints the animated background.
* Description: 1–2 sentence summary, the question, "Stats: Basketball-Reference, through <date>.", 3–5 hashtags
  including #NBA and #Shorts. Title ≤ 70 chars, no clickbait that the video doesn't pay off.
* Names: check pronunciation with `kokoro_onnx.tokenizer.Tokenizer().phonemize(name, "en-us")`; add
  respellings or `/ipa/` to `SCRIPT["pronunciations"]` (global defaults live in backend/app/settings_store.py).

## 5. Render and check
```bash
python daily/runner.py daily/episodes/<file>.py --no-publish
```
Must print `FACT CHECK: n / n` and `QC PASSED 22/22`. Then pull 6–8 frames with ffmpeg into a contact sheet
and **look at it**: no text overlapping captions, numbers readable, nothing cut off. Fix and re-render if not.

## 6. Publish (only if everything passed)
```bash
rm videos/<file>.mp4      # the --no-publish copy
python daily/runner.py daily/episodes/<file>.py   # renders again and adds the feed item
git add videos feed.xml daily/episodes && git commit -m "Daily Short: <title>" && git push
```
Time it so the push lands within ~15 minutes before the slot (the Zap checks the feed every ~15 min).
Verify `https://raw.githubusercontent.com/tm2cytymtp-netizen/hoop-shorts/main/feed.xml` shows the new item.

## 7. If anything fails
Do **not** publish. Tell the owner in one or two sentences what failed and why (failed check, a number
you couldn't verify, render error). A skipped day is better than a wrong stat.


### Background music (owner request, from 2026-12-09)
Every video gets a quiet piano bed under the narration (e.g. Chopin's Nocturne Op. 9 No. 2). Rules:
* Only recordings that are themselves public domain / CC0 (e.g. Musopen releases) go in `assets/music/`, each with a
  `library.json` entry (`commercial_use: true`, license, license_url, title, artist, moods). Never a commercial
  recording, even of a public-domain piece: the recording has its own copyright.
* The pipeline mixes it at `music_volume_db` (-8 dB, owner raised it again on the evening of 2026-12-10; it still ducks under the voice) and ducks it under the voice automatically
  (sidechain), and adds the credit to the description. If the library is empty it renders without music.

### Camera + motion (owner request, from 2026-12-09)
More movement and more dynamic camera angles in every 3D scene: always set `chart.dynamic: true` on stickman
scenes. The ant comedy page (3d/ant.js) has a built-in cinematic layer (orbit drift, handheld wobble, impact shake,
dutch tilt and FOV punch on bonks/swishes) and idle players that never stand still.


### Scrapped (owner, 2026-12-10)
The "Kings vs a dying ant" special is scrapped: do not post it (kept only in daily/episodes/drafts/scrapped/).

### Pronunciations (owner, 2026-12-10)
Names the voice gets wrong live in `backend/app/settings_store.py` → voice.pronunciations (respelling, or exact IPA in
/slashes/). Before writing a script with a new or foreign name, phonemize it (kokoro_onnx Tokenizer) and add a fix if
it sounds wrong. Already fixed: Kawhi, Rieti, Gianna, Divac, Vlade, Jokic, Nikola, Wembanyama, Embiid, Tatum, Sengun,
Kuminga, Ausar, Shai, Jrue, Sabonis, Domantas, Vucevic, Nurkic, Jaime Jaquez, Olajuwon, Nowitzki, Dwyane, Shaquille,
Durant, Mikal.
