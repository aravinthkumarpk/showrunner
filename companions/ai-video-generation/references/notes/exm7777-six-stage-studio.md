# EXM7777, "How to build an AI video studio in Claude Code"

Tier A, practitioner with a shipped film. Six-stage pipeline built on Higgsfield plus Claude Code
plus Seedance 2.0.

## The thesis

Cheap generation did not make good video easy, it moved the whole job into taste. The human owns
selection, the agent owns throughput. No one has shown a watchable film made end to end by an agent
with no human picking shots.

## Stage 1, style contract

- Do not describe moods from imagination, extract them from 5 to 10 real film stills that already
  carry the feeling. Sources named: frameset.app, shotdeck.com, fancaps.net, savee.com, cosmos.so,
  eyecannndy.com.
- Feed each still to a vision model, have it name lens feel, lighting direction and source, palette,
  grain, contrast, blocking, atmosphere, era markers.
- Output is ONE locked paragraph pasted word for word into every image and video prompt on the project.
- "cinematic" alone is the single most wasted word in AI video. Reinforcement pairs land instead:
  "motivated warm lighting, 35mm grain, shallow depth of field, lifted blacks".
- Skip stage 1 and every later stage produces beautiful footage of nothing in particular.

## Stage 2, frames before motion

- Never generate video from imagination. Generate stills until the frame is right, then animate the winner.
- Run the same shot brief through several image models side by side with the style contract attached.
- Lock a reference sheet per character: front, three-quarter, profile, each CROPPED SEPARATELY, because
  grids confuse video models into reading panels as different people. Separate sheet per wardrobe or
  state change. Multi-angle sheets per location.
- Three frame rules: objects hold emotion better than faces (faces drift, objects lock); one impossible
  thing in one normal place stops a scroll; give the character a cost (a figure walking is footage, a
  figure limping toward something is a story).

## Stage 3, prompt rules (the highest-value block)

- One verb per shot. "he turns" generates. "he turns, walks forward, reaches out and speaks" collapses.
- Five small actions land better than one adjective. "blank stare, slow blink, sips coffee, looks up"
  reads as a person. "he looks confused" reads as a stock photo.
- Subject movement and camera movement always get SEPARATE SENTENCES. One clause carrying both is how
  you get shaky nonsense.
- Text-to-video prompts run 120 to 280 words. Image-to-video prompts stay UNDER 80 words, because past
  that the text starts fighting the image and the character drifts.
- Constraints stay positive. "stable picture, sharp clarity" works, "no blur, no shaking" gets ignored.
- Consistency comes from repeated reference images and repeated language, never from seeds or luck.
- One locked prompt template, same field order every shot: scene context, references, blocking, camera,
  lighting, audio, style locks.

## Stage 4, motion grammar

- Shots are isolated 3 to 5 second clips. A minute of film is 12 to 16 of them. Shot isolation is also
  the consistency cheat: identity drift shows past 30 seconds of continuous scene, isolated beats never
  get there.
- Named failure: figures standing frozen while the camera drifts past them. Clips that technically moved
  and visibly did nothing.
- The fix is a three-part grammar in every image-to-video prompt: (1) a named camera move, (2) an in-scene
  event, something HAPPENS inside the five seconds, (3) an explicit "no frozen figures".
- Worked example: "slow dolly in, cinematic" gives a still image that drifts. "slow dolly in as the sail
  tears loose and the crew scrambles to catch it" gives a film.
- Chain shots: last frame of shot N becomes the reference frame of shot N+1, so continuity carries
  without reloading character sheets.
- Time-code the climax inside one generation: [0-4s] wide static, [4-8s] push-in, [8-12s] close-up at
  the peak, [12-15s] the reveal. You direct cuts inside a single clip.

## Stage 5, fleet discipline

- 3 to 4 candidates per shot, then change ONE variable per pass: the camera, the lighting, or the speed.
  Never a full rewrite. A fail you changed five things on teaches you nothing.
- Respect concurrency. Check active jobs, submit only when a slot frees. A throttled agent finishes
  overnight, a naive loop dies on rate limits in an hour.
- Log every generation: prompt, model, result, kept or killed. The production becomes a database and
  run two starts from everything run one learned.

## Stage 6, assembly

- MUSIC FIRST. Brief the score against the cut's emotional arc in MOVEMENTS, not moods: build, peak,
  quiet, resolve. Generate in one pass, then trim the cut to the score.
- The cut is a text file: one line per clip with duration and an audio flag, rendered by ffmpeg.
- Per-clip generated audio gets muted exactly where it collides with the score, kept where it adds realism.
  Worked example: a generated shout was muted because it fought the strings, sea ambience two rows later
  stayed live.
- Resolution ladder: 720p while exploring, 1080p for keepers, 4K only for the final master. Stop at the
  lowest resolution that answers the question you are asking.
- Upscale ONCE, at the end, on the finished cut, never on individual clips.
- Final pass is pure honesty: any clip where you would check your phone gets deleted, whatever it cost.
