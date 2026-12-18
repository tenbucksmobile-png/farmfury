"""The January 2027 Cannonfire shorts, transcribed from docs/marketing/Cannonfire_January_2027_Plan.md section 5.

shots : what the picture is (id -> a recording in shots.json; note -> what to capture), in order, with durations.
texts : on-screen text (kind "hook" = big yellow, top third; "caption" = white, lower-middle), t = [start, end] s.
voice : file stem (see cf_shorts.voice_file), planned start time, caption = the words exactly as spoken.
sfx   : extra sound effects from unity/Assets/Audio (the recordings bring the game's own sound).

The end card (1.5 s) is added after the shots by cf_shorts.py; it is not listed here.
Lines reused from Chapter 3 are captioned with the words actually recorded (e.g. Bessie 17.1 is the full
"Every land has a keep. Every keep has a boss.").
C10 is music only: the trending audio is added in Instagram, so the render carries only the game's own sound.
C15a-c are story parts: their STORY shots need Kling scenes (Chapter 3); C15a/b end on a "next part" card.
"""

END = "end card"

SHORTS = [
    {
        "id": "C01", "slug": "one_shot_whole_tower",
        "shots": [
            {"id": "c01_tower_falls", "dur": 1.5, "note": "A tall wonky World 1 tower ALREADY tipping, robots sliding off"},
            {"id": "c01_aim", "dur": 1.5, "note": "The cannon, Cluck loaded, the aim drag back"},
            {"id": "c01_flight_hit", "dur": 3.5, "note": "Slow-mo flight, Cluck hits the base post, tower leans slowly then fast"},
            {"id": "c01_cleared", "dur": 1.0, "note": "Last robot topples, STAGE CLEARED! banner"},
        ],
        "texts": [
            {"text": "Could you do it in ONE?", "t": [0.0, 1.5]},
            {"text": "3 seconds earlier...", "t": [1.5, 3.0], "kind": "caption_top"},
            {"text": "ONE SHOT!", "t": [6.5, 7.5]},
        ],
        "voice": [
            {"file": "cf_c01_1", "at": 0.0, "caption": "ONE shot. WHOLE tower!"},
            {"file": "cf_c01_2", "at": 1.6, "caption": "Pull back. Aim low."},
            {"file": "cf_c01_3", "at": 3.3, "caption": "One good hit. Gravity does the rest."},
            {"file": "cf_c01_4", "at": 6.5, "caption": "Did you SEE that?!"},
        ],
        "sfx": [{"file": "Haybail_Exploding.mp3", "at": 0.0, "volume": 0.6}],
    },
    {
        "id": "C02", "slug": "which_animal",
        "shots": [
            {"id": "c02_carousel", "dur": 1.0, "note": "Character Select carousel spinning fast, all 8 animals"},
            {"id": "c02_cluck", "dur": 0.7, "note": "Cluck's eggs hitting a tower"},
            {"id": "c02_bessie", "dur": 0.7, "note": "Bessie's ground slam"},
            {"id": "c02_percy", "dur": 0.7, "note": "Percy's bounce roll"},
            {"id": "c02_woolly", "dur": 0.7, "note": "Woolly's wool balls"},
            {"id": "c02_ducky", "dur": 0.7, "note": "Ducky's water swirls"},
            {"id": "c02_horace", "dur": 0.7, "note": "Horace's horseshoes"},
            {"id": "c02_gerald", "dur": 0.7, "note": "Gerald's feather bombs"},
            {"id": "c02_billy", "dur": 0.6, "note": "Billy's mud throw"},
            {"id": "c02_question", "dur": 1.0, "note": "Carousel stops on a '?' card"},
        ],
        "texts": [
            {"text": "Which one would you LAUNCH?", "t": [0.0, 1.0]},
            {"text": "CLUCK", "t": [1.0, 1.7]}, {"text": "BESSIE", "t": [1.7, 2.4]},
            {"text": "PERCY", "t": [2.4, 3.1]}, {"text": "WOOLLY", "t": [3.1, 3.8]},
            {"text": "DUCKY", "t": [3.8, 4.5]}, {"text": "HORACE", "t": [4.5, 5.2]},
            {"text": "GERALD", "t": [5.2, 5.9]}, {"text": "BILLY", "t": [5.9, 6.5]},
            {"text": "Comment your pick", "t": [6.5, 7.5]},
        ],
        "voice": [
            {"file": "cf_c02_1", "at": 0.0, "caption": "Eight animals. One cannon."},
            {"file": "cf_c02_3", "at": 6.5, "caption": "Who are you picking?"},
        ],
        "sfx": [{"file": "CannonShot.mp3", "at": 0.0, "volume": 0.5}],
    },
    {
        "id": "C03", "slug": "last_animal_last_robot",
        "shots": [
            {"id": "c03_hud", "dur": 1.5, "note": "Close on the HUD: one animal left, one robot on top of a tall tower"},
            {"id": "c03_aim", "dur": 1.5, "note": "The aim drag, the dotted arc wobbling"},
            {"id": "c03_flight", "dur": 5.0, "note": "Fire, long slow-mo flight, the hit, the tower sways... holds... then falls"},
            {"id": "c03_stars", "dur": 2.5, "note": "The robot tumbles off, 3 stars fill one by one"},
        ],
        "texts": [
            {"text": "1 animal. 1 robot.", "t": [0.0, 1.5]},
            {"text": "Would YOU make it?", "t": [1.5, 3.0]},
        ],
        "voice": [
            {"file": "cf_c03_1", "at": 0.0, "caption": "Okay. Okay okay okay. Last one."},
            {"file": "cf_c03_2", "at": 1.6, "caption": "Steady, Clucky."},
            {"file": "cf_c03_4", "at": 8.0, "caption": "YES! YES! THREE STARS!"},
        ],
    },
    {
        "id": "C04", "slug": "stone_thats_mine",
        "shots": [
            {"id": "c04_slam", "dur": 1.0, "note": "Bessie mid-slam, the shockwave ring already rippling"},
            {"id": "c04_fortress", "dur": 1.5, "note": "Wide: a stone fortress, Bessie loaded"},
            {"id": "c04_shot", "dur": 4.0, "note": "The shot, the slam, stone shoved outward, robots tumble"},
        ],
        "texts": [
            {"text": "Stone walls?", "t": [0.0, 1.0]},
            {"text": "GROUND SLAM", "t": [2.5, 4.5]},
        ],
        "voice": [
            {"file": "cf_c04_1-2", "at": 0.0, "caption": "Stone? That's mine."},
            {"file": "cf_c04_3", "at": 3.0, "caption": "She's been waiting ALL year for that."},
        ],
    },
    {
        "id": "C05", "slug": "eggs_away",
        "shots": [
            {"id": "c05_eggs", "dur": 1.0, "note": "Eggs already raining onto a tower, robots wobbling"},
            {"id": "c05_flight", "dur": 4.5, "note": "Cluck's flight, the tap, the egg spread, the tower topples"},
            {"id": "c05_heap", "dur": 1.0, "note": "Robots in a heap"},
        ],
        "texts": [
            {"text": "Tap mid-air for...", "t": [0.0, 1.0]},
            {"text": "TAP IN THE AIR = POWER", "t": [1.2, 4.0]},
        ],
        "voice": [
            {"file": "cf_c05_1", "at": 0.0, "caption": "EGGS AWAY!"},
            {"file": "cluck_15.5", "at": 1.5, "caption": "Tap in the air... and CHAOS!"},
            {"file": "robot_harvester_cf_c05_3", "at": 5.5, "caption": "...THAT. WAS. RUDE."},
        ],
    },
    {
        "id": "C06", "slug": "rate_this_fail",
        "shots": [
            {"id": "c06_bounce", "dur": 1.0, "note": "Percy already bouncing off the wrong side of a tower"},
            {"id": "c06_miss", "dur": 5.0, "note": "The full shot: bounces off, rolls away, tower doesn't move, a robot waves"},
            {"id": "c06_retry", "dur": 2.5, "note": "Retry: one clean hit, the tower falls"},
        ],
        "texts": [
            {"text": "Rate this fail 1-10", "t": [0.0, 1.5]},
            {"text": "2nd try", "t": [6.0, 7.5]},
        ],
        "voice": [
            {"file": "cf_c06_1", "at": 0.0, "caption": "Boing... boing... uh oh."},
            {"file": "gerald_15.1", "at": 2.5, "caption": "Left. LEFT. My other left."},
            {"file": "cf_c06_3", "at": 6.5, "caption": "Nailed it. Totally meant that."},
        ],
    },
    {
        "id": "C07", "slug": "boss_drops_in",
        "shots": [
            {"id": "c07_mothership", "dur": 1.5, "note": "Boss level: the mothership overhead, the boss leaping out"},
            {"id": "c07_landing", "dur": 3.0, "note": "The boss lands on its keep (dust, shake), the ship flies off"},
            {"id": "c07_two_shots", "dur": 5.0, "note": "Two shots: the first rocks the keep, the second brings it down under the boss"},
            {"id": "c07_cleared", "dur": 1.0, "note": "The boss tumbles, World Unlocked flash"},
        ],
        "texts": [
            {"text": "BOSS LEVEL", "t": [0.0, 1.5]},
            {"text": "Can you topple it?", "t": [1.5, 4.5]},
            {"text": "WORLD CLEARED", "t": [9.5, 10.5]},
        ],
        "voice": [
            {"file": "robot_overlord_17.4", "at": 0.0, "caption": "Build HIGHER."},
            {"file": "bessie_17.1", "at": 1.6, "caption": "Every land has a keep. Every keep has a boss."},
            {"file": "bessie_17.2", "at": 5.0, "caption": "Bosses don't fall easy. Bring the tower down under them."},
            {"file": "cf_c07_4", "at": 9.5, "caption": "Next world, please!"},
        ],
    },
    {
        "id": "C08", "slug": "two_fortresses",
        "shots": [
            {"id": "c08_last_robot", "dur": 1.0, "note": "The last robot of stage 1 tumbling"},
            {"id": "c08_pan", "dur": 3.0, "note": "STAGE CLEARED! then the hurricane pan wipe to a second, taller fortress (fit)"},
            {"id": "c08_one_shot", "dur": 4.5, "note": "One shot at stage 2, the ONE SHOT! ADDING A FARM FURY banner"},
        ],
        "texts": [
            {"text": "You think you're done...", "t": [0.0, 1.0]},
            {"text": "...THERE'S MORE", "t": [1.2, 4.0]},
            {"text": "One shot = a bonus animal", "t": [4.0, 8.5], "kind": "caption_top"},
        ],
        "voice": [
            {"file": "cf_c08_1", "at": 0.0, "caption": "Done! We're done!"},
            {"file": "cluck_16.5", "at": 1.5, "caption": "There's MORE?!"},
            {"file": "bessie_16.6", "at": 4.5, "caption": "One launch, one fortress... and a friend joins in."},
        ],
        "sfx": [{"file": "Swoosh_panning.mp3", "at": 0.6, "volume": 0.7}],
    },
    {
        "id": "C09", "slug": "nine_worlds",
        "shots": [
            {"id": "c09_mothership", "dur": 1.0, "note": "World 6 Mothership mid-collapse, stars and asteroids"},
            {"id": "c09_w1", "dur": 0.9, "note": "Meadow Ruins topple"},
            {"id": "c09_w2", "dur": 0.9, "note": "Frozen Tundra topple"},
            {"id": "c09_w3", "dur": 0.9, "note": "Watermill Village topple"},
            {"id": "c09_w4", "dur": 0.9, "note": "Sky Islands topple"},
            {"id": "c09_w5", "dur": 0.9, "note": "Sunken City topple"},
            {"id": "c09_w6", "dur": 0.9, "note": "Robot Mothership topple"},
            {"id": "c09_w7", "dur": 0.9, "note": "Dustbowl Canyon topple"},
            {"id": "c09_w8", "dur": 0.9, "note": "Harvest Fairground topple"},
            {"id": "c09_w9", "dur": 0.8, "note": "Crop Factory topple"},
            {"id": "c09_map", "dur": 0.5, "note": "Freeze on World Select"},
        ],
        "texts": [
            {"text": "9 worlds. Which first?", "t": [0.0, 1.0]},
            {"text": "1 Meadow Ruins", "t": [1.0, 1.9], "kind": "caption_top"},
            {"text": "2 Frozen Tundra", "t": [1.9, 2.8], "kind": "caption_top"},
            {"text": "3 Watermill Village", "t": [2.8, 3.7], "kind": "caption_top"},
            {"text": "4 Sky Islands", "t": [3.7, 4.6], "kind": "caption_top"},
            {"text": "5 Sunken City", "t": [4.6, 5.5], "kind": "caption_top"},
            {"text": "6 Robot Mothership", "t": [5.5, 6.4], "kind": "caption_top"},
            {"text": "7 Dustbowl Canyon", "t": [6.4, 7.3], "kind": "caption_top"},
            {"text": "8 Harvest Fairground", "t": [7.3, 8.2], "kind": "caption_top"},
            {"text": "9 Crop Factory", "t": [8.2, 9.0], "kind": "caption_top"},
            {"text": "Comment a number", "t": [9.0, 9.5]},
        ],
        "voice": [
            {"file": "cf_c09_1", "at": 0.0, "caption": "Nine worlds!"},
            {"file": "cf_c09_2", "at": 1.2, "spans": True,
             "caption": "Snow! Water! Sky! Under the SEA! Space! Canyons, fairgrounds, FACTORIES!"},
        ],
    },
    {
        "id": "C11", "slug": "two_ringers",
        "shots": [
            {"id": "c11_ricochet", "dur": 1.0, "note": "A horseshoe ricocheting through a tower, robots spinning"},
            {"id": "c11_flight", "dur": 5.5, "note": "Horace's flight, the tap, two horseshoes through three pieces each"},
            {"id": "c11_heap", "dur": 1.0, "note": "The robots in a heap"},
        ],
        "texts": [{"text": "Ringer!", "t": [0.0, 1.0]}],
        "voice": [
            {"file": "cf_c11_1", "at": 0.0, "caption": "Ringer!"},
            {"file": "horace_17.3", "at": 1.5, "caption": "Two horseshoes. Two ringers."},
            {"file": "cf_c11_3", "at": 6.5, "caption": "Show-off."},
        ],
    },
    {
        "id": "C12", "slug": "robots_review",
        "shots": [
            {"id": "c12_drifter_card", "dur": 2.0, "note": "A dazed robot face card stamped 1 star, a bale on its head"},
            {"id": "c12_replay", "dur": 4.5, "note": "The shot that toppled it, replayed"},
            {"id": "c12_overlord_card", "dur": 4.0, "note": "The Overlord card: 1 star"},
            {"id": "c12_cluck_card", "dur": 2.0, "note": "Cluck card: 5 stars"},
        ],
        "texts": [
            {"text": "The robots left a review", "t": [0.0, 2.0]},
            {"text": "1/5", "t": [6.5, 10.5]},
            {"text": "5/5", "t": [10.5, 12.5]},
        ],
        "voice": [
            {"file": "robot_drifter_cf_c12_1", "at": 0.0, "caption": "One star. I was ON the tower."},
            {"file": "robot_drifter_cf_c12_2", "at": 2.2, "caption": "I had a lovely view. Then a COW arrived."},
            {"file": "robot_overlord_cf_c12_3", "at": 6.5, "caption": "Walls were supposed to work. Build... HIGHER."},
            {"file": "cf_c12_4", "at": 10.6, "caption": "Five stars. Would launch again."},
        ],
    },
    {
        "id": "C13", "slug": "store_preview_30s",
        "shots": [
            {"id": "c13_falling", "dur": 2.0, "note": "A tower already falling"},
            {"id": "c13_aim_flight", "dur": 4.0, "note": "The aim drag and a slow-mo flight"},
            {"id": "c13_abilities", "dur": 4.0, "note": "Three abilities in a row: eggs, slam, horseshoes"},
            {"id": "c13_pan", "dur": 4.0, "note": "The stage pan, the second fortress, one shot (fit)"},
            {"id": "c13_worlds", "dur": 5.0, "note": "Worlds montage: snow, river, sky, sea, space"},
            {"id": "c13_boss", "dur": 3.5, "note": "The boss drop-in and its fall"},
            {"id": "c13_signoff", "dur": 2.5, "note": "The cannon firing at a full tower, wide (the title moment)"},
        ],
        # Must stay <= 30 s with the end card (Apple's app preview limit).
        "texts": [
            {"text": "Pull. Aim. TOPPLE.", "t": [0.0, 2.0]},
            {"text": "8 animals, 8 powers", "t": [6.0, 10.0], "kind": "caption_top"},
            {"text": "2 fortresses every level", "t": [10.0, 14.0], "kind": "caption_top"},
            {"text": "9 worlds - 160 levels", "t": [14.0, 19.0], "kind": "caption_top"},
            {"text": "A boss in every world", "t": [19.0, 22.5], "kind": "caption_top"},
        ],
        "voice": [
            {"file": "cf_c13_1", "at": 0.0, "caption": "Load the cannon!"},
            {"file": "bessie_15.4", "at": 2.0, "caption": "Pull back to aim. Further back, further it flies."},
            {"file": "cluck_15.5", "at": 6.3, "caption": "Tap in the air... and CHAOS!"},
            {"file": "cf_c01_3", "at": 10.3, "caption": "One good hit. Gravity does the rest."},
            {"file": "cf_c09_2", "at": 14.1,
             "caption": "Snow! Water! Sky! Under the SEA! Space! Canyons, fairgrounds, FACTORIES!"},
            {"file": "robot_overlord_17.4", "at": 19.1, "caption": "Build HIGHER."},
            {"file": "cf_c13_6", "at": 20.8, "caption": "Nope!"},
            {"file": "cf_c13_7", "at": 22.6, "caption": "Farm Fury Cannonfire. Load her up."},
        ],
    },
    {
        "id": "C14", "slug": "the_changeover",
        "shots": [
            {"id": "c14_wall", "dur": 1.5, "note": "STORY: a huge robot-built wall, the animals tiny in front (Kling)"},
            {"id": "c14_bounce", "dur": 2.0, "note": "STORY: Cluck charges at the wall, bounces off (Kling)"},
            {"id": "c14_look_up", "dur": 3.0, "note": "STORY: Bessie looks up at the wall, then at the cannon (Kling)"},
            {"id": "c14_first_launch", "dur": 4.0, "note": "GAMEPLAY: the first launch, the tower topples"},
        ],
        "texts": [
            {"text": "The robots built WALLS.", "t": [0.0, 1.5]},
            {"text": "FARM FURY CANNONFIRE", "t": [6.5, 10.5]},
        ],
        "voice": [
            {"file": "robot_overlord_14.5", "at": 0.0, "caption": "No more running. Let them knock."},
            {"file": "cluck_14.1-14.2", "at": 1.6, "caption": "Okay, team, full speed, straight thro- ...oh."},
            {"file": "bessie_14.6", "at": 3.6, "caption": "If we can't go through it..."},
            {"file": "cluck_14.6", "at": 5.0, "caption": "...we go OVER it!"},
            {"file": "cf_c01_3", "at": 6.6, "caption": "One good hit. Gravity does the rest."},
        ],
        "sfx": [{"file": "CannonShot.mp3", "at": 0.0, "volume": 0.6}],
    },
    {
        "id": "C10", "slug": "satisfying_topple",
        "shots": [
            {"id": "c10_topple_1", "dur": 1.8, "note": "The cleanest, slowest collapse you have: a tall tower leaning, then going"},
            {"id": "c10_topple_2", "dur": 1.8, "note": "A second slow collapse, another world (ice or stone)"},
            {"id": "c10_topple_3", "dur": 1.9, "note": "The best one last: a huge structure folding down, dust, robots tumbling"},
        ],
        "texts": [{"text": "wait for it...", "t": [0.0, 1.8]}],
        "voice": [],
    },
    {
        "id": "C15a", "slug": "story_the_wall", "next_part": "Part 2 tomorrow",
        "shots": [
            {"id": "c15a_wall", "dur": 3.0, "note": "STORY: the robot wall towering over the farm, the Overlord on top"},
            {"id": "c15a_charge", "dur": 2.5, "note": "STORY: Cluck charges at the wall and stops dead, looking up"},
            {"id": "c15a_percy", "dur": 1.8, "note": "STORY: Percy upside down in a pile at the wall's foot"},
            {"id": "c15a_bessie", "dur": 2.2, "note": "STORY: Bessie, quiet, looking up at the wall"},
            {"id": "c15a_overlord", "dur": 2.5, "note": "STORY: the Overlord on the battlements, unbothered"},
            {"id": "c15a_idea", "dur": 3.0, "note": "STORY: Bessie turns to the old cannon in the barn; Cluck lights up"},
        ],
        "texts": [{"text": "The robots built WALLS.", "t": [0.0, 3.0]}],
        "voice": [
            {"file": "robot_overlord_13.10", "at": 0.0,
             "caption": "They run through everything. Then we will build... WALLS."},
            {"file": "cluck_14.1-14.2", "at": 3.0, "caption": "Okay, team, full speed, straight thro- ...oh."},
            {"file": "percy_14.3", "at": 5.5, "caption": "Nope. Can't roll with THAT."},
            {"file": "bessie_14.4", "at": 7.3, "caption": "While we marched... they built."},
            {"file": "robot_overlord_14.5", "at": 9.5, "caption": "No more running. Let them knock."},
            {"file": "bessie_14.6", "at": 12.0, "caption": "If we can't go through it..."},
            {"file": "cluck_14.6", "at": 13.6, "caption": "...we go OVER it!"},
        ],
    },
    {
        "id": "C15b", "slug": "story_the_cannon", "next_part": "Part 3 tomorrow",
        "shots": [
            {"id": "c15b_first_fire", "dur": 2.0, "note": "STORY: the cannon firing for the first time, smoke everywhere"},
            {"id": "c15b_gerald", "dur": 2.0, "note": "STORY: Gerald steering the barrel, bossing the others"},
            {"id": "c15b_billy", "dur": 1.8, "note": "STORY: Billy climbing into the barrel head first"},
            {"id": "c15b_powers", "dur": 3.5, "note": "STORY: the animals glowing as they power up; Woolly puffs up"},
            {"id": "c15b_aim", "dur": 3.0, "note": "GAMEPLAY: the aim drag back, the dotted arc"},
            {"id": "c15b_ability", "dur": 2.2, "note": "GAMEPLAY: a tap mid-flight, an ability going off"},
            {"id": "c15b_topple", "dur": 2.5, "note": "GAMEPLAY: the tower toppling onto the robots"},
        ],
        "texts": [{"text": "They built a CANNON.", "t": [0.0, 2.0]}],
        "voice": [
            {"file": "gerald_15.1", "at": 2.0, "caption": "Left. LEFT. My other left."},
            {"file": "billy_15.2", "at": 4.0, "caption": "Head first. Questions later."},
            {"file": "bessie_15.3", "at": 5.8, "caption": "The bigger the walls, the bigger our powers."},
            {"file": "woolly_15.3", "at": 7.6, "caption": "Ooh. I feel... extra fluffy."},
            {"file": "bessie_15.4", "at": 9.3, "caption": "Pull back to aim. Further back, further it flies."},
            {"file": "cluck_15.5", "at": 12.3, "caption": "Tap in the air... and CHAOS!"},
            {"file": "cf_c01_3", "at": 14.5, "caption": "One good hit. Gravity does the rest."},
        ],
        "sfx": [{"file": "CannonShot.mp3", "at": 0.0, "volume": 0.7}],
    },
    {
        "id": "C15c", "slug": "story_the_keep",
        "shots": [
            {"id": "c15c_keep", "dur": 2.5, "note": "STORY: the boss on its keep, the mothership leaving"},
            {"id": "c15c_lineup", "dur": 2.5, "note": "GAMEPLAY: Character Select, three animals picked"},
            {"id": "c15c_stone", "dur": 1.5, "note": "GAMEPLAY: Bessie smashing into stone"},
            {"id": "c15c_more", "dur": 1.5, "note": "GAMEPLAY: the pan to the second fortress (Cluck: There's MORE?!)"},
            {"id": "c15c_boss", "dur": 3.0, "note": "GAMEPLAY: the boss drop-in onto its keep"},
            {"id": "c15c_rule", "dur": 3.0, "note": "GAMEPLAY: the keep coming down under the boss"},
            {"id": "c15c_overlord", "dur": 1.5, "note": "STORY: the Overlord, furious, far away"},
            {"id": "c15c_barrel", "dur": 2.5, "note": "STORY: Cluck in the barrel, Bessie's hoof on the fuse"},
        ],
        "texts": [{"text": "Every keep has a BOSS.", "t": [0.0, 2.5]}],
        "voice": [
            {"file": "bessie_16.1", "at": 2.5, "caption": "Three of us per fortress. Choose well."},
            {"file": "cf_c04_1-2", "at": 5.0, "caption": "Stone? That's mine."},
            {"file": "cluck_16.5", "at": 6.5, "caption": "There's MORE?!"},
            {"file": "bessie_17.1", "at": 8.0, "caption": "Every land has a keep. Every keep has a boss."},
            {"file": "bessie_17.2", "at": 11.0, "caption": "Bosses don't fall easy. Bring the tower down under them."},
            {"file": "robot_overlord_17.4", "at": 14.0, "caption": "Build HIGHER."},
            {"file": "bessie_17.6", "at": 15.5, "caption": "Load her up."},
            {"file": "cluck_pat", "at": 16.5, "caption": "Pull! Aim! TOPPLE!"},  # 2026-12-18: was Arcade's "Cluck. Chase. Collect. CHAOS!"
        ],
    },
]
