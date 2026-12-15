# Farm Fury Cannonfire: January 2027 relaunch plan

Written 2026-12-15 from the social review of the same day
([report](https://claude.ai/artifact/C4suNuysetXT8A1tqnDLdu)). One goal: **installs of Cannonfire from the US, UK and
Europe**. Views, likes and followers only matter if they lead to installs.

- Google Play: https://play.google.com/store/apps/details?id=com.farmfury.cannonfire
- App Store: https://apps.apple.com/app/id6834522614
- Web demo: https://www.farmfurygames.com/play/cannonfire/

---

## 1. What the numbers told us, and what changes

| What we saw (Nov 15 - Dec 15) | What it means | The change for January |
|---|---|---|
| Most viewers leave at 0:01-0:02 on every TikTok post; average watch 2.5-3.4 s | The first second decides everything. Logos, titles and walk-ins lose the viewer before anything happens | **Frame 1 is the payoff**: a tower already falling, a robot already flying. The voice-over starts at 0.0 s |
| The 9 s "Who would you pick?" post: 6.4 s average watch, 11% full views (2-4x everything else) | Short + a question works | **7-15 s for gameplay**, one question on screen in second 1, every time |
| Ep 10 (59 s): 0% full views | Long episodes don't work on cold audiences | Story only as **20-25 s parts**, each ending on "Part 2 tomorrow" |
| Carousels and stills: 0-3 views | Stills need followers; there are about 20 | **No stills as feed posts.** Stills go to the stores, press kit and Reddit |
| Instagram cross-posts: average 32 views, 12 of 45 got zero | Instagram ignores copies of Facebook reels | **Instagram gets its own cut**: trending audio picked in the app, no voice-over, posted at a different time |
| YouTube Shorts: 44% of views come from search | Titles are search terms | **Search-term titles** ("free cannon game", "angry birds style farm game") |
| 52% of TikTok viewers in South Africa, 5% in the US | Organic posting from SA seeds SA | **Paid seeding** of proven clips to US/UK adults 25-44, plus Apple Search Ads |
| Cannonfire barely appears in the posts reviewed | Our most readable game is missing | **Cannonfire leads January.** Arcade and Stampede pause until mid-February |
| No measurable installs from social | We can't see what works | **Tracked links** per platform (section 7) and a weekly check of installs by country |

What stops: three or more posts a day, carousels, identical cross-posts, 40-60 s episodes, the 07:30 and 16:30 SAST
slots, cross-promo between our own games as a "growth" tactic (same audience).

---

## 1b. Targeting: tags, wording and who the platforms think we're for

The tags in the past post plans (counted from `FarmFury_Arcade/Tools/content-pipeline/plans`) were mostly
#farmfury, #farmanimals, #familygames, #cartoon, #animation, #cuteanimals, #kidsanimation, #gamesforkids. Our analytics
show exactly that audience: adults who watch Masha and the Bear, party entertainers and pet videos. **The tags and the
wording told the platforms "cartoon for kids", so they found cartoon viewers, who don't install games.**

How much tags matter (2026): on TikTok and Instagram they're a small signal. The platforms mostly read the picture,
the spoken words, the on-screen text and who watches to the end. On YouTube they matter more, because 44% of our
Shorts views come from search. So we fix all four signals together, not just the hashtags:

| Signal | Before | January |
|---|---|---|
| Hashtags | cartoon / animation / cute animals / kids | **3-5 per post, game-intent only:** #mobilegames #physicsgame #iosgames #androidgames #indiegame (+ #angrybirds-style only in YouTube titles, never as a tag) |
| Spoken and on-screen words | story, characters, "farm friends" | **game words the algorithm can hear and read:** "cannon", "free game", "level", "one shot", "three stars", "topple the tower" |
| Caption first line | episode titles | **what it is + a question:** "Free cannon game. Could you do it in ONE?" |
| Picture | Kling story scenes | **gameplay footage, HUD visible** (it's how TikTok and YouTube classify a video as "mobile game") |
| Who engages first | South African friends and family | US/UK gamers and parents via the paid seeding (section 9). Ask friends not to like or share the January posts in the first hour; their engagement re-seeds South Africa |

Drop entirely: **#kidsanimation, #gamesforkids, #kids, #cartoon**. Besides pulling the wrong audience, kids tags can
get a YouTube video treated as "made for kids", which turns off comments and personalised recommendations. Check
YouTube Studio > Settings > Channel > Advanced: the channel should be **"No, not made for kids"**, and each Short set
the same way (the game shorts are aimed at parents and teen-plus players).

Search-term titles for YouTube (the words people type): "free cannon game", "physics game for iPhone", "tower
topple game", "angry birds style game with farm animals", "best free mobile game 2027".

## 2. The changeover story: from Stampede to Cannonfire

Everything in January tells one simple story, so a viewer who sees two or three clips gets it:

> The animals ran the robots off the farm in Stampede. The robots stopped running and **built walls**. So the farm
> loaded **a cannon**.

- **The line that carries the changeover** (already in the saga, clip 13.10, the Overlord): "They run through
  everything. Then we will build... WALLS."
- **The answer** (Cluck, 14.6): "...we go OVER it!"
- **The promise** (Bessie, 15.6): "One good hit. Gravity does the rest."

Every short ends on the same end card: **"Farm Fury CANNONFIRE · FREE on iPhone and Android"** over both store badges.
No other game is mentioned in January.

Wording rule (the game now has a mixed audience, including children): robots are **toppled, knocked over, sent
tumbling**, never "blown up", "destroyed" or "killed".

---

## 3. Production rules for every short

1. **0.0 s: the payoff.** First frame is mid-collapse or mid-flight. Then (optionally) rewind to show the shot.
2. **0.0-1.0 s: the question or challenge on screen**, large, top third, 3-6 words: "Could you do it in ONE?"
3. **The voice-over starts at 0.0 s.** No silence, no music-only intro. A sound effect (cannon boom, crash) on frame 1.
4. **7-15 s** for gameplay shorts, **20-25 s** for story parts. Never over 30 s in January.
5. **Burned-in captions** for every spoken line (most people watch muted). White, thick black outline, lower-middle.
6. **Loop:** the last frame matches the first, so a re-watch counts as a full view.
7. **End card, last 1.5 s:** the logo, "FREE on iPhone and Android", both badges. Same card on every short.
8. **9:16, 1080x1920, 30 fps.** Keep text out of the bottom 20% and the right 15% (platform buttons).
9. **One game, one idea per short.**
10. **Covers:** a different animal and colour each time, 3-5 word title, so the profile grid doesn't look like one
    video repeated.

**Capture:** record gameplay on a phone with the tools in `tools/review/` (scrcpy recorder), landscape, then crop to a
9:16 window that follows the action. The game's slow-motion flight (FlightPace 0.6) is ideal for tension shots; the
two-room camera pan with its world wipe (hurricane, blizzard, bubbles) is ideal for transitions. Use a save with all
worlds unlocked (F1 debug panel, Unlock All, in a dev build) for the world-tour clips.

---

## 4. January calendar

The Meta posts already scheduled run to 11 Jan and TikTok's to 23 Dec, as agreed: leave them, add nothing new
alongside them.

| Dates | What happens |
|---|---|
| **23 Dec - 4 Jan** | Record all voice lines (section 6) and gameplay. Edit the first 8 shorts. |
| **27 Dec - 10 Jan** (TikTok gap) | **Test on TikTok only**: one short a day at 01:00 SAST (18:00 New York), in this order: C01, C02, C05, C03, C06, C11, C04, C09. Read retention after 48 h each. |
| **5 - 11 Jan** | Store page fixes go live (section 8). Tracked links set up (section 7). Edit the rest of the shorts. |
| **12 Jan** | **Relaunch day** on all four platforms with C14 (the changeover) + pin it. |
| **12 - 18 Jan** | One short a day per platform. Facebook and YouTube at 20:00 SAST, TikTok at 01:00 SAST, Instagram at 22:00 SAST with its own cut. Lead with the two best TikTok test results. |
| **19 - 25 Jan** | Story parts C15a-c go out (one every other day) between gameplay shorts. **Paid starts** (with your go-ahead): Apple Search Ads US+UK, Meta boost of the best short. |
| **26 Jan - 1 Feb** | Keep posting the winners' format; drop the formats under the bar (section 9). Post on r/iOSGaming Developer Saturday (31 Jan). Send the press kit. |
| **2 Feb** | Review installs by country; decide February's budget split. |

**Which short goes where**

| Short | TikTok | YouTube Shorts | Facebook | Instagram |
|---|---|---|---|---|
| Voice-over cut | yes | yes | yes | no |
| Music-only cut (trending audio added in the app) | no | no | no | yes |

---

## 5. The shorts (full scripts)

Voice files are named `cf_<short>_<line>.mp3` (e.g. `cf_c01_1.mp3`). Every voice is one already saved in ElevenLabs
(see the voice briefs in `FarmFury_Arcade/Tools/storyline/FarmFury_Voice_Script.md`); **no new voices are needed**.
The full recording sheet, grouped by voice, is in section 6.

Columns: **Time** · **Picture** · **On screen** (burned-in text) · **Voice** (who: line).

---

### C01 · "One shot. Whole tower." (9 s) · lead short

**Search title (YouTube):** One shot topples the whole tower 🐔💥 Free cannon game for iPhone and Android
**Caption:** Could you do it in ONE? 👇 Farm Fury Cannonfire is free on iPhone and Android. #mobilegames #indiegame #physicsgame #iosgames #androidgames

| Time | Picture | On screen | Voice |
|---|---|---|---|
| 0.0-1.5 | A tall wonky tower **already tipping**, robots sliding off; crash SFX on frame 1 | **Could you do it in ONE?** | Cluck: "ONE shot. WHOLE tower!" |
| 1.5-3.0 | Hard cut back: the cannon, Cluck loaded, the aim drag | 3 seconds earlier... | Bessie: "Pull back. Aim low." |
| 3.0-6.5 | Slow-motion flight; Cluck hits the base post; the tower leans, slowly, then fast | (none) | Bessie: "One good hit. Gravity does the rest." |
| 6.5-7.5 | Last robot topples; "STAGE CLEARED!" banner | ONE SHOT! | Cluck: "Did you SEE that?!" |
| 7.5-9.0 | End card | FREE on iPhone and Android | (none) |

Loop: the end card fades back into the tilting tower of frame 1.

---

### C02 · "Which animal would you launch?" (9 s) · copy of our best performer

**Search title:** Which farm animal would you launch? 🐄🐷🐑 Farm Fury Cannonfire
**Caption:** Comment your pick 👇 Each one has a different power. Free on iPhone and Android.

| Time | Picture | On screen | Voice |
|---|---|---|---|
| 0.0-1.0 | Character Select carousel spinning fast, all 8 animals | **Which one would you LAUNCH?** | Bessie: "Eight animals. One cannon." |
| 1.0-6.5 | Quick cuts, 0.7 s each: each animal's ability hitting a tower (eggs, ground slam, bounce, wool balls, water swirls, horseshoes, feather bombs, mud) with its name | CLUCK · BESSIE · PERCY · WOOLLY · DUCKY · HORACE · GERALD · BILLY | (sound effects only) |
| 6.5-7.5 | Carousel stops on a "?" card | Comment your pick 👇 | Cluck: "Who are you picking?" |
| 7.5-9.0 | End card | FREE on iPhone and Android | (none) |

---

### C03 · "Last animal. Last robot." (12 s) · tension

**Search title:** Last shot, last robot... 😬 Free farm cannon game
**Caption:** Would you have made it? 👇

| Time | Picture | On screen | Voice |
|---|---|---|---|
| 0.0-1.5 | Close on the HUD: one animal left; one robot on top of a tall tower | **1 animal. 1 robot.** | Cluck (whisper): "Okay. Okay okay okay. Last one." |
| 1.5-3.0 | The aim drag, the dotted arc wobbling | Would YOU make it? | Bessie: "Steady, Clucky." |
| 3.0-8.0 | Fire; long slow-motion flight; heartbeat SFX; the hit; the tower sways... and holds... then falls | (none) | (none: let it breathe) |
| 8.0-10.5 | The robot tumbles off; 3 stars fill one by one | (none) | Cluck: "YES! YES! THREE STARS!" |
| 10.5-12.0 | End card | FREE on iPhone and Android | (none) |

Alternative ending for a second post (C03b): the tower holds; Cluck: "...it's fine. Everything's fine."; on screen
"Rate this fail 1-10 👇". Two posts from one recording session.

---

### C04 · "Stone? That's mine." (8 s) · Bessie

**Search title:** This cow breaks stone walls 🐄 Ground Slam · Farm Fury Cannonfire

| Time | Picture | On screen | Voice |
|---|---|---|---|
| 0.0-1.0 | Bessie mid-slam, the shockwave ring already rippling | **Stone walls? 🧱** | Bessie: "Stone?" |
| 1.0-2.5 | Wide: a stone fortress; Bessie loaded | (none) | Bessie: "That's mine." |
| 2.5-6.5 | The shot; the slam; the stone pieces shove outward; the robots tumble | GROUND SLAM | Cluck: "She's been waiting ALL year for that." |
| 6.5-8.0 | End card | FREE on iPhone and Android | (none) |

---

### C05 · "Eggs away!" (8 s) · Cluck (the topic did 115 on TikTok)

**Search title:** Chicken drops egg bombs on robot tower 🥚 Free cannon game

| Time | Picture | On screen | Voice |
|---|---|---|---|
| 0.0-1.0 | Eggs already raining onto a tower, robots wobbling | **Tap mid-air for... 🥚** | Cluck: "EGGS AWAY!" |
| 1.0-5.5 | Rewind; Cluck's flight; the tap; the egg spread; the tower topples | TAP IN THE AIR = POWER | Cluck: "Tap in the air... and CHAOS!" |
| 5.5-6.5 | Robots in a heap | (none) | Robot (Harvester voice): "...THAT. WAS. RUDE." |
| 6.5-8.0 | End card | FREE on iPhone and Android | (none) |

---

### C06 · "Rate this fail 1-10" (10 s) · comment bait

**Search title:** Worst cannon shot ever? 😂 Rate it 1-10

| Time | Picture | On screen | Voice |
|---|---|---|---|
| 0.0-1.0 | Percy already bouncing off the wrong side of a tower | **Rate this fail 1-10 👇** | Percy: "Boing... boing... uh oh." |
| 1.0-6.0 | The full shot in real time: it bounces off, rolls away, the tower doesn't move; one robot waves | (none) | Gerald (muttering): "Left. LEFT. My other left." |
| 6.0-8.5 | Retry: one clean hit, the tower falls | 2nd try 👀 | Percy: "Nailed it. Totally meant that." |
| 8.5-10.0 | End card | FREE on iPhone and Android | (none) |

---

### C07 · "The boss drops in" (12 s) · boss reveal

**Search title:** The robot boss arrives by mothership 🛸 Can you topple it?

| Time | Picture | On screen | Voice |
|---|---|---|---|
| 0.0-1.5 | The mothership already overhead, the boss leaping out | **BOSS LEVEL** | Overlord: "Build HIGHER." |
| 1.5-4.5 | The boss lands on its keep (dust, shake); the ship flies off | Can you topple it? | Bessie: "Every keep has a boss." |
| 4.5-9.5 | Two shots: the first rocks the keep, the second brings it down under the boss | (none) | Bessie: "Bring the tower down under them." |
| 9.5-10.5 | The boss tumbles; World Unlocked flash | WORLD CLEARED | Cluck: "Next world, please!" |
| 10.5-12.0 | End card | FREE on iPhone and Android | (none) |

---

### C08 · "Two fortresses, one level" (10 s) · the camera pan

**Search title:** Clear one fortress... then the camera pans 😳 Farm Fury Cannonfire

| Time | Picture | On screen | Voice |
|---|---|---|---|
| 0.0-1.0 | The last robot of stage 1 tumbling | **You think you're done...** | Cluck: "Done! We're done!" |
| 1.0-4.0 | "STAGE CLEARED!" then the world's pan wipe (hurricane leaves in World 1) sweeping to a second, taller fortress | ...THERE'S MORE | Cluck: "There's MORE?!" |
| 4.0-8.5 | One shot at stage 2; the "ONE SHOT! ADDING A FARM FURY" banner | One shot = a bonus animal | Bessie: "One launch, one fortress... and a friend joins in." |
| 8.5-10.0 | End card | FREE on iPhone and Android | (none) |

---

### C09 · "9 worlds in 9 seconds" (11 s)

**Search title:** 9 worlds in 9 seconds 🌍 Which would you play first?

| Time | Picture | On screen | Voice |
|---|---|---|---|
| 0.0-1.0 | World 6 (the Mothership) mid-collapse, stars and asteroids | **9 worlds. Which first?** | Cluck: "Nine worlds!" |
| 1.0-9.0 | 0.9 s each, each one a topple: Meadow Ruins, Frozen Tundra, Watermill Village, Sky Islands, Sunken City, Robot Mothership, Dustbowl Canyon, Harvest Fairground, Crop Factory | the world name, with a number 1-9 | Cluck: "Snow! Water! Sky! Under the SEA! Space! Canyons, fairgrounds, FACTORIES!" |
| 9.0-9.5 | Freeze on a world map | Comment a number 👇 | (none) |
| 9.5-11.0 | End card | FREE on iPhone and Android | (none) |

---

### C10 · Satisfying topple (7 s) · Instagram first, music only

No voice-over. Three of the cleanest, slowest collapses back to back, the sound of wood and stone falling, a trending
audio picked in Instagram. On screen at 0.0 s: **"wait for it..."**; last 1.5 s: the end card. Also posted to TikTok
as a "no talking" version in week 3 if the voiced shorts plateau.

---

### C11 · "Two horseshoes. Two ringers." (9 s) · Horace (his posts did 132-146)

**Search title:** Horse throws horseshoes at robots 🐴 Free farm game

| Time | Picture | On screen | Voice |
|---|---|---|---|
| 0.0-1.0 | A horseshoe ricocheting through a tower, robots spinning | **Ringer! 🐴** | Horace: "Ringer!" |
| 1.0-6.5 | Horace's flight; the tap; two horseshoes ricochet through three pieces each; the tower goes | (none) | Horace: "Two horseshoes. Two ringers." |
| 6.5-7.5 | The robots in a heap | (none) | Bessie: "Show-off." |
| 7.5-9.0 | End card | FREE on iPhone and Android | (none) |

---

### C12 · "Robots rate the cannon" (14 s) · robot review, funniest line first

**Search title:** The robots reviewed our cannon game ⭐ (they're not happy)

| Time | Picture | On screen | Voice |
|---|---|---|---|
| 0.0-2.0 | A robot face card, stamped "★☆☆☆☆", dazed, a bale on its head | **The robots left a review** | Drifter: "One star. I was ON the tower." |
| 2.0-6.5 | The shot that toppled it, replayed | (none) | Drifter: "I had a lovely view. Then a COW arrived." |
| 6.5-10.5 | The Overlord card: "★☆☆☆☆" | (none) | Overlord: "Walls were supposed to work. Build... HIGHER." |
| 10.5-12.5 | Cluck card: "★★★★★" | (none) | Cluck: "Five stars. Would launch again." |
| 12.5-14.0 | End card | FREE on iPhone and Android | (none) |

---

### C13 · Store and ad cut (15 s and 30 s)

Used as the **App Store app preview**, the **Google Play promo video**, Meta boosts and the press kit. No questions
here: it's a pitch. 15 s version = beats 1-4 + end card; 30 s version = all beats.

| Time (30 s) | Picture | On screen | Voice |
|---|---|---|---|
| 0.0-2.0 | A tower already falling | **Pull. Aim. TOPPLE.** | Cluck: "Load the cannon!" |
| 2.0-6.0 | The aim drag and a slow-motion flight | (none) | Bessie: "Pull back to aim. Further back, further it flies." |
| 6.0-10.0 | Three abilities in a row (eggs, slam, horseshoes) | 8 animals, 8 powers | Cluck: "Tap in the air... and CHAOS!" |
| 10.0-15.0 | The stage pan, the second fortress, one shot | 2 fortresses every level | Bessie: "One good hit. Gravity does the rest." |
| 15.0-21.0 | Worlds montage (snow, river, sky, sea, space) | 9 worlds · 160 levels | Cluck: "Snow! Water! Sky! Under the SEA! Space!" |
| 21.0-26.0 | The boss drop-in and its fall | A boss in every world | Overlord: "Build HIGHER." / Cluck: "Nope!" |
| 26.0-30.0 | End card | **FREE on iPhone and Android** | Bessie: "Farm Fury Cannonfire. Load her up." |

Apple's app preview rules: use only footage captured from the app itself (no Kling scenes), and keep it 15-30 s. The
Kling story clips can go in the Play video and the ads.

---

### C14 · The changeover (12 s) · relaunch day, pinned everywhere

**Search title:** The robots stopped running... and built WALLS 🧱 Farm Fury Cannonfire
**Caption:** Chapter 3 starts now. Free on iPhone and Android.

| Time | Picture | On screen | Voice |
|---|---|---|---|
| 0.0-1.5 | A huge robot-built wall, the animals tiny in front of it; a cannon boom off screen | **The robots built WALLS.** | Overlord: "No more running." |
| 1.5-3.5 | Cluck charges at the wall, bounces off | (none) | Cluck: "Okay, team, full speed, straight thro—" / "...oh." |
| 3.5-6.5 | Bessie looks up at the wall, then at the cannon | (none) | Bessie: "If we can't go through it..." / Cluck: "...we go OVER it!" |
| 6.5-10.5 | The first launch; the tower topples | FARM FURY CANNONFIRE | Bessie: "One good hit. Gravity does the rest." |
| 10.5-12.0 | End card | FREE on iPhone and Android | (none) |

---

### C15 · Chapter 3 story parts (3 x 20-25 s)

The planned Eps 14-17 are cut into short parts instead of full episodes. Each part opens on its most dramatic frame
and ends on "Part 2 tomorrow" or the end card. Lines are the existing Chapter 3 lines (section 6).

| Part | Opens on | Lines in order | Ends on |
|---|---|---|---|
| **C15a "The Wall"** (22 s) | The wall towering over the farm | Overlord 13.10, Cluck 14.1, 14.2, Percy 14.3, Bessie 14.4, Overlord 14.5, Bessie 14.6, Cluck 14.6 | "Part 2 tomorrow 👇" |
| **C15b "The Cannon"** (22 s) | The cannon firing for the first time | Gerald 15.1, Billy 15.2, Bessie 15.3, Woolly 15.3, Bessie 15.4, Cluck 15.5, Bessie 15.6 | "Part 3 tomorrow 👇" |
| **C15c "The Keep"** (25 s) | The boss on its keep | Bessie 16.1, 16.2, Percy 16.3, Ducky 16.4, Cluck 16.5, Bessie 17.1, Horace 17.3, Bessie 17.2, Overlord 17.4, Cluck 17.5, Bessie 17.6, Cluck 17.6 | End card |

---

## 6. ElevenLabs recording sheet

Generate each line with the character's **saved** voice (Text to Speech, or speech-to-speech from your own read when
the timing matters). Make 2-3 takes, keep the best. Settings that suited the earlier episodes: stability 35-50% for
the animals (more expressive), 70%+ for the Overlord and the Harvester (flat). Robot effects (pitch, ring, echo) are
added afterwards with ffmpeg as before. Delivery notes in *italics* are how to say it, not what to say; if your model
supports audio tags (Eleven v3), the bracketed tag can go in front of the line, otherwise leave it out.

### Cluck (saved voice "Cluck")

| File | Line | Delivery |
|---|---|---|
| cf_c01_1 | "ONE shot. WHOLE tower!" | *[excited] Proud, punchy, two hits* |
| cf_c01_4 | "Did you SEE that?!" | *[excited] Breathless* |
| cf_c02_3 | "Who are you picking?" | *[curious] Bright question to camera* |
| cf_c03_1 | "Okay. Okay okay okay. Last one." | *[whispers] Nervous, fast* |
| cf_c03_4 | "YES! YES! THREE STARS!" | *[shouts] Explosive relief* |
| cf_c03b_4 | "...it's fine. Everything's fine." | *Small, unconvincing* |
| cf_c04_3 | "She's been waiting ALL year for that." | *Cheeky aside* |
| cf_c05_1 | "EGGS AWAY!" | *[shouts] Battle cry* |
| cf_c05_2 | "Tap in the air... and CHAOS!" | *(= Chapter 3 line 15.5; reuse if already recorded)* |
| cf_c07_4 | "Next world, please!" | *Cheerful, already moving on* |
| cf_c08_1 | "Done! We're done!" | *Celebrating too early* |
| cf_c08_2 | "There's MORE?!" | *(= 16.5) Outraged squawk* |
| cf_c09_1 | "Nine worlds!" | *Announcer* |
| cf_c09_2 | "Snow! Water! Sky! Under the SEA! Space! Canyons, fairgrounds, FACTORIES!" | *Rapid-fire, rising, one breath if possible* |
| cf_c12_4 | "Five stars. Would launch again." | *Smug reviewer* |
| cf_c13_1 | "Load the cannon!" | *Heroic shout* |
| cf_c13_6 | "Nope!" | *Instant, cheerful* |
| cf_c14_2 | "Okay, team, full speed, straight thro—" / "...oh." | *(= 14.1 + 14.2)* |
| cf_c14_3 | "...we go OVER it!" | *(= 14.6)* |

### Bessie (saved voice "Bessie")

| File | Line | Delivery |
|---|---|---|
| cf_c01_2 | "Pull back. Aim low." | *Calm coach* |
| cf_c01_3 | "One good hit. Gravity does the rest." | *(= 15.6) Dry, satisfied* |
| cf_c02_1 | "Eight animals. One cannon." | *Low, measured, a trailer voice* |
| cf_c03_2 | "Steady, Clucky." | *(catchphrase) Quiet* |
| cf_c04_1 | "Stone?" | *Raised eyebrow* |
| cf_c04_2 | "That's mine." | *(close to 16.2) Confident* |
| cf_c07_2 | "Every keep has a boss." | *(from 17.1) Serious* |
| cf_c07_3 | "Bring the tower down under them." | *(from 17.2)* |
| cf_c08_3 | "One launch, one fortress... and a friend joins in." | *(= 16.6) Warm* |
| cf_c11_3 | "Show-off." | *Deadpan, one beat* |
| cf_c13_2 | "Pull back to aim. Further back, further it flies." | *(= 15.4)* |
| cf_c13_7 | "Farm Fury Cannonfire. Load her up." | *Warm sign-off, a small smile* |
| cf_c14_3a | "If we can't go through it..." | *(= 14.6)* |

### Percy (saved voice "Percy")

| File | Line | Delivery |
|---|---|---|
| cf_c06_1 | "Boing... boing... uh oh." | *Gleeful, then slow realisation* |
| cf_c06_3 | "Nailed it. Totally meant that." | *Over-confident* |

### Gerald (saved voice "Gerald")

| File | Line | Delivery |
|---|---|---|
| cf_c06_2 | "Left. LEFT. My other left." | *(= 15.1) Muttering, then snapping* |

### Horace (saved voice "Horace")

| File | Line | Delivery |
|---|---|---|
| cf_c11_1 | "Ringer!" | *A noble flourish* |
| cf_c11_2 | "Two horseshoes. Two ringers." | *(= 17.3) Savouring it, composed* |

### The Overlord (the voice made for Ep 10)

| File | Line | Delivery |
|---|---|---|
| cf_c07_1 | "Build HIGHER." | *(= 17.4) Slow, the second word swelling* |
| cf_c12_3 | "Walls were supposed to work. Build... HIGHER." | *Cold irritation, long pause* |
| cf_c14_1 | "No more running." | *(from 14.5) Quiet purr* |

### Robots (saved voices "Harvester" and "Drifter")

| File | Voice | Line | Delivery |
|---|---|---|---|
| cf_c05_3 | Harvester | "...THAT. WAS. RUDE." | *Flat, three slow beats* |
| cf_c12_1 | Drifter | "One star. I was ON the tower." | *Wobbly, offended* |
| cf_c12_2 | Drifter | "I had a lovely view. Then a COW arrived." | *Nervous, voice cracking on COW* |

### Chapter 3 lines (for C15 and reused above)

Already written in `FarmFury_Arcade/Tools/storyline/FarmFury_Voice_Script.md`, section "Chapter 3: Cannonfire" (28
lines: Cluck 7, Bessie 11, Percy 2, Woolly 1, Ducky 1, Horace 1, Gerald 1, Billy 1, Overlord 3). Record them in the
same session; several shorts above reuse them (noted with "=").

**Total new lines for January:** Cluck 19, Bessie 13, Percy 2, Gerald 1, Horace 2, Overlord 3, robots 3 = **43**,
of which 12 are Chapter 3 lines you'd record anyway. About 31 genuinely new, plus the 28 Chapter 3 lines.

---

### Generated 2026-12-15 (Eleven v4, two takes each, about 2,500 credits)

All 54 lines (the January lines + the Chapter 3 lines) are in
`FarmFury_Technical/FarmFury_Artwork/Video/Eleven_Audio` as `<stem>_a.mp3` / `<stem>_b.mp3`; pick the better take.
Stems are the file names above, except where a short reuses a Chapter 3 line: those are named by the Chapter 3 clip
(`bessie_15.4`, `bessie_16.6`, `bessie_17.1`, `bessie_17.2`, `cluck_15.5`, `cluck_16.5`, `cluck_14.1-14.2`,
`cluck_14.6`, ...). Bessie's "Stone? That's mine." is one file, `cf_c04_1-2`. Robot lines are
`robot_<name>_<clip>.mp3` (+ `_b`), processed by `FarmFury_Arcade/Tools/storyline/robot_fx.py` into
`Video/Robot_Voices/*.wav`.

- **Overlord:** the saved "Robot_Overlord" voice from Ep 10 was deleted from the ElevenLabs account, so these four
  use the stock voice "Brian" (through the Overlord robot effect). It won't match Ep 10 exactly; redo them if the
  voice turns up. `Robot_Voices/robot_overlord_13.10.wav` was overwritten with the Brian version (Ep 13 is already
  rendered; its source `Eleven_Audio/robot_overlord_13.10.wav` is untouched).
- **Harvester:** stock voice "Harry" (no saved Harvester voice exists). **Drifter:** the saved "Drifter Robot" voice.
- Not listened to yet.

## 7. Tracking: so we can see which posts bring installs

Without this we're guessing again in February.

- **App Store campaign links** (App Store Connect > Analytics > Acquisition > Campaigns): one per platform, e.g.
  `https://apps.apple.com/app/apple-store/id6834522614?pt=<provider id>&ct=tiktok_jan&mt=8`, and `ct=` values
  `facebook_jan`, `instagram_jan`, `youtube_jan`, `reddit_jan`, `press_jan`, `webdemo`.
- **Google Play referrer links**: `https://play.google.com/store/apps/details?id=com.farmfury.cannonfire&referrer=utm_source%3Dtiktok%26utm_campaign%3Djan`
  (and `facebook`, `instagram`, `youtube`, ...). Play Console > Statistics > User acquisition shows them.
- **One link in each bio** that sends iPhones to the App Store and Android phones to Play: a small page on
  farmfurygames.com (e.g. `/get/cannonfire?src=tiktok`) that picks the store from the device. One tap instead of
  "bio -> website -> find the game -> store" (each extra step loses about half the people).
- **Pinned comment** on every post: "Free: [link]" (TikTok and YouTube allow links in pinned comments only where the
  account is eligible; otherwise "link in bio").

---

## 8. Conversion fixes: turning a curious viewer into an install

Most of the gain is here. A great short that lands on a weak store page still loses the install.

| Fix | Why | Where |
|---|---|---|
| **Screenshot 1 = a tower mid-collapse** with "Pull. Aim. TOPPLE." and "FREE" | Search users decide on the first screenshot; ours should match the shorts they just saw | App Store Connect + Play Console |
| **App preview video = C13 (15-30 s)** | Store videos autoplay muted; open on the payoff, captions on | Both stores |
| **Subtitle / short description built on search terms**: "Farm animal cannon physics game" | People search what it is, not the brand | Both stores |
| **Ask for ratings in the game** (Apple's and Google's in-app review prompt after the 3rd level cleared with 3 stars, at most once a month) | No ratings means lower ranking, no Play Indie Corner (needs 3.8+), and less trust | Game code: next update (1.0.3) |
| **The web demo's end screen links to the stores** with the `webdemo` campaign link | Poki and our own site send players who already like it | Web build |
| **Localised store listings: de, fr, es, it, nl, en-GB** (title, subtitle, keywords, screenshot captions) | Europeans search in their own language; the game itself can stay English | Both stores, week of 5 Jan |
| **Same end card text everywhere: "FREE on iPhone and Android"** | "Free" is the word that converts for parents | All shorts |

---

## 9. Paid seeding (needs your go-ahead before any money is spent)

Organic posting from South Africa keeps seeding South Africa. A small paid push to the right country teaches the
platforms who the audience is.

| What | When | Budget (suggested) | Targeting |
|---|---|---|---|
| **Apple Search Ads** (Advanced) | from 19 Jan | $10-15/day | US + UK; keywords "cannon game", "farm game", "angry birds", "physics game", "tower game" |
| **Meta boost** of the best short (by average watch, not views) | from 19 Jan | $5-10/day | US + UK + Ireland, adults 25-44 (parents), Reels placement |
| **TikTok Promote** of the best TikTok test | from 19 Jan, optional | $5/day | US, adults 25-44 |
| Google Ads App campaign | February, if Apple Search Ads converts | 50x the target cost per install | US + UK + EU in one campaign |

Rules: adults only, never target under-18s; boost only a short that already beat the bar below organically; stop
any ad whose cost per install is over $3 after 5 days.

---

## 10. The bar: how we judge each short after 48 hours

| Measure | Keep the format | Fix the hook | Drop it |
|---|---|---|---|
| Average watch time (TikTok / Reels) | 6 s or more | 3.5-6 s | under 3.5 s |
| Watched to the end | 15% or more | 5-15% | under 5% |
| Held past 3 s (YouTube "stayed to watch") | 50% or more | 35-50% | under 35% |
| Comments per 1,000 views | 5 or more | 1-5 | under 1 |

And the only number that decides the budget: **installs by country and by campaign link**, checked every Monday in
App Store Connect and Play Console. Target for January: the first 100 installs from the US, UK and Europe.

---

## 11. Checklist

- [ ] 23 Dec - 4 Jan: record section 6 (43 lines + Chapter 3's 28) in ElevenLabs
- [ ] Record gameplay: World 1 towers, each ability, slow-mo last shots, the stage pan, the boss drop-in, all 9 worlds
- [ ] Edit C01-C06, C11 first (TikTok test order), then the rest
- [ ] Make the end card and 6 covers
- [ ] 27 Dec: TikTok tests start (one a day, 01:00 SAST)
- [ ] 5-11 Jan: store screenshots + preview video (C13); localised listings; campaign links; the `/get/cannonfire` link
- [ ] 12 Jan: relaunch with C14, pinned on all four
- [ ] 19 Jan: paid seeding (after your go-ahead)
- [ ] 31 Jan: r/iOSGaming Developer Saturday post; press kit to Pocket Gamer, TouchArcade, Gamezebo
- [ ] 2 Feb: installs by country review; February plan
- [ ] Next game update: in-app review prompt
