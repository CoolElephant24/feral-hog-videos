# Feral Hog Animations: daily Short runbook

Three runs a night (1:41, 3:41 and 5:41 AM Denver), one Short each, for the 1 PM, 4 PM and 7 PM slots of the same day.

One run = one finished 3D cartoon Short, checked, then posted publicly to YouTube and TikTok. If a check fails and can't be fixed, post nothing and say why.

## Channel rules (set by the owner)
- Format: a cold open that talks straight at the viewer (see step 3), then "[disaster] at [everyday place], do NOT [instinct]". Some videos can be a funny "can you actually do this?" question instead, such as the hog ride. US audience and US settings.
- The hog is in every video as a funny easter egg, usually calm and eating chips. The lead is the hero in the orange puffer and teal beanie.
- Never write "how many times did you spot the hog" or any hog-count line in a title, caption or description.
- Voice: ElevenLabs Liam with light acting tags. More emotion, never over the top. Do not switch voices. Since 31 December 2026 the scripts are more aggressive: tags like [shouting], [annoyed] and [laughing] are fine in small doses.
- Post straight to public.
- 61 to 75 seconds, 1080x1920, 30 fps. TikTok's rewards programme needs more than 60 seconds.
- Humour without gore. Nobody is shown injured or dead.
- Every video needs its own set, story, jokes and hog gag. Never reskin an old one: YouTube demonetises repetitive, mass-produced content.
- Free tools only. Do not use Composio for posting, only for the voice and sound effects.

## 0. Set up
Clone this branch into a work folder (`git clone -b kit https://github.com/CoolElephant24/feral-hog-videos feral-hog-videos`), attach the repo with push access (`add_repo`, access push), copy the kit into a separate folder and work there. `npm i three@0.188 esbuild`. Python needs numpy, scipy, soundfile, opencv-python-headless (`pip install --break-system-packages` whatever is missing). Quick test: copy `examples/elevator.scene.js` to `scene.js` and `examples/elevator.timing.json` to `timing.json`, run `bash build.sh && QW=540 QH=960 node cap.mjs still 1,30`, and look at `st/000.jpg`.

## 1. Pick the idea
Open `ideas.json`, take the first with `"done": false`. Check Chime's recent and upcoming posts so the same topic never goes out twice, and that this run's slot is not already filled. Mark the idea `"claimed": "<date and slot>"` and push `kit` straight away, so another run can't pick it. An idea claimed by a run that posted nothing may be used again the next day. Posts made by hand by the owner also count as posted. Prefer an idea whose setting differs from the last three videos.

## 2. Check the safety advice
Search for the advice in at least two reliable sources (government agency, fire service, manufacturer, university). If they disagree with the idea, fix the script. If the advice is not solid, skip to the next idea. People may act on these videos.

