# Method: the production loop, end to end

Provenance tags: `[n sources]` means n independent sources assert it. `[lab]` a model vendor's own
guide. `[maker]` a practitioner with a shipped result. `[ours]` Film B evidence (the author's abandoned generated film).

---

## Stage 0. Decide what is being made, and budget the retries

- One high-exposure PILOT clip before any batch. Expand to a scene, then an episode. [lab+maker, 2 sources:
  short-drama-production rule 5, EXM7777 stage 5]
- Batch size 1 to 3 episodes at the script, director and storyboard layers. [short-drama-production]
- Aspect ratio is decided ONCE. Changing it expires every non-source artefact. [short-drama-production rule 6]
- Write down the retry budget per shot before submitting. We shipped a broken frame 5 because the budget
  ran out after the fact. [ours]
- Validate every parameter locally against the documented allowed set before submitting. On Veo,
  `resolution` and `aspectRatio` fail synchronously and cost nothing, but `durationSeconds` and
  `personGeneration` are validated INSIDE the operation, so a bad probe starts real paid work. [ours]

## Stage 1. Style contract

- Do not invent a mood. Extract it from 5 to 10 real stills that already carry the feeling, using a
  vision model to name lens feel, lighting direction and source, palette, grain, contrast, blocking,
  atmosphere, era markers. [maker: EXM7777]
- The output is ONE locked paragraph pasted verbatim into every image and video prompt on the project.
  Consistency comes from repeated language and repeated reference images, never from seeds. [2 sources:
  EXM7777, Higgsfield]
- The style phrase must be byte-identical across the whole production. This is a gate in the Chinese
  pipeline: differing style phrases mean the art style drifts between frames. [short-drama-production]
- "cinematic" alone is the most wasted word in AI video. Every guide in the corpus says the same thing
  in different words. Use reinforcement pairs: "motivated warm lighting, 35mm grain, shallow depth of
  field, lifted blacks". [3 sources: EXM7777, MiniMax H3 ("prefer concrete detail over abstract words
  like cinematic or beautiful"), shuohao novel-art ("patched boat canopy is an anchor, an aged
  atmosphere is an adjective")]
- Characters and environments must use the SAME style preset, taken as a whole block (render, surface,
  lighting, negative, tags), never mixed. [shuohao novel-characters, novel-art]

## Stage 2. Bibles: characters, locations, props

- Environments and characters are two separate asset layers. A person inside an environment reference
  image destroys environment consistency, so scene sheets contain NO PEOPLE. [shuohao novel-art]
- Character sheet: front, three-quarter, profile, each CROPPED SEPARATELY. Grids confuse video models
  into reading panels as different people. [EXM7777]
- 3 to 5 consistency anchors per location, each drawable, recognisable and checkable by a reviewer.
  [shuohao novel-art]
- Lighting states are RE-GENERATIONS, not re-lights. Write a complete prompt per state, and derive the
  needed states backwards from the episodes rather than writing the full set. [shuohao novel-art]
- Prefer a VARIANT of an existing location (mother-scene image passed in as reference) over a new
  location. [shuohao novel-art]
- Narrative props only, typically 3 to 8. Each needs state variants (closed and open are two reference
  images), a SCALE PHRASE in the prompt because models draw hand props at furniture size, a pure white
  background so it can be cut out, and NO HANDS in the sheet. [shuohao novel-art]
- Specify anchors by FRAME POSITION, not by the subject's handedness. Models read "right" as frame
  right. Our mole side was unstable between two sheets for exactly this reason. [ours]
- Put the anchor sentence FIRST in the prompt. Moving it to the front is what fixed our two-earring
  portrait, with nothing else changed. [ours]
- Identity transfers through a REFERENCE IMAGE, not through description. Our full-body take 1 was a
  different face; take 2 with the approved headshot attached as reference matched. [ours]

## Stage 3. Script and beats

- Script owns the drama, storyboard owns the shooting. No shot numbers at the script layer, because
  dialogue gets rewritten constantly and binding it to shots forces a re-storyboard on every line change.
  [shuohao novel-script]
- Dialogue is STRUCTURED DATA, not prose: one record per line (speaker, text, delivery), one record per
  action beat. This is what feeds TTS line by line and what makes duration checkable. [shuohao novel-script]
- Duration is COMPUTED, not estimated. Chinese pipeline: dialogue 4.5 characters per second, action
  2.5 s per beat, roughly 50 beats for a three-minute episode, episode total within plus or minus 15
  percent of target. Ours: line duration must be under (shot length minus 0.3 s), checked per line
  against a headroom column before acceptance. [2 sources: shuohao novel-script, ours]
- Over budget, cut ACTION beats before compressing dialogue. Under budget, add conflict, not pleasantries.
  [shuohao novel-script]
- Every scene needs at least one ACTION beat. An all-dialogue scene is a radio play and gives the
  generator nothing to render. [shuohao novel-script]
- **Write only COMMON actions.** Actions a model has seen ten million times (shouldering a load,
  unloading, sitting down) generate. Precise or unusual actions (parrying with a pole, eyelashes
  trembling) reliably break. Choose the beat around what generates. [shuohao novel-script]
- The hook must be CONCRETE and delivered inside the first 3 beats. The last beat is a cliffhanger.
  [shuohao novel-script]
- Objects hold emotion better than faces: faces drift between generations, objects lock. When a beat can
  land on a torn sail or a broken oar instead of an expression, hand it to the object. [EXM7777]
- Give the character a cost. A figure walking is footage; a figure limping toward something is a story.
  [EXM7777]

## Stage 4. Storyboard: segments, cuts, two prompts per cut

- Three levels: SEGMENT = one generation (15 s ceiling, model-dependent), CUT = 2 to 5 s inside it,
  FRAME = one keyframe per cut. [shuohao novel-storyboard]
- A shot may not cross scenes. Change of location forces a change of shot. [shuohao novel-storyboard]
- A CUT must introduce new information about subject, space, state, viewpoint or time. If only distance
  or a slight angle needs to change, use CAMERA MOTION instead of a cut. [lab: MiniMax H3]
- At most 3 people in frame without a written decomposition note. [shuohao novel-storyboard]
- Isolated 3 to 5 second shots are also the consistency cheat: identity drift shows past 30 seconds of
  continuous scene and isolated beats never get there. A minute of film is 12 to 16 shots, which is how
  editing has always worked. [EXM7777]
- Write TWO prompts per cut: a FIRST-FRAME prompt for the image model, and a MOTION prompt that is
  model-agnostic process description. [shuohao novel-storyboard]
- Shot-size phrase must appear in the keyframe prompt; the camera move must appear in ITS OWN shot
  paragraph in the video prompt. [shuohao novel-storyboard]
- Keyframe prompts contain NO character names, only physical description. Names mean nothing to an
  image model and can pull in a celebrity prior. [shuohao novel-storyboard]
- Group shots sharing scene plus lighting into one BATCH sharing one environment reference image. This
  is the AI version of a shooting schedule ordered by location. [shuohao novel-storyboard]
- Storyboard image prompts come BEFORE candidate assets; final video prompts come AFTER asset acceptance.
  [short-drama-production rule 8]

## Stage 5. Frames before motion

- Never generate video from imagination. Generate stills until the frame is right, then animate the
  winner. A frame costs a fraction of a clip and takes seconds instead of minutes, so all exploration
  happens at the cheap layer. [2 sources: EXM7777, shuohao novel-storyboard]
- Run the same shot brief through several image models side by side with the style contract attached.
  [EXM7777]
- One call per frame, never batched. A single failure skips without blocking the run. [shuohao novel-storyboard]
- Reference images are the lifeline: attach the scene sheet in the right lighting state, plus the
  character sheets of everyone in frame, plus the prop sheets. The prompt then handles only framing and
  this moment's pose. [shuohao novel-storyboard]
- Generate the FIRST segment's full set of 3 to 5 frames and SHOW THE USER before continuing. An episode
  is 30 to 40 frames and a wrong style wastes the whole batch. [shuohao novel-storyboard]
- Reject any frame with a wrong posture, wrong-handedness, an impossible support point or an unreadable
  infographic before it enters the reference pack. [short-drama-production rule 8]
- Downscale key frames before sending them to a video model. Our 6 to 7 MB PNGs base64 to about 9 MB and
  were dropped mid-upload by a corporate TLS proxy; 1920 wide JPEG at 0.25 MB works and loses nothing
  visible at 1080p output. [ours]

## Stage 6. Motion

See `SKILL.md` for the motion grammar and the prompt shapes. Key loop rules:

- 3 to 4 candidates per shot, then change ONE VARIABLE per pass: the camera, or the lighting, or the
  speed. Never a full rewrite. A fail you changed five things on teaches you nothing, and a
  mixed-variable A/B can only say the whole package won. [2 sources: EXM7777, short-drama-production rule 11]
- Respect concurrency. Check active jobs, submit only when a slot frees. A throttled agent finishes
  overnight, a naive loop dies on rate limits in an hour. [EXM7777]
- Query an already-created job before resubmitting it blind. [short-drama-production rule 4]
- Log every generation: prompt, model, result, kept or killed. Production two starts from everything
  production one learned. [2 sources: EXM7777, short-drama-production rule 1]
- Resolution ladder: 720p while exploring, 1080p for keepers, 4K only for the final master. Stop at the
  lowest resolution that answers the question you are asking. [EXM7777]
- Block out shape with one short `fast`-variant pass at the intended framing, confirm composition, lock
  the seed, upgrade to `standard` with the same seed and tighten camera and lighting, then extend or add
  shots only after a single-shot version is clean. [Higgsfield]
- Anti-drift fallback when the face morphs on take 1: SHORTEN the duration, tighten the identity-lock
  language, and CULL the references to the 3 most consistent rather than flooding with 9. [Higgsfield]

## Stage 7. Audio, music first

- MUSIC FIRST. Brief the score against the cut's emotional arc in MOVEMENTS, not moods (build, peak,
  quiet, resolve), generate in one pass, then trim the cut to the score. [EXM7777]
