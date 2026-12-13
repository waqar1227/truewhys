# TrueWhys reusable library

## Cast (lib/cast.py — vector cutout puppets: head/body/arms layers, 8 expressions, 4 mouth shapes, blinks)
- Wy (mascot/narrator), judge, lawyer, bishop, town crier, mother, farmer, monk, magistrate, villager0–7 (generated variety)
- Animals: pig (+ man's clothes outfit), rat, cat, rooster, weevil, basilisk (legend), dog, bull, horse, locust
- Props: gavel, scroll, quill, staff, torch, coin, egg, gloves, tithe sack, barley sheaf, church painting

## 3D sets (lib/sets.py — procedural Blender, Cycles)
- square (day / dusk / alpine): medieval town square, town hall with clock tower, half-timbered houses, stalls, well, scaffold
- court (town / church): stone courtroom with judge's bench, dock, pews, chandelier; church variant with stained glass, candles, cross
- land (barley / vineyard / night): patchwork countryside with village; alpine vineyard rows; night hill with city wall, torches, moon
- study: Wy's home set (round window, bookshelf, desk, globe, lamp, map board) — used in every episode

## Motion graphics (lib/gfx.py)
- chapter card, title card, Europe map with pins (Natural Earth), split screen, parchment documents (typewriter text, wax seal, torn/bitten edge), location tag, pop words, highlighted captions, end screen

## Voice — HUMAN, EMOTIONAL (27 Nov 2026; details docs/sound_upgrade.md "Emotional voice")
- `lib/voice_gemini.py <ep> 0`: per-line moods from direction.json `"lines"`; `"split": "scenes"` voices scene by scene (one request
  per scene, loudness-matched, cut in the pauses; every request logged in research/gemini_tts_log.jsonl, stops at 9/day).
- `tools/voice_human_check.py <ep | file.wav>`: PASS/FAIL + weakest lines, writes <ep>/voice_check.json (QA gate). Calibration:
  docs/voice_samples/calibration.md. Demo: docs/voice_samples/emotional_demo.mp3 vs flat_old_demo.mp3 (tools/emotional_demo.py).

## Audio — REAL SOUND (27 Nov 2026, use for every new video; details docs/sound_upgrade.md)
- **Real SFX + ambiences** `library/sfx/real/<category>/<name>.ogg` (167 Freesound CC0 recordings; list + authors in
  library/sfx/real/credits.md; refetch tools/fetch_real_sfx.py). Use the name in `sfx=[(t, "name", gain)]`. Categories:
  foley (clicks, taps, paper, cloth, zipper, clap, snap, scissors, chair, typing, chalk...), footsteps (wood, concrete, gravel, grass,
  tile, snow, stairs, run), doors, materials (glass, metal, plastic, wood, stone), liquids, impacts (pops, soft thuds, falls, bounce),
  whooshes (real air: stick, cloth, paper, rope, fast), objects (kitchen, phone, keys, coins, bubble wrap, tools, appliances...),
  vehicles, animals, **ambience** (33 beds: amb_room_quiet, amb_living_room, amb_kitchen, amb_office, amb_cafe, amb_restaurant,
  amb_street, amb_city, amb_suburb, amb_park, amb_garden, amb_forest, amb_beach, amb_night, amb_rain_light, amb_rain_window, amb_wind,
  amb_winter, amb_thunder, amb_crowd, amb_market, amb_supermarket, amb_school, amb_classroom, amb_library, amb_hospital, amb_workshop,
  amb_garage, amb_factory, amb_airport, amb_train, amb_car_inside, amb_playground).
- **Ambience bed per scene:** `Video(ep, amb="amb_living_room")` and `V.shot(..., amb="amb_garage")` (sticky, like music; "none" = off).
- **Real music** `library/music/real/<mood>/` (27 Kevin MacLeod tracks, CC BY 4.0, real instruments): curious, light, tense, warm,
  upbeat, mysterious, festive. Old mood names map automatically (playful->light, story->warm, tension->tense, mystery->mysterious,
  adventure->upbeat...). Exact track: `music="curious/onion_capers"`. A Short keeps one track. **Credit line goes in the description**
  (written to episodes/<ep>/audio/music_credits.txt; lib/youtube.py refuses the upload without it). Credits: library/music/real/credits.md.
- Engine: lib/audio.py `build_mix` "real" mode (default for new episodes; "legacy" for uploaded ones or TW_SOUND=legacy): music ~20 dB
  under the voice, ambience ~24 dB under, old cue names mapped to real recordings, cartoon cues (sting, shimmer, hmm, zap, swell,
  confuse...) dropped, synth only as a printed WARNING fallback. `audio.mix_voice_file()` mixes one narration file (samples, tests).
- Legacy (old episodes only): procedural music library/music/procedural (lib/music.py), Kenney packs + lib/sfxgen.py synth effects.

## Sets added for B-002 (lib/sets2.py)
| Set | Variants | Use |
|---|---|---|
| palace | day, night | Tudor chamber: oak panelling, tapestries, leaded window, fireplace, four-poster bed, close stool, chest |
| yard | tannery, fullers | Riverside workshop yard by the town wall: tanning pits + hide frames + pigeon loft / fulling tubs + tenter frames + cloth bolts |
| fair | day | Fairground: quack's wagon stage with striped awning and bottles, tents, stalls, bunting |
| backyard | night | Back lane: privy with half-moon door, cesspit hatch, cart with barrels, lanterns, moon |
| cottage | wake, tavern, stable | Cottage interior: hearth, table/bench; wake (covered body, bread + bowl, candles), tavern (counter, barrels, tankards), stable (hay, stalls, nest boxes, dug soil, shovel) |
Helpers: `flames()` toon fire, `candle()`, `panel_wall()`, `tapestry()`.

## Cast and props added for B-002 (lib/cast.py)
- Characters: king (generic Tudor king, not a likeness), groom, quack, toadboy, aleconner, saltpetre, gongfarmer, tanner, fuller, sineater.
- Hats: tudor_cap (flat cap + feather), brim_hat (1600s wide brim), leather_cap; work apron for non-robed characters.
- Props: toad, tankard, bucket, shovel, bread, bowl, bottle, cloth.

## Added 7 Nov 2026
- Sounds (CC0, BigSoundBank, trimmed): `shovel`, `frog`, `gulp`, `drink`, `splash` (lib/audio.py SFX; sources in library/sfx/bsb/credits.json). Extra raw: sheep, splash-big, frogs pond.
- Graphics: `map_frame(view=(lon, lat, span))` for any region (England views used in B-002); places London, Colchester, Hereford, Wales, Westminster.
- Doc cards: aleassize, toady, aubrey, order1627, surnames, colchester, coroner1326 (lib/gfx.py DOCS).
- Rank cards: `card` shots take `sub` ("NUMBER 8") for ranked-list episodes.
- land/night: readable city wall (battlements, pointed roofs, lit windows, torches).

## Added 10 Nov 2026 (A-004 tickling)
- Set `lab` (lib/sets3.py, variant day): bright cartoon neuroscience lab — bench with a tickle robot arm holding a big feather, brain model under glass,
  big brain screen (cerebellum highlighted) on the back wall, posters, shelves, window; yellow stool (3.0,0.95) seat z 0.77 for Wy to stand on.
  Camera marks in the sets3 docstring; A-004 plan.py has tested marks (HOOK, ROBOT, SCREEN, POINT, WIDE).
- Set animation hook: `sets.ANIMATORS[set](t, shot)` is called per frame by lib/render_bg.py when a shot has `"anim"`.
  Lab: `anim={"robot": "stroke", "amp": 14, "hz": 2.4, "t0": 0}` makes the robot wrist (`robo_wrist`) stroke the feather.
- Brain prop `sets3.brain(cx, cy, cz, s, hi_cereb=True)`: cartoon side-view brain (cerebrum, cerebellum, stem) for screens/posters/cutaways.
- Puppet motion (lib/compose.py): arms `"tickle"` (both hands on the tummy, fast wiggle); `laugh=True` or `laugh=<seconds>` (ha-ha mouth cycle, head bounce, shaking arms).
- Procedural music is not in git: rebuild with `python lib/music.py library/music/procedural` (seeded, identical every time).

## Added 11 Nov 2026 (A-002 polar bear liver)
- Set `arctic` (lib/sets3.py, variant night): 1590s Arctic camp — fire with tripod + pot at (0.6, 1.2), tent, sledge, crates, log seats,
  ship held in the ice at (4.5, 17), pressure ridges, icebergs, aurora + moon. Tested camera marks in episodes/A-002-polar-bear-liver/plan.py
  (HOOK two-shot by the fire, TIGHT sailor close, CAMP, WIDE ship + aurora, BEAR on the path to the ship with the ship behind, WYC).
- Magnifier scenes for any 3D shot (`lens=dict(name=..., labels=[[text, x, y, t_in]], at=[x, y], rad=0.34)`, lib/gfx.LENS_SCENES):
  `foodchain` (fish → seal → polar bear, yellow nutrient dots pile up, liver glows), `peel` (friendly cartoon hand, skin flakes drift off; no gore),
  `dose` (gauge with a needle swinging past a red "limit" + a small liver cube). Helper `gfx._svg_tile(body, R, bg)` draws any SVG lens scene.
- Cast in use: `sailor` (wool cap, 1590s) with `hold="liver"` (prop) and arms `"raise"` = liver at the mouth; animals `polar_bear`, `seal`, `fish`.
- Puppet option `posed=True` (lib/compose.py): arms start already in the target pose at frame 0 (use on hook shots so the key prop is in place instantly).

## Added 11 Nov 2026 (A-005 brain freeze)
- Magnifier scenes `headx_cold`, `headx_vessel`, `headx_nerve` (lib/gfx.LENS_SCENES): side cross-section of a cartoon head with brain, palate,
  an artery under the brain and the facial nerve; cold spreads on the palate / the artery swells with blood + pressure arrows / the nerve lights to the forehead.
  Reusable for any "inside your head/body" explainer (headaches, sinuses, hiccups).
- Cast expression `"pain"` (lib/cast.py): eyes squeezed shut (> <), brows pinched, gritted-teeth grimace. Study close mark STC in A-005 plan.py.

## Added 11 Nov 2026 (B-003 pirate myths)
- lib/sets5.py (imported by render_bg): set `deck` (day | sunset | night | red): 1710s pirate ship deck at sea, cannons, wheel on the
  quarterdeck, 3 masts with billowing sails + rigging, crow's nest, Jolly Roger (red variant = red flag), chest, barrels, cannonballs,
  coiled rope, THE PLANK over the starboard rail, horizon island + merchant ship. Set `islet` (day | dig | sunset): tiny palm island
  (dig = hole, half-buried chest with gold, shovel). Set `port` (day): Caribbean port market with 3D parrots in cages, fruit stall, harbour.
  Camera marks in the sets5 docstring and B-003 plan.py. Helpers: `palm()`, `sail_mesh()`, `far_ship()`, `_parrot3d()`, `_cage()`.
- Cast (lib/cast.py): captain (tricorn, red coat), pirate / pirate2 (eye patch) / pirate3 (bandanas), quartermaster, anne, mary
  (long hair + bandana / tricorn), merchant. New hair styles tricorn, tricorn_long, bandana, bandana_long; `patch=True` spec flag.
  Props: map (treasure map with X), coins (gold pile), flag (small Jolly Roger).
- Docs (lib/gfx.DOCS): film1950, book1883, kidd1699, roberts, injuries, trial1720.
- Sounds (lib/audio.py, CC0): waves, gulls (BigSoundBank sea waves + seagulls), bell (small bell), crowd_cheer (applause), creak, flag_flap, cannon (Kenney/OpenGameArt packs).
- Music mood `adventure` (lib/music.py): jaunty sea-shanty feel, original, code-generated.

## Style F (flat 2D, drawn in code, CPU only) — added 12–13 Nov 2026 (A-005, A-007, A-006, A-003)
All original (TrueWhys). One episode = `episodes/<ep>/make.py` (`sheet` | `big <t,t>` | `render`); needs `timing.json` + `audio/lines` from lib/voice_gemini.py.
- **Engine `lib/flat2d.py`:** cairo vector drawing (`G`: circle, rect, poly, path strings, limb, glow, rings, text with sticker outline), easing/pop/keyframes,
  path sampling (`path_at`, `path_part`), camera helpers (`roi`, `push`, `look_at`, parallax `g.layer`), `Video` (shots split by spoken words:
  `part=(0, "word")`, `"word#1"` = second match; SFX by word; music moods), word-by-word captions (Lilita One, yellow key words), hook title block,
  transitions (punch, flash, iris), Wy end card (`end_card`), contact sheets (`V.sheet`), parallel render + mix (`V.render`), `measure(mp4)` for qa.md.
- **Cast `lib/flat_cast.py`:** `Char(...)` chunky characters: 20 expressions (`EXPR`), arm poses (`ARM`, `amix`), held props, blinks, breathing, hats (headband,
  beanie, cap, pilot, hardhat, kettle helmet, crown, top hat, chef, goggles), hair styles, beard/moustache/glasses, outfit layers (apron, collar, coat, tie, belt,
  buttons, badge, stripes, tunic, armor, scarf). `WY` (full-body mascot) and `wy_bust` (exactly the logo drawing, blinks and talks).
- **Effects `lib/flat_fx.py`:** wall tiles, `room`, pendant `lamp`, snow/flakes, sparkles, bolts, pain marks, chunky `arrow`, steam, burst, `ring_wave`, `flame`,
  `no_sign`, pressure `gauge`, `qmark`.
- **Winter + Arctic `lib/flat_winter.py` (24 Nov 2026, A-026/A-027, TrueWhys original):** `winter_yard` (snowy school yard, brick wall, fence, falling snow),
  `metal_pole`, `tongue`, `beanie` + `scarf` (winter clothes over any cast v2.2 figure), `tundra_night` (stars, `aurora`, mountains, spruce),
  `tundra_summer` (midnight sun), `reindeer` (side view, walk/head/eye glow) + `reindeer_face` (front, glowing eyes), `torch` + `torch_beam`;
  helpers `mouth_pt`, `hand_pt`, `head_pt` give exact char2 mouth/hand positions. Cast v2.2 additions in lib/cast2.py: `friend`, `herder`.
- **`lib/write_shots.py <ep>`:** writes shots.json from a Style F make.py so `tools/make_srt.py` can build/upload the SRT.
- **Sets and props `lib/flat_sets.py`:** `parlour` (ice-cream shop), `lab` + `monitor`, `xray_bg`, head `cutaway` (brain, skull, artery, nerve, tongue; animatable
  state), `sky` + `cloud`, side-view `plane` (square or round windows), `fuselage_skin` + `big_window` + `crack`, `hangar` + water `tank_back/tank_front`,
  `stress_field` (flow lines round a square/rounded opening), `newspaper`, castle: `castle_wall` (garderobe box + chute, or gate with drawbridge), `garderobe_room`,
  `chute_section`, `castle_hill`, `tent`, `crowd`, `torch`, `moon`, `stone`, `merlons`; aviation: `cabin` + `seat`, `tube_section`, `plug_diagram`, `air_dots`;
  `elephant`. Props for hands: `cone`, `mug`, `cup_straw`.
- **Sounds `lib/sfxgen.py`:** in-house synthesised effects registered with lib/audio (use by name): siren, siren_yelp (generic emergency siren wail / yelp, A-019), freeze, zap, swell, rush, heartbeat, sting, melt, confuse,
  bloop, click, shimmer, chime.
- **Tools:** `tools/voice_check.py <ep>` (finds clipped or misheard narration lines before rendering), `tools/yt_finish.py <ep>` (retry thumbnail/playlist after an `tools/short_thumb.py` (Shorts thumbnail: clean frame + one hook/suspense line, owner rule 16 Nov), `tools/yt_ai_no.py` (sets the AI/altered field to No on every video).
  API quota error), `lib/voice_gemini.py` now cuts lines at the real pauses (it used to drop a line's first word when whisper swallowed it).

## Comedy sounds (added 13 Nov 2026, BigSoundBank CC0, credits in library/sfx/bsb/credits.json)
- laugh__* (5 real laughter clips: layer 2–3 for an audience laugh), honk__trumpet-horn-for-bike-* (cartoon honk; cut single honks), burp__*, boing__boing-cartoon-*,
  wings__* (bird wing flaps), skid__screeching-tires-4 (cartoon skid), scream__howling-of-a-boy, ducks__ducks. Example use: comedy/sample2/make_sample2.py (build_audio).
- Comedy cast (sample only, not final): comedy/sample2/toon.py — Benny (TrueWhys egg-head style, run/walk poses) and the Goose (run, flap, munch, phone).
- lib/cast2.py (owner-approved direction D3, 15 Nov 2026; v2.1 after owner feedback: fairer skin, head ~1/4, irises, ears, lips, fingers): cast v2 vector puppets (lids + brows,
  nose, neck, hands with thumb, no cheeks). `figure_svg(cid, expr, pose_l, pose_r)`, `png(svg, viewbox, scale)`; cast: wy, captain, doctor,
  worker, guard, noble, modern; expressions deadpan/smug/suspicious/shocked/bored/angry. Sample sheet: library/cast/cast_v2_sheet.jpg
  (`python lib/cast2.py <out>`). Original, code-drawn (TrueWhys). APPROVED by the owner 15 Nov (v2.1): use for all new videos.
  **v2.2 (22 Nov, owner: arms + turns):** smooth bent sleeves with a hand turned along the forearm; poses down, hold, hip, point, up, wave, shrug,
  explain, count, think, reach_r, reach_l (cast2.ARM); blends (a, b, u); `char2(..., view="3q")` 3/4 turn (auto for figures in the outer third
  facing the middle); automatic 0.25 s easing of pose changes; `cast2_flat.pose_at(t, keys)` for timed gestures; `turn_at(t, t0)` for a real
  right→front→left turn instead of a mirror flip. Pose sheet: library/cast/cast_v22_poses.jpg.
- **New standards in the composers (15 Nov 2026, audit §6.3, owner D2/D3):** `lib/cast2_flat.py` `char2(g, cid, x, y, h, expr, pose_l, pose_r, t=c.gt, flip)`
  draws cast v2.1 inside Style F (cached raster, auto blink + breathing; extra expressions blink/worried/curious). `flat2d.Video` has no end card by default
  (`endcard=False`; small Wy ✓ corner badge in the final 0.7 s, `badge=`); `V.qa_numbers("frame1.jpg")` prints frame-1 character height (must be ≥ 0.45),
  first cut, shot count, end-card seconds (0) for qa.md. `lib/shorts.py` (Style T cut Shorts): no end card unless shorts.json `"endcard": true`, corner badge
  in the last 0.7 s (compose.py), hook shot re-aimed so the subject fills 48 % of the height. Style T still uses the 3D cast v1: a 3D cast v2 is needed
  before new Style T videos (until then new videos are Style F).

## Added 19–20 Nov 2026 (B-004, A-018)
- `lib/flat_shapes.py` (Style F props): coin (ridged/smooth/clipped), coin_edge (ridged/trimmed/clad), scissors, candle, steam, manhole (circle/square/Reuleaux),
  road_sign (octagon/circle/diamond/square/rect, fade), paper_bag (envelope or flat-bottomed), bottle (cork/crown, fizz), bottle_cap (n teeth, counting highlight),
  cracker (holes, puff), razor_blade, ngon_pts, reuleaux_pts. Original (TrueWhys).
- `lib/flat2d.py`: 16:9 long videos with `TW_FLAT_SIZE=1920x1080` (set before import); `Video(cap_size=…)`.
- `lib/cast2.py`: 10 more cast v2.1 roles (clipper, newton, chaloner, engineer, sewer, knight, annan, painter, gillette, baker) + hats periwig, fedora, hardhat, chef, flatcap.
- `episodes/B-004-shape-secrets/shorts/make_short.py` `split_long(V)`: splits long Short shots into 1.5–2.5 s cuts with alternating framings, story clock and SFX kept.
- `lib/style_r/sr_walls.py` (Style R): wavy_wall (crinkle-crankle, running bond, per-brick colour), straight_wall (1–2 bricks, piers, topple pivot),
  paper_sheet (flat or zigzag), fruit_tree (espalier), sun_disc, arrow3d. `lib/srplate.py` plate(zoom=, t0=): punch-in cuts inside one rendered shot.
- **Style R smoke + flame front (A-040, 7 Dec 2026), `lib/style_r/sr_smoke.py`:** `smoke(n, taus, ev, origin, color, dens, ems)` procedural
  candle "smoke" (wax-vapour ribbon: laminar near the source, twisting wispy sheet higher up, back-lit) as a GPU-friendly volume, no sim bake;
  `ev = dict(TB blow-out, TI ignition, ZI height, U front speed, V rise speed, DU)` drives blow-out, a flame front running down the vapour
  (blue edge, orange tail, moving light) and the burnt-out gap; `taus` = per-frame event clock (slow motion = slow clock). `NB` = small shader
  math builder. Volume flame + teardrop mesh, match, candle set, `tau_map()`: `episodes/A-040-candle-smoke/scene.py` (`flame_mat`, `teardrop`,
  `candle_flame`, `match`). Bloom pass for flames: `make.py bloom`. Original (TrueWhys).
- **Style R vehicles + real mirror (A-019, `episodes/A-019-ambulance/scene.py`):** `ambulance(F, x, n)` generic box ambulance (mirrored 3D word, flashing red/blue
  lights via `flasher()`), `car(CF, n, mirror_to, eye)` hatchback whose rear-view mirror is aimed to reflect a point into an eye (ray-traced, reads correctly),
  `text3d()` 3D block lettering (Poppins ExtraBold; mirror/both-sides), `set_stage(road=True)` studio + road strip. Copy into lib/style_r when reused.
- lib/flat_annoy.py (B-005, 22 Nov 2026): Style F everyday-science props: toast (side/top, buttered), plate, table_side, ruler_v (height marker),
  sneaker + bow_knot (loosen / swing / twist=weak knot / undone), earbud(s) (neat → tangled), tumble_box (rotating clear box with string),
  spaghetti (bend, twist stripes) + fist, curtain (shower curtain with bulge/weights), mug, coffee_drop (drying ring or even stain), cereal_loop, bowl_top.
  `from flat_annoy import *` (TW_FLAT_SIZE set before import). Original, code-drawn (TrueWhys).
- lib/flat_brain.py (B-006, 24 Nov 2026): Style F psychology/brain props: brain mascot (happy, alarm, confused, smug, shout, sleepy, worried),
  doorway, thought cloud, vr_grid (wire-frame virtual room), phone (generic, lit screen/'0 NEW'), buzz (vibration marks), sound_wave, note (music),
  headphones (two-colour cups), gum (generic pack), book (+ empty slot), library_card, aglet_lace, pie chart, clock_face, mri, meg_helmet,
  pareidolia faces (socket, house_face, car_face, cloud_face, pizza_face), party_crowd. `from flat_brain import *`. Original, code-drawn (TrueWhys).
- lib/cast2.py new cast (B-006): `mira` (teal jumper, bun, phone) and `student` (yellow hoodie). lib/sfxgen.py new synth: `buzz` (phone on vibrate).
- lib/cast2.py additions (B-005, 22 Nov): "physicist" (lab coat, glasses) and "runner" (bun, coral sports top). Same v2.1/v2.2 rules.
- episodes/B-005-annoying-science/make.py sets reusable by copy: kitchen_am (morning kitchen), lab (physics lab wall), night_kitchen, bathroom + tub
  + bath_cut (side cut-away of a shower with vortex), cafe (top-view wooden table), breakfast (tablecloth), drop_cut (cross-section of a drying drop),
  milk_side (meniscus cross-section).
- lib/flat_pets.py (B-007, 25 Nov 2026): Style F pets + props: `cat_sit`/`dog_sit` (front, sitting; expr, ear swivel, paw lift, tail/wag, puppy-eye
  `brow`), `cat_face`/`dog_face` (close-ups; `wolf=True` grey wolf, no brow muscle), `cat_side`/`dog_side` (walk, sniff, head down to a bowl),
  `lap_closeup` (slow-motion drinking physics: cat column + jaw snap, dog curled tongue + splash), palettes CAT/DOG/WOLF (+ any dict: kitten,
  border collie, wildcat in B-007 make.py), props `bowl`, `sofa`, `scoreboard` (DOG n : n CAT), `toy`/`toy_pile`, `mouse`, `bear_side`,
  `baby_face`, `speaker`, `hs_camera`, `neuron_dots`, `dna_tree`, `grain_jar`, `freq_bar`, `paw`. `from flat_pets import *`. Original, code-drawn.
- lib/cast2.py (B-007): new cast `lena` (green hoodie, red bun) and `vet` (researcher, white coat); new expression `smile` (gentle closed smile).
- lib/sfxgen.py (B-007): `ring_bell` (round bell), `purr`, `lap`; lib/audio.py `bark` / `meow` (short CC0 trims). lib/music.py moods `match` (sporty), `cozy`.
- **Car + winter morning `lib/flat_car.py` (25 Nov 2026, A-028, TrueWhys original):** `driveway_dawn` (suburban driveway before sunrise, house, street lamp), `car_front` (generic yellow hatchback, front view; ice sheet that can slide off, melt patch, chip, crack networks), `crack_paths`/`draw_cracks` (branching cracks revealed over time), `kettle` + `spout_pt`, `scraper`, `spray_bottle` (labelled, mist), `earmuffs`, `glass_slab` (cross-section: hot outer band, swell, bend, frost), `dashboard` (inside-car view, defroster heat waves). New SFX in lib/sfxgen.py: `glass_crack`, `pour`, `scrape`.
- **Gaming night `lib/flat_game.py` (25 Nov 2026, A-029, TrueWhys original):** `game_room` (night living room lit by the TV, window city, sofa, rug),
  `tv` (wall TV with our own toy-car street race; crash 0→1), `controller` (generic two-grip gamepad, plain buttons; shake, x-ray with heavy/light
  rumble motors, glow l/r/both), `hands_on` (two hands gripping it), `motor_face` (big end-on motor with off-centre half-moon weight, motion blur),
  `coil_actuator` (voice-coil magnet tapping), `rumble_waves` (deep or fast vibration arcs).
- **Holiday lights `lib/flat_lights.py` (25 Nov 2026, A-030):** `porch_dusk` (snowy house front at dusk, door, window, icicles, pines; no religious
  symbols), `string_pts` + `light_string` (swagged string, per-bulb on levels, dead bulb, pulled-out bulb), `wave_on` (dark/light wave along the
  string), `big_bulb` (cut-away: filament glow/snap, lead wires, shunt highlight + current arc), `loop_diagram` (series loop: moving charges, break,
  bypass, highlight), `plug`.
- **Time ball / New Year `lib/flat_timeball.py` (25 Nov 2026, A-031):** `city_square` (night city, era "now"/"1907"), `tower_top` (generic tower +
  mast), `glow_ball` (modern / 1907), `crowd_sil` (cheering silhouettes, top hats), `fireworks`, `confetti`, `harbour_1833` (sunny river),
  `observatory` (red time ball on a mast, ball_v), `tall_ship`, `chronometer` (minute-off ghost hand), `clock_face2`, `sea_chart` (course drifting off).
- **Bubble wrap / 1950s `lib/flat_bubble.py` (25 Nov 2026, A-032):** `bubble_sheet` (clear film, staggered bubbles; pop(i,j) / inflate / rows /
  squash(i,j) callbacks), `room_1957` (pastel living room, paper=film coverage), `lamp_1957`, `trash_can(lid)`, `workshop_1957` (pegboard garage),
  `curtain` (shower curtain), `sealer` (roller heat sealer), `shop_1957` (decorating shop), `wall_roll`, `greenhouse(cover, slide, droop)`,
  `mainframe` (generic 1960 computer, no logo), `crate(open_, xray, crack)`, `road`, `truck(cargo=fn)`, `computer_room`, `parcel`. Own code (TrueWhys).
- **Oxford bell / eras `lib/flat_bell.py` (25 Nov 2026, A-034):** `bell_case` (two brass bells on dry piles, 2 Hz clapper `ball_x`, glass covers,
  sulfur/X-ray piles, +/- charges, highlights), `lab_room(era)` = the same lab corridor in 1840 / 1910 (biplane) / 1940 (taped window, radio) /
  1969 (moon landing on TV) / now: a reusable "time-lapse room" for any "it survived through history" story; `college` (generic sandstone),
  `ten_billion` (rolling counter), `pile_xray`.
- **Style R plane interior (25 Nov 2026, A-033 scene.py):** generic airliner cabin aisle (3+3 seats, bins, ceiling signs), lavatory door with a
  bottom-hinged steel ashtray + no-smoking pictogram, lavatory cabinet with X-ray front, paper towels, extinguisher bottle, smoke detector,
  cigarette prop with ember light, `smoulder` glow. Copy the functions into a new scene.py to reuse.
- New SFX in lib/sfxgen.py (25 Nov): `rumble`, `buzz_fast`, `whir`, `crash`, `bulb_pop`, `power_off`, `power_on`, `firework`, `clunk`.
  `lib/flat_split.split_long(V, keep_cam=True)` keeps each shot's own camera on the extra cuts. `tools/tempo_lines.py <ep> 1.05` speeds narration
  lines (pitch kept) and rescales timing.json without a new TTS request.
- lib/flat_invent.py (B-008, 26 Nov 2026): Style F invention-story props: `magnetron` (glowing radar tube), `candy_bar` (melt 0..1 with tapered drips) + `pocket`,
  `popcorn`, `egg` (burst), `oven_1947` (fridge-sized first microwave), `microwave_modern`, `slinky_walk` (spring flipping down steps, coils along an arch),
  `spring_coil`, `burr`, `hook_closeup`/`loop_closeup`, `hook_strip` (closing strips), `glue_tube`, `glue_drop`, `refractometer` (prisms that stick),
  `gas_cylinder` (cut open), `scale_dial`, `powder_pile`, `frying_pan` (sliding egg), `flask` (crack web, film), `glass_sandwich`, `petri_dish`
  (bacteria, mould, clear ring), `microscope_brass`, `medal` (generic), `countdown_plaque`, `display_case`. `from flat_invent import *`. Original, code-drawn.
- B-008 make.py sets (copy into a new scene): `museum` (Museum of Happy Accidents countdown hall, 7 lit plinths), `radar_lab` (1945), `shipyard` (1943),
  `parlour` (1945), `store` (1945 department store), `staircase`, `alps`, `study_1941`, `micro_view`, `chem_lab`, `gas_lab` (1938), `paris_lab` (1903),
  `road_1909` (vintage car + shards), `london_lab` (1928), `factory` (1940s tanks), `kitchen` (modern).
- lib/cast2.py (B-008): new generic period cast `radar`, `shipwright`, `hiker`, `chemist`, `gaslab`, `labdoc`, `betty`. lib/music.py mood `inventive`.
- **Aviation `lib/flat_flight.py` (B-009, 26 Nov 2026, TrueWhys original):** cast Kai, Rosa (flight attendant: hair `fa_cap` + `scarf`), Captain Ade (`pilotcap` + `wings`), Nia, firefighter
  (new cast2 hair/uniform parts); `cabin_row_back`/`cabin_row_front` (front view of a seat row, seated people between the calls, `lights` dim, trays, shade),
  `aisle` (perspective aisle, floor-path lights, exit sign, `people(g, depth)` callback), `apron_top` (top-down gate: jet bridge left, trucks right), `dock_top`,
  `sky_towers`, `cockpit_back`/`cockpit_front` + `headset` (buzz) + `mosquito`, `phone` (airplane-mode toggle), `plane_side` (1 or 2 decks, doors), `evac_test`,
  `row_top` (recline/tray gap), `window_big` (+ breather hole, fog), `pane_cut` (3-pane cross-section), `meal_tray`, `chamber`, `taste_bars`, `tomato`,
  `juice_glass`, `mask_panel`/`mask_on`, `alt_chart`, `tuc_clock`, `landing_night`, `dark_door`, `eye_big`, `icon`/`flight_strip` (7-icon journey), `number_card`.
  `from flat_flight import *` (TW_FLAT_SIZE set before import). Music moods `travel`, `cruise` (lib/music.py); SFX `cabin_chime`, `jet_hum` (lib/sfxgen.py).
- **Slow science `lib/flat_pitch.py` (B-010, 29 Nov 2026, TrueWhys original):** `rig` (pitch-drop funnel on a stand: hanging drop `stretch` 0..1, `beads` fallen,
  bell-jar `dome` with `lift`/`dust`, `falling` drop, `wobble`, `broken`), `bead_counter`, `spec_tag` (specimen label on a string), `date_stamp`, `big_word`, `drop_shape`,
  `drip_wipe`, `louvres` (+ jacaranda, night), `sun_stripes`, `wall_clock`, `calendar` (+ page flip), `desk_lamp`, `armchair` (part back/front, draped cardigan),
  `mug`, `video_cam`, `crt`, `webcam`, `phone_live`, `aircon`, `thermo`, `trophy` (generic), `certificate`, `bunting`, `kiosk`, `pitch_lump`/`shards`/`hammer`;
  sets `lecture_1927`, `hall` (corridor by era/night), `niche`, `expo`, `bench_close`, `storm_room`, `stage`, `dublin_lab`, `world_map`; cast parnell, john/john_old,
  stu1/stu2, ivy, fair1/fair2; expressions `sad`, `sleepy`. `from flat_pitch import *` (TW_FLAT_SIZE first).


## Added 29 Nov 2026 (A-036 knuckle test, Style T)
- **`lib/sets36.py` (3D toon sets, Kaggle plates via episodes/A-036-knuckle-test/plates.py):** `kitchen` (1950s, rose stripe wallpaper, cream cupboards, rounded fridge,
  cobalt checker floor; FG table layer for standing 2D cast), `office` day|dusk (cobalt doctor's office, wall calendar, bookshelf, diplomas; FG desk + lamp),
  `xray` (dark reading room with a glowing two-panel lightbox), `mri` (white ring scanner + patient table, glowing bore ring), `joint` closed|bubble (giant finger-joint
  cutaway: bone ends, cartilage caps, fluid lens, rose capsule ring, gas bubble), `hall` (tiered lecture hall facing a big blank screen). Helpers `_checker`, `_stripes`, `_glass`.
  Camera marks in the module docstring (9:16). TrueWhys original.
- **lib/cast2.py:** `hal_young` (butter knit vest over a white shirt, `vest=` option), `hal_old` (same + white coat, grey hair, glasses, moustache), `mum` (rose dress + apron);
  arm poses `clasp`, `push` (laced hands / knuckle crack), `wag` (raised index finger).
- **episodes/A-036-knuckle-test/make.py** reusable by copy: `hand()` big drawn back-of-hand insert (side, finger bend, glow, X-ray mode, cuff/knit sleeve), `pops()` crack burst,
  `check()` ✓/✗ badge, `cpush()` push camera clamped to the plate (no empty band at the frame edge).
- **`tools/trim_pauses.py`:** shortens over-long pauses inside voiced lines (no new TTS request), keeps "..." beats a little longer; run before tools/tempo_lines.py.
- SFX (Freesound CC0, library/sfx/real/foley): `knuckle_crack`, `finger_crack`.

## Added 7 Dec 2026 (A-038 Ghost Army, Style T, audit NEW-1)
- **Acting pack for cast v2.2 (`lib/cast2.py` + `lib/cast2_flat.py`, audit Part 11.4):** expressions `jawdrop` + `panic` (extremes), `grin`, `laugh` (closed happy
  eyes), `squint`, `wince`; arm poses `lift`, `shoulder`, `brace`, `carry`, `headset`, `ears`, `cover_mouth`, `facepalm`, `flail`, `thumbs`, `salute`, `point_up`,
  `hands_up`, `flex`, `handlebar`, `mic`; leg poses `char2(..., legs=)` `stand` | `wide` | `step` | `jump` | `squat` | `ride` | `kick` (full-body reactions: combine
  with char2 `rot`, `squash` and a 2D hop for anticipation + follow-through; turns via `turn_at`). New cast: `sarge`, `lanky`, `red`, `doc` (GIs, generic M1-style
  helmet `hair="m1"`, no insignia), `pierre` (flat cap, mustard vest), `marcel` (`hair="beret"`, `moustache_big`), extras `freckles`, `fringe`. Test sheet: run
  `cast2.png(cast2.figure_svg(cid, expr, pose_l, pose_r, True, "front", legs), (-300,-760,600,790), 0.42)`.
- **`lib/sets38.py` (3D toon sets, Kaggle plates via episodes/A-038-ghost-army/plates.py):** `road` (Normandy dirt road running away from camera, hedgerows,
  poplar avenue, wheat; morning|night), `meadow` (rows of decoy tanks, camo nets, compressor; dusk|dawn|night), `truck` (sound half-track with two huge horn
  speakers), `tent` (radio tent at night: table, two radio sets, Morse key, hanging lamp), `archive` (filing cabinets, desk with a file box, dust motes),
  `dummy` (transparent cut-outs of inflatable decoys: `tank|truck|cannon` × `full|sag|flat` × `side|3q`). Reusable decoy builders `dummy_tank()`,
  `dummy_truck()`, `dummy_cannon()` (state full/sag/flat), plus `hedge()`, `hedge_y()`, `poplar()`, `road()`, `farm_wall()`.
- **episodes/A-038-ghost-army/make.py** reusable by copy: `cut()` (draw a transparent 3D cut-out on its ground line, mirror/turn with sx), `balloon()` (flat → full
  inflate with overshoot), front-view bicycles `bike_back()/bike_front()/rider()`, `lift_scene()` (4 people carrying an object overhead), `binoc()` binocular
  POV mask, `sweat()`, `burst()`, `strain()` marks, balloon-wobble `label()`.
- **Real SFX (library/sfx/real, Freesound CC0):** bike_brakes, balloon_squeak, rubber_squeak, air_hiss, air_compressor, engine_rumble, radio_static, morse_key,
  crickets, stamp, crowd_cheer, ambience amb_countryside.

## Added 8 Dec 2026 (A-039 Fake Town, Style T, audit NEW-2)
- **Sets (lib/sets39.py, Blender, import registers them in sets.BUILDERS):** `mapoffice` (day[_bg|_fg]: 1930s map-drafting office, oxblood walls,
  beams + pendant lamps, wall map of an imaginary state, plan chest, side drafting tables, FG slanted drafting desk) · `maptable` (day|night:
  top-down table with a BLANK map sheet x -0.42..0.42 / y -0.75..0.75 for 2D roads, ink, ruler, pencils, magnifier) · `road` (empty|agloe:
  rolling hills with flat road bands, crossing dirt roads, signpost, fence, pines; "agloe" = plum dusk + small clapboard roadside business with
  a 3D-text sign, porch, lit windows, generic pickup) · `lawoffice` (day[_bg|_fg]: panelled office, blinds, law bookcase, FG desk) ·
  `records` (day: card-file wall + open blank ledger, rubber stamp, ink pad). Helpers: `_lamp`, `_text` (3D text sign), `_wall_map`,
  `_drafting_table`, `_hills`/`_height`, `_pine`. Plates + cameras: episodes/A-039-fake-town/plates.py (per-plate render SCALE for 2D zooms).
- **Cast (lib/cast2.py):** otis (1930s mapmaker), pip (assistant), lawyer (suit, long tie, briefcase), dot (plaid shirt + overalls).
  New options: hair "slick"; body `bowtie`, `tie`, `plaid`, `overalls`; expressions "triumph" (mouth grin_open) and "gasp" (jaw-drop);
  arm poses "fist", "cheeks" (hands to the face), "thumb"; props "briefcase", "roadmap".
- **2D (episodes/A-039-fake-town/make.py):** map-style `tag()` label with a self-drawing dotted road, `stamp()` rubber-stamp slam,
  `pen()` giant fountain pen + `ink_splash()`, road-map drawing over a blank sheet (`map_lines`), toon `crow()`.
- lib/audio.py: music mood "none" = a silent stretch; `V.music_changes = True` lets a Short's one track drop out on gags and resume.

## Added 8–13 Dec 2026 (A-041 rat tails, Style T, audit NEW-4)
- **Toon rats (lib/flat_rat.py, flat2d, original, cute — never gross):** `rat_side` (side view; run gallop, skid, tail or tail-less stump with a plaster,
  expr deadpan/smug/grin/wink/shock/panic/happy) · `rat_front` (upright, facing camera; poses idle/wave/salute/thumbs/shrug/hips/coin/cheer, hop) ·
  `tail_pile` (heap of pink cartoon tails that grows with k) · `crate_eyes` (blinking eyes in a dark gap). `from flat_rat import *`.
- **Sets (lib/sets41.py):** `bounty` (day[_bg|_fg]: 1902 office, aqua walls, green louvred shutters onto a street of terracotta roofs, ceiling fan,
  wall chart, ledger shelf; FG big desk with brass rubber stamp, ink pad, ledger, coin tray, wicker tray) · `sewer` (lamp: arched brick tunnel,
  water channel, walkways, pipes, hanging lanterns, far grate light) · `street` (noon: two rows of generic two-storey shophouses with terracotta
  roofs, balconies, green shutters, street trees, hand cart, gutter + drain grate) · `farm` (dusk: open plank shed full of slatted crates,
  banana plants, lane, hills). Helpers `_shutter_window`, `_shophouse`, `_fan`, `_stamp`. Plates + cameras: episodes/A-041-rat-tails/plates.py.
- **Cast (lib/cast2.py):** official (linen waistcoat, terracotta bow tie, boater, glasses), bao (rat catcher, lantern), lan (terracotta blouse,
  tally book), minh (tamarind vest, flat cap). New: hair "boater"; props "lantern", "tally".
- **Real SFX (Freesound CC0):** rat_squeak, rat_squeaks, crate_wood, ambience amb_sewer.