## 3. Script (about 190 to 205 words)
**Style: turned up (owner's request, 31 December 2026).** The owner wants more aggressive hooks, and the whole video a bit more unhinged and closer to what is popular right now. Still real information: the steps stay correct and easy to follow. The chaos goes around them, never into them.

**What the numbers say (31 December 2026).** TikTok viewers leave after 10 to 17 seconds on average, and only 3 to 15 percent finish. On YouTube the gas pump (77% watched) and elevator (74%) held people best and the hog DUI (56%) worst. Likely lesson from a small sample: the danger has to be crystal clear at once, and a swear alone does not hold anyone. About half the YouTube viewers are 25 to 44, so jokes must land without knowing teen slang.

**Hook.** Yell at the viewer as if they are about to do the dumb thing right now: an order, an accusation or a roast, 3 to 9 words. "PUT THE WATER DOWN!", "That's not a puddle, dumbass!", "Get back in the damn car!" It must name or show the danger by itself. Frame 0 is already mid-disaster: faces screaming, things flying, camera moving. Never open with "If...", a greeting or a calm shot. Each idea has a `cold_open`; use it or beat it. Never open two videos the same way. Roast the choice, never looks, weight, race, gender, religion, disability or any group. No threats, no "kill yourself" jokes.

**First 15 seconds.** Hook by second 2, the "do NOT" line by second 4, the biggest visual gag of the dumb choice going wrong by second 8 to 10, and at second 12 to 15 a tease for what is coming ("step two is the one everybody screws up"). A new shot about every second. No background explaining here.

**Unhinged, all the way through.** At least three of these per video, different from the last two videos:
- a hard cutaway under 2 seconds to something absurd (fake commercial, courtroom, nature documentary, text thread, one-star review)
- the disaster or an object has a face and talks trash
- the hog does something insane with total calm, and nobody mentions it
- a running joke that gets worse three times
- a sudden freeze and silence, then the worst possible reaction
- the narrator loses patience with the viewer for one line
Energy goes up, not just volume: mix yelling with deadpan, because nonstop yelling sounds fake and the owner hates fake. Use at most three shouted lines.

**Memes.** Every run spends one or two searches on what is trending this week, picks ONE meme format, and turns it into a gag of 1 to 4 seconds with our own characters. It has to be funny to someone who has never seen the meme. If nothing fits, leave it out: a forced or stale meme is worse than none. At most two slang words per video. Nothing older than about a month unless it is a classic. Never use trending audio or songs, real people's names, faces or voices, characters from films, shows, anime or games, brand logos, politics, tragedies, or memes that mock a group. Log the meme used in `ideas.json` as `"meme"` and don't use one twice within two weeks.
Checked 31 December 2026, good until about 14 January 2027: a chubby pet insisting it isn't fat, it's fluffy (made for the hog); "2027 is my year" falling apart at once, and "I'm locking in" by someone who clearly isn't; "what's your wish for 2027?"; boss versus new guy skits; a phone app asking for insane permissions; "we're keeping you niche" comments; "in my hood, everybody has one except me".

**Swearing.** Mild swears are fine and help the tone: up to three in a video ("shit", "damn", "ass", "dumbass", "hell", "pissed off"), one of them may be in the hook. Not needed in every video. No f-word, no slurs. Say it out loud but show "shit" as "sh*t" in the caption, because the opening frame can become the thumbnail. Never swear in a title, description, TikTok caption or hashtag: YouTube limits ads for that.

**Steps stay clean.** Say each real step once in plain words with the matching picture, and put the joke after it, not inside it. Never let a joke read as the opposite advice.

**Drunk or high topics.** TikTok keeps videos that show heavy drinking or talk about drugs out of the For You feed. So the character is already drunk (wobbly, dizzy face): never show drinking, bottles or drugs. Skip "high" topics. Adults only, and the joke always lands on "get a ride".

**Order.** Hook, "do NOT" line, what goes wrong if you do it (biggest visual gag), tease, one short line on why the instinct feels right, the real steps as "One. Two. Three.", a second common mistake with a "Don't!" beat, a four-part recap, and an ending ("Because remember...") that runs straight back into the first line. Short sentences, a joke every 4 to 5 seconds, spoken English.

## 4. Voice and sound effects
`COMPOSIO_MULTI_EXECUTE_TOOL` with `sync_response_to_workbench: true` and `_save_result_to_file: true`:
- `ELEVENLABS_SYNTHESIZE_TIMESTAMPED_SPEECH`: voice_id `TX3LPaxmHKxFdv7VOQHJ`, model_id `eleven_v3`, output_format `mp3_44100_128`, seed 21, voice_settings `{stability 0.5, similarity_boost 0.8, use_speaker_boost true}`. Tags such as [urgent] [amused] [excited] [deadpan] [serious] [relieved] [playful], about one every one or two sentences.
- `ELEVENLABS_GENERATE_SOUND_EFFECTS` (text, duration_seconds, prompt_influence) for 3 to 5 effects the video needs.

This workspace can't download from Composio, so bring the audio over as text. In `COMPOSIO_REMOTE_WORKBENCH`:
```python
import glob,subprocess,base64,json,os
try: import imageio_ffmpeg
except ImportError: subprocess.run("pip install -q imageio-ffmpeg",shell=True); import imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe()
sh=lambda c: print((lambda r:(r.stdout+r.stderr)[-1500:])(subprocess.run(c,shell=True,capture_output=True,text=True)))
def ch(i): print('@@'+B64[i*39500:(i+1)*39500]+'@@')
F=max(glob.glob('/mnt/files/mex/*.json'),key=os.path.getmtime); d=json.load(open(F)); sh("rm -rf /tmp/q; mkdir -p /tmp/q/e")
nm=['voice','sfx1','sfx2']   # same order as the tools in the call
for n,r in zip(nm,d['results']):
    x=r['response']; print(n,x.get('successful'),str(x.get('error'))[:200])
    if n=='voice': open('/tmp/q/voice.mp3','wb').write(base64.b64decode(x['data']['audio_base64'])); json.dump(x['data']['alignment'],open('/tmp/q/e/align.json','w'))
    else: sh(f"curl -s -o /tmp/q/{n}.mp3 '{x['data']['file']['s3url']}'")
    sh(f"{FF} -v error -y -i /tmp/q/{n}.mp3 -ac 1 -c:a libopus -b:a {34 if n=='voice' else 32}k /tmp/q/e/{n}.ogg")
sh("cd /tmp/q && tar cf - e | xz -9 > q.txz; md5sum q.txz")
B64=base64.b64encode(open('/tmp/q/q.txz','rb').read()).decode(); print(-(-len(B64)//39500),'chunks')
```
Then call `ch(0)`, `ch(1)` ... each in its own call with `_save_result_to_file: true`, and rebuild here: `python3 join2.py <chunks> q.txz && md5sum q.txz && tar xf q.txz`. The md5 must match. Move the new effects from `e/` to `sfx/`, keeping `e/voice.ogg` and `e/align.json`.

`python3 prep.py 64` trims pauses to a 64-second read and writes `voice.wav` and `timing.json`. It snaps words to the real speech onsets; use the times it prints.

Then get exact word times with forced alignment (since 1 January 2027, replaces fixing times by hand): `pip install --break-system-packages pocketsphinx`, `python3 align.py 2>&1 | grep -v INFO`, and `python3 settime.py` to write them to `timing.json` and trim the tail. Words it calls "missing" need a line with their sounds in `align.py` (see `brenda`, `clingy`).

## 5. Scene
`engine.js` holds the renderer, characters, faces, hog, effects, camera easing, whip-pans, captions and stickers. Do not redraw those. Write a new `scene.js`; `examples/elevator.scene.js` shows the whole pattern (set, props, `base(t)`, poses, shots, `start()`), and `examples/gas-pump.scene.js` has an outdoor set with cars, buildings and snow to borrow from.
- `shot(cue('phrase')-D,'whip'|'cut',[[u,[camera],[look at],fov,ease],...],(s,u,d,t)=>{...},{still:1})`. s = seconds into the shot, u = 0 to 1, t = video time.
- About 35 to 42 shots, one every 1 to 2 seconds. Every camera move uses an ease (smooth, settle, snap, slow, io), never linear.
- Heads sit at y about 1.5. The caption covers a band 12% below centre: keep faces and the key action above it.
- Overlays: `ov.tag`, `ov.badge`, `ov.flash`, `ov.shake`, `ov.draw=X=>mark(X,true|false,k)`, `ov.sun` for the light direction.
- The last shot must end on the same pose and camera as frame 0.
- `cue()` needs the words as spoken, without punctuation.

Bundle with `bash build.sh`. Playwright's Chromium is already in the workspace (see `cap.mjs`).

## 6. Look before rendering
`QW=540 QH=960 node cap.mjs still mid 2` then `python3 sheet.py 20`, and open every `sh*.jpg`. Fix: faces dark or covered by props or captions, body parts cut off, things floating or poking through, camera inside a wall, hog missing, shots that don't read in one glance. Repeat until clean, then check frame 0 against the last frame.

## 7. Render
```
N = floor(dur*30); write jobs.txt as "start end seg/NN.mp4", about 14 parts
nohup xargs -a jobs.txt -P 2 -L 1 node cap.mjs seg > render.log 2>&1 &
```
Runs 10 to 20 minutes. Do not touch `bundle.js` meanwhile; wait in the foreground with sleeps under 10 minutes. Meanwhile write `cues.py` and run `node shots.mjs && python3 mix.py`. Then `bash finish.sh <name>` joins, normalises to -14 LUFS, makes `<name>.mp4` under 50 MB (Chime's limit) and runs the frame check. Look at its contact sheets `f0.jpg` and `f1.jpg`.

Must be true before posting: 1080x1920, 30 fps, 61 to 75 s, no duplicate frames outside the still "Don't" shot, about -14 LUFS, under 50 MB, contact sheets look right.

## 8. Post

**Both channels go public the same day at the same time (owner's request, 28 December 2026).** Chime shares one daily pool of YouTube uploads between all its users; it ran out by 4 PM Denver on 28 December, and it refills at midnight Pacific (1 AM Denver). So the runs happen at night: YouTube uploads privately as soon as the video is ready, while the pool is fresh, and turns public at the minute TikTok posts.

| This run | YouTube | TikTok `local_datetime` |
|---|---|---|
| 1:41 AM | `post_now` with `publish_at` today 13:00 | today 13:00 |
| 3:41 AM | `post_now` with `publish_at` today 16:00 | today 16:00 |
| 5:41 AM | `post_now` with `publish_at` today 19:00 | today 19:00 |

If a run is so late that its slot has passed or is under 15 minutes away, use the next free hour before 21:00 for both. If YouTube is held because "YouTube is busy", keep TikTok at its slot, move the held post with `edit_post` to 01:10 AM tomorrow with `publish_at` tomorrow 10:00, and tell the owner. Never make a second post for the same video.

1. Put the video alone on the `videos` branch (it only hands the file to Chime): `bash push_video.sh <name> <repo folder>`. It replaces the previous day's file, so the repo stays small. Link: `https://raw.githubusercontent.com/CoolElephant24/feral-hog-videos/videos/<name>.mp4`
2. Channel YouTube: Chime `post_now` with the `publish_at` from the table above: title under 70 characters, `text` = description, `privacy: "public"`, `made_for_kids: false`, media = the link, and an `idempotency_key`.
3. Channel TikTok: `schedule_post` with the time from the table above: `text` = caption with 4 or 5 hashtags, same link, `tiktok: {who_can_see:"everyone", comments:true, duet:true, stitch:true, ai_generated:true, promotes:"none"}`, and its own `idempotency_key`.
4. If a reply is slow or says it is still posting, check `get_status`. Never call `post_now` twice for the same video and channel until `get_status` and `list_posts` show it did not go out.
5. Confirm that YouTube has uploaded and goes public at the slot time, and that TikTok is scheduled for the same time. Log both links later, when a run sees them live.

Description: one line repeating the hook, the real steps in short lines, a note that official advice comes first (for law topics: "laws vary by state, not legal advice"), then 3 to 5 hashtags. No hog-count line.

## 9. Save
The 1:41 AM run also reads Chime's `get_insights` for YouTube and TikTok (7 days) and adds one dated line to `stats.md`: the best and worst video by percent watched, what their hooks were, and what to try next. Read `stats.md` before writing a script.

On the `kit` branch (`git pull --rebase` first, another run may have pushed): set the idea to `"done": true` with the date and both links, save the scene as `examples/<name>.scene.js`, commit and push. Add a line to "Lessons" if something went wrong and got solved. When fewer than 9 ideas are left, add 10 new ones in the same format, scored on hook, US money and visual.

## Lessons
- Roof, ceiling, cables: turn `castShadow` off, or faces go dark.
- Floating papers and drops in front of a face look like bugs. Keep props beside or behind people.
- `hog.put()` resets only position and yaw; reset `rotation.z` yourself after flipping the hog.
- Flames look flat and red unless the outer layers are BackSide (already in the engine).
- `eleven_v3` word times can be off by half a second; `prep.py` corrects them.
- In `scene.js`, `c` is reused by every shot, so never read `c` inside a shot's draw function: it holds the last shot's time. Use `cue('phrase')-t+s`, or a `const` worked out before the shot.
- `join2.py` finds the saved chunks in both known tool-results folders. Always check the md5.
- A rider hides behind a horse seen head-on: turn the horse to about 0.9 and turn the rider's head back to the camera.
- Censor a swear in `timing.json` after `prep.py` ("shit!" to "sh*t!").
- [serious] lines are read quietly and loud effects buried them. `mix.py` now lifts quiet phrases and dips effects under the voice; still keep crashes at .3 to .4 when someone is talking over them.
- People inside a car: turn the car nose-on to the camera (within about 0.4 rad), camera slightly above, roof `castShadow` off, or pillars hide the faces.
- Aim the camera low (look y about 0.7 to 0.8) when the hog is the subject, so its eyes sit above the caption.
- Straight-sided flat-top cylinders read as desert buttes; waisted ones look like cooling towers.
- Chime's shared YouTube quota can run out in the afternoon: upload at night with `publish_at` (see step 8).
- Never use the shared `c` inside a draw function, `dt('word',c)` included: wrap `shot` so it sets `c` back to that shot's own start (see `examples/plane-water-landing.scene.js`).
- Two round balloons on a chest look like something else. Build inflated vests from stacked sideways tubes.
- An airplane only fits a vertical frame seen from the front quarter, about 25 degrees off its nose.
- Ceilings turn brown under the hemisphere light: use `B()` (unlit) for them.
- `cue('yes')` finds the first match in the whole script, not in the shot. For repeated words pass the index or a longer phrase, or recap marks pop up early.
- Audio chunks can be fetched in parallel: print `'#<i>@@'+chunk+'@@'` and rebuild with `python3 join3.py <count> q.txz`.
- Start the render with `setsid nohup ... < /dev/null &` in a call of its own. A command that times out kills the render with it.
- When the hog sits in a chair, put the chair closer to the camera than the hero, so its face lands under the caption and not behind it.
- Gas advice: sources disagree on opening windows (FDNY says open, National Grid and Indiana say don't), so leave windows out.
- The vertical frame is narrow: two characters side by side need to stand within about 1.4 units of each other, with the camera 6 units back. Lower the look-at point (about y 0.6 to 0.9) to lift faces above the caption.
- A prop held in a tilted hand: copy the arm's quaternion, invert it and give it to the prop, so signs stay upright. Hold signs at waist height or they hide the face.
- `dt('biggest',c,1)`: words that also appear earlier in the script need the index inside a shot too, or overlays show from the first frame.
- Tsunami advice (checked 29 December 2026 with Ready.gov, weather.gov, Cal OES): leave without waiting for a warning, 100 ft up or 1 mile inland, on foot if possible, first wave may not be the biggest, stay out until officials say it's safe. The sea does not always pull back first.
- Keep the camera well inside handrails and posts: during a whip-pan they fill the lens as a white flash. A big number in the `dup.py` jumps list (over 100) usually means that. Fix the shot, re-render only its segment, run `finish.sh` again.
- Scales and offsets set inside one shot leak into later shots, and a segment render starts fresh, so stills and video can differ. Reset every scale you touch in `base()` (see `examples/power-line-car.scene.js`).
- A small last audio chunk is printed inline instead of saved to a file: pad it, `print('#14@@'+chunk+'@@'+' '*39000)`, and `join3.py` finds it.
- After `prep.py`, merge "nine one one" to "911" in `timing.json` so the caption and `cue('911')` read well.
- Seat the hog in a car high enough to show the snout, with its snack to the side, not in front of its face.
- Downed line advice (checked 29 December 2026 with OSHA, ESFI, California PUC, Tucson Electric Power): stay in the car, call 911, others 35 ft back, out only for fire or smoke, jump clear with feet together, never touch car and ground at once, shuffle without lifting the feet. OSHA, ESFI and the PUC say shuffle; TEP also allows hopping.
- Ice advice (checked 30 December 2026 with Minnesota DNR and North Dakota Game and Fish): control your breathing, keep winter clothes on, turn back the way you came, arms on the ice and kick, roll away without standing, get warm, get medical care. Others: call 911, reach or throw, don't run out. 4 inches of clear ice minimum on foot, and ice is never 100% safe.
- Water in a flat surface: cut real holes in the ground sheet (`sheet()` in `examples/frozen-lake.scene.js`) over one opaque water plane. It hides the body below the waterline for free.
- Spray: droplets about .03 radius, skipped in front of the face (`faceX`), and breath or steam puffs beside the mouth, never over it.
- `lie()` in the same scene lays a character down prone, pitched or rolling. For prone faces use `head.rotation.x=-1.25`, a camera nearly straight ahead and a look-at y around 0.
- Before the render, compare voice against effects and music for every word (`bal.py`); lower effects that land on a word instead of between words.
- `join3.py` now accepts a padded last chunk that got cut off.
- Microwave advice (checked 30 December 2026 with USFA, NIH, Oregon State Fire Marshal, Illinois Extension): door shut, turn it off, unplug only if safe, don't open until the fire is completely out, if it doesn't go out get out and call 911, have it checked by a pro before using it again.
- Two-shots next to a prop on a counter: hero at x about .6, camera at least 2 units back (z about 2) and looking at x about .1, or the hero gets cut off at the right edge. The hog fits fully in frame at z about -.95.
- `blaze()` in `examples/microwave-fire.scene.js` is the fire as a character with a face. Its face sits low, so look at y about .5 to .7 to lift it above the caption.
- Plain studio backgrounds go blank during a whip-pan and count as duplicate frames: turn on `cyc.ray`.
- Tornado advice (checked 30 December 2026 with Ready.gov, CDC, NWS Norman, NSSL): never under an overpass; drive out of its path at a right angle only if it is far off and traffic is light, never race it; best is a sturdy building, lowest floor, inside room; last resort is parked out of the traffic lanes, belted, head below the windows and covered, or flat in ground clearly lower than the road. No spot in a car is truly safe, so say that in the description.
- `prep.py` can hang a pause on the wrong side of a short word, so a caption shows about 0.3 s early. Before the render, list the words whose start lies in silence (RMS under -45 dB for 80 ms or more) and move them in `timing.json`.
- Indoor sets: make side walls and floor run at least 20 units toward and past the camera, or a whip-pan shows a dark gap.
- Patch `scene.js` with a script that stops on a missed match, and look at a still before re-rendering a segment.
- `mix.py` takes over a minute while the render runs: give the command a long timeout.
- `examples/tornado-highway.scene.js` has a hollow minivan with a cutaway door (`duck()`), a stacked-disc tornado with faces (`twist()`), wind streaks (`gust()`), an overpass, a ditch and Gary the pigeon. Gary was this video's guest: give the next one its own co-star.
- Stuck roller coaster advice (checked 31 December 2026 with Indiana Department of Homeland Security, New York State Department of Labor, Hong Kong EMSD, Thorpe Park): stay seated, keep the restraint on, hands and feet inside, wait for the ride to start again or for staff to give instructions. A stop is often an automatic safety measure.
- `sil.py` lists words that start in silence and all pauses. Run it after `prep.py`, move those words in `timing.json`, and keep the start times rising. It misses words with a decaying tail, so also compare each pause end with the next word.
- `cue()` drops hyphens: "flip-flops" is `flipflops`, "eighty-one" is `eightyone`.
- Ribbons and scarves on a curve: the three axes must be right-handed (width = tangent x normal), or the pieces turn into slanted fins.
- `examples/coaster-stops.scene.js` has a track with a tabulated path (`at(s)`), a train that follows it (`train(s0)`), riders fixed to a car (`on()`), a park 42 units below, a camera that travels with the train (`follow()`) and photos the scene takes of itself (`RT()`). Doris the knitting grandma was this video's guest: give the next one its own co-star.
- Car in water advice (checked 31 December 2026 with University of Manitoba's Gordon Giesbrecht via NPR, AAA, Manitoba Public Insurance, Kids and Car Safety): seat belts off, window down at once, get out, children first, about one minute. No phone call first, don't open the door, don't wait for the car to fill. If the window is dead, hit a side window near a corner with an escape tool; the windshield is laminated, and so are some newer side windows.
- `prep.py` leaves the word before a long pause too late ("Down." sat 0.3 s after the sound). Compare every pause end from `sil.py` with the nearest word start, not only the words it lists.
- Quotation marks in the script end up in `timing.json` and stop the caption from splitting after the full stop. Strip them after `prep.py`.
- Sounds with a late peak (click, squeak, splash) play late with `at()`. Cut them to just before the peak first: see `tr()` in `examples/car-in-lake.cues.py`.
- `examples/car-in-lake.scene.js` has a lake cut open like an aquarium (`wet(t,height,cut)`), a dry cabin below the waterline (a depth-only lid, `LID`, plus `WALL`), a hollow hatchback with a sliding window (`inOpen()`), a lake bed (`bed()`), a swan boat (`swan()`) and the Lake as a character. Phil the catfish was this video's guest: give the next one its own co-star.
- Nothing may dangle between a character's legs, not even a tie.
- Firework dud advice (checked 31 December 2026 with CPSC, Wisconsin DHS, Texas A&M Forest Service): never relight, wait at least 20 minutes, then soak it in water; never lean over a firework. Pennsylvania's fire commissioner says 5 to 10 minutes, so keep the longer 20.
- A date-tied idea (New Year's Eve fireworks) may be added to `ideas.json` and jump the queue on its day. Claim it like any other.
- Leaning over something: turn the character about 1 rad and film from the front (`LEAN()` in `examples/firework-dud.scene.js`), or the hat hides the face.
- After a cartoon blast use a few soot smudges, never a fully darkened face.
- Shots under 0.7 s: use 'cut' for them and for the next shot, or whip-pans eat the whole shot.
- A background banner at the height of tags and labels makes both unreadable: hide it in those shots.
- `examples/firework-dud.scene.js` has a night cul-de-sac with string lights, far fireworks (`far(t)`), a near burst (`burst()`), a firework tube with a face (`TB`), a cutaway with a burning fuse (`CUT.burn()`), a hose jet, a bucket, a TV-frame overlay, a corgi, firefighters and a space set. Uncle Rick was this video's guest: give the next one its own co-star.
- Black bear advice (checked 1 January 2027 with the National Park Service, BearWise, Minnesota DNR, Great Smoky Mountains): don't run (they do 30 mph), stay together and look big, talk low and calm, back away slowly facing it, leave it a way out, get loud from a safe distance, stand your ground and use bear spray if it comes closer, fight back at the face and muzzle if it attacks, never play dead. Grizzlies differ, so say "black bear" on screen. Food in a locked car or bear canister, never in the tent.
- A bear or any round character with both paws on its chest looks like something else. Keep the arms down, waving or holding a prop.
- Visibility set to false inside one shot (legs in a sleeping bag) leaks into later shots: switch it back on in `base()`.
- Someone lying on their back: camera high (y about 4 to 5), look-at point near the floor, so the face lands above the caption.
- Chaser and runner only read when side by side in the frame: runner at x .5, chaser at x -.5 and about 2 units behind, never in one line with the camera.
- `examples/bear-in-tent.scene.js` has a pine forest camp, an open tent (`TENT`, `wide()`, `DECO`), a bear with moods that stands, sits and runs (`BR`, `BQ`, `GZ` the grizzly), pants that run off on their own (`PN`), a fluff suit, a hot dog bun, a snail, a radio booth, a drum kit, a boxing ring, a car with an open trunk, sleeping bags, a beach and a ray studio for cutaways (`studio()`). Brenda the bear was this video's guest: give the next one its own co-star.
- Vending machine advice (checked 1 January 2027 with the CPSC, vending.com, vending-machines.ie, campus vending services): never shake, rock or tilt it; 600 to over 1,000 pounds and top-heavy; CPSC counted at least 37 deaths and 113 injuries from 1978 to 1995; call the number on the front or side with the machine number and location; people who reach inside get stuck and need firefighters.
- Beat of silence after a crash: cut the voice at the pause and insert half a second, then shift the later words (`examples/vending-machine.fixt.py`, which also merges spoken years and numbers into digits for the captions). Write numbers as separate words without hyphens in the voice text, or `align.py` can't find them.
- Something happening at knee height (arm in a slot): look-at y about .55 with the camera 5 to 6 units back lifts it above the caption.
- `examples/vending-machine.scene.js` has a bowling alley (carpet lobby, lanes, neon, score screens), a hollow vending machine with a face, moods, stretchy arms and tilt pivots (`VN`: `tilt()`, `side()`, `mood()`, `reach()`), the hog living inside it (`hogIn()`), bowling pins with feelings (`mkPin()`), a seesaw, a news desk, a mugshot wall, a fire truck, a rodeo and speech bubbles (`bubble()`). Vince the vending machine and the widowed pin were this video's guests: give the next one its own co-star.
- Blizzard car advice (checked 1 January 2027 with the National Weather Service, NWS Marquette, Mass.gov, Maine Emergency Management): stay in the car, call 911, clear the exhaust pipe before running the engine, about 10 minutes of heat an hour with a window slightly open, bright cloth on the antenna, no pushing or hard shoveling (heart attack risk). Maine allows leaving only if you know exactly where you are and how far help is.
- `cyl()` takes only four arguments, so it always closes the ends. For an open pipe use `new THREE.CylinderGeometry(r,r,h,n,1,true)`.
- Light cones from headlights cut the ground as pale discs: leave them off on snow.
- `examples/blizzard-highway.fixt.py` inserts a beat of silence before a word and moves words that start inside a pause to the end of that pause. Run it after `settime.py`.
- People in a car: look-at y about 1.4 keeps faces above the caption.
- `examples/blizzard-highway.scene.js` has a snowy highway with pines and a guardrail, falling snow that keeps clear of the face (`snow()`, set per shot with `sn`), a whiteout dial (`white(k)`), the Blizzard as a giant cloud with a face and hands (`BZ`), a hollow red wagon (`CP()`, `seat()`, `rear()`), an exhaust pipe with a face (`CB.ep`), the hog's hot tub on the roof (`tub()`), carbon monoxide as a see-through ghost in sunglasses (`CO`), a waving cloth (`cloth()`), a room with a 2027 door, a heart at the gym and a snow plow (`plow()`). Doug the melting snowman was this video's guest: give the next one its own co-star.
- On 1 January 2027 Chime's shared YouTube uploads were already used up at 6:13 AM Denver, for the 5:41 AM run. It is not only an afternoon problem: check the post a few minutes after `post_now`, because it first says "publishing" and only then turns to "held".
- Grease fire advice (checked 2 January 2027 with Cambridge Fire Department, University of Illinois Extension, FireRescue1, BYU-Idaho Safety): oven mitt, slide a metal lid or cookie sheet over the pan, burner off, don't move the pan, leave it covered until completely cool, never water or flour. Won't go out: leave, close the door, call 911.
- Two characters behind a counter: the near hand holds the prop out to the side, the far arm goes up. Reaching across with both arms hides the face. A camera at x about -.3 also keeps the hog's table in view.
- Lower the look-at point in one place: the `ADJ` table in `examples/grease-fire.scene.js` shifts any shot's framing by its cue, no need to edit the shot.
- Before rendering, check every `dt('word')` index against the whole script, not the shot: a mark or label that is already there in the first still means the cue matched an earlier word.
- Fire on a ceiling: a flat flame texture plus flames hanging from it (`CFIRE`), not a few upside-down `Fire` groups.
- `examples/grease-fire.scene.js` has a kitchen with an island stove (knobs that turn, a gas burner, `burn()`), a skillet (`PAN`), the grease fire as a 50s greaser with a flame pompadour (`grease()`, breaded with `flour:1`), a pan cut open (`CUT`), the world under a lid (`UND`), a house front with a door that slams (`OUT`), a kindergarten (`CLS`), a park (`PRK`) and the hog as a restaurant critic (`critic()`). Walter the water glass, Sid the lid and the raw drumstick were this video's guests: give the next one its own co-star.
- Lightning advice (checked 2 January 2027 with the National Weather Service, CDC, NOAA JetStream, National Park Service): real building first, else a hard-top car with the windows closed; golf carts, rain shelters, sheds and trees are not safe; wait 30 minutes after the last thunder; lightning can hit 10 miles from the rain; never lie flat; hair standing on end means a strike is close, so move. Lightning can jump sideways from a tree to a person (side flash).
- Long thunder buries the words after it: cut it to .4 to .7 s and keep it at .1 to .2 under speech, full volume only in a pause. Check with `bal.py`.
- In `cues.py`, never use `v`, `e`, `N`, `D`, `mu` or `T` as your own variable: `mix.py` needs them and fails afterwards.
- A white flash that stays at full for more than a frame counts as duplicate frames: let it reach 1 only right at the cut. Keep the flash in frame 0 under .1, or the thumbnail looks washed out.
- People in a car or cart: scale them to about .85 so the beanie stays under the roof.
- `examples/lightning-golf.fixt.py` inserts several beats of silence at once (`GAPS`).
- `examples/lightning-golf.scene.js` has a golf course with storm and sunny weather (`course()`, `rain()` stays behind the characters), static hair for hero and hog (`hairUp()`, `hogHair()`, grows through the video), lightning as a character (`bo()`), strikes (`zap()`), a dating app phone, a rain hut that collapses, a car with a working side window, a golf cart, a lawn chair with a steering wheel, a pond, a clubhouse inside and out, nachos, a strike counter and an ins and outs board. Trevor the tree and Lightning were this video's guests: give the next one its own co-star.
- Bee advice (checked 2 January 2027 with USDA ARS, Texas A&M, Miami-Dade Fire Rescue, University of Arizona, University of Illinois BeeSpotter): run straight for shelter, no zigzags, pull your shirt over your face but keep your eyes clear, house or car with everything shut (a few bees get in, that's fine), never water because they wait for you to come up for air, don't swat (a crushed bee smells like an alarm to the others), scrape stingers out fast, medical care for more than about 15 stings, 911 for trouble breathing. Arizona says swatting the few that got inside is okay, so keep the "don't" about being outside.
- `examples/bees-swarm.scene.js` has thousands of instanced bees (`bee()`), a swarm with a face (`swarm()`, moods in `SF`), bees that spell words (`spell()`), big bees with hat, snorkel, crown or sunglasses (`big()`), bees that slowly cover the hog (`hogBees(1..4)`), a backyard party with bunting, a pinata and a hive, a flat pool on the lawn (`PL`) and a pool cut open (`AQ`, water line `WY`), a cake that splits in two, a shirt pulled over the face (`shirt()`), a living room with a sliding glass door (`room()`, `door()`), bingo cards (`mkCard()`) and an arm with a stinger. Kevin the bee was this video's guest: give the next one its own co-star.
- A camera above the lawn can't see the water in the cut-open pool: the lawn covers it. Use the flat pool for shots from above.
- The caption stays up during a beat of silence: aim the camera lower there too, or it sits on the face.
- Names with an n-tilde work: write "piñata" in the voice text and in `cue()`, and add the word without the n-tilde letter (`piata`) to `align.py`.