- **Do not ask a music generator to carry structure.** Composition plans buy exact section durations and
  pay for them with flat dynamics. Adding structural instruction to a prompt made structure WORSE in
  every one of our attempts and cost us the opening. Get tempo, opening attack and the final fade from
  the generator; cut the stop and the landing in ffmpeg. [ours, and consistent with the lab rule that
  `non_diegetic_music` should describe instrumentation, speed, rhythm and dynamic change, never mood or
  emotional function: MiniMax H3]
- Per-model character for music, measured: ElevenLabs prompt-only reads a paragraph as an arc and gets
  tempo, opening attack and final fade right. ElevenLabs with a composition plan gives reliable durations
  and flat dynamics. minimax-music writes a SONG not a cue, so it ignores your length and tempo.
  ace-step gives texture, not music, and never moves more than 2 dB across 31 s. [ours]
- SFX structure that worked: one ambience bed per shot generated at shot duration plus a 1 s handle,
  laid in 0.25 s before the cut and out 0.25 s after, so every shot boundary is a 0.5 s crossfade. Beds
  level-matched to about -40 dBFS RMS so no shot jumps. Discrete events on top at absolute times carry
  the dynamics. [ours]
- The strongest cue available is an ABSENCE. Our best moment is an 18 dB collapse to near silence that
  holds. [ours]
- Mix target that needed no ducking: SFX bed at -24.3 LUFS integrated, about 8 LU under a -16 LUFS VO.
  [ours]
- Mute per-clip generated audio exactly where it collides with the score, keep it everywhere it adds
  realism. [EXM7777]
- Choose the TTS model by which controls it exposes, not by which is newest. We rejected a newer
  ElevenLabs model because it reports `can_use_style: false` and takes no `speed` control, so a locked
  timing grid is not expressible on it. [ours]

## Stage 8. Assembly and QC

- The cut is a TEXT FILE: one line per clip with in-point, duration and an audio flag, rendered by
  ffmpeg. The whole edit is then reproducible and changeable in seconds. [2 sources: EXM7777, ours
  (`edit/cut-v2.json`)]
- Speed up pacing by RE-TIMING the cut, never by time-stretching the finished master.
  [short-drama-production rule 10]
- Upscale ONCE, at the end, on the finished cut, never on individual clips. [EXM7777]
- Final pass is pure honesty: any clip where you would check your phone gets deleted, whatever it cost.
  [EXM7777]
- Passing a validator does NOT mean the performance, the sound or the aesthetics are acceptable. Scripts
  check IDs, dependencies, hashes, durations, modes and references; the model and the human own taste.
  [short-drama-production rule 3]
- When you cannot listen or watch, MEASURE. Band-limited RMS at 0.25 s resolution, attack counting at
  0.05 s, tempo by autocorrelation of the onset envelope, speech-to-text returning zero word tokens to
  prove there is no voice, spectral flatness to prove there is no music. [ours]
- Verify the output actually matches what you requested: duration (some endpoints round), presence or
  absence of an audio stream, resolution and frame rate, all by ffprobe. [2 sources: Higgsfield, ours]
