# Chinese short-drama pipeline: short-drama-production and shuohao-skills

Tier A, production-hardened. Sources (Chinese, rules translated here):
eternityspring's public `short-drama-production` skill (SKILL.md) and the public `shuohao-skills`
repo (README.md plus the SKILL.md of
novel-outline, novel-characters, novel-art, novel-script, novel-storyboard).
Author: eternityspring. This is the most mechanically enforced pipeline in the corpus:
every rule below is a SCRIPT-CHECKED GATE, not advice.

## Pipeline shape

Requirement, outline, characters and art, script, director, technical storyboard, H3 pilot,
batch generation, rough cut plus sound plus subtitles, QC, delivery.
Adaptation outline converges the structure; script, art and characters iterate together;
storyboard only OUTPUTS, it makes no new decisions.

## Governing rules (short-drama-production SKILL.md, translated)

1. `production.json` is the state source, the specialist JSONs are the content source. Never copy
   large bodies of text between them.
2. When an upstream file or dependency hash changes, `refresh` first; every affected downstream
   artefact must be re-approved.
3. The model owns creation and aesthetics; the scripts only check IDs, dependencies, hashes,
   durations, modes, references and authorisation. Passing `validate` does NOT mean the performance,
   sound or aesthetics are acceptable.
4. Paid submission, batching, retries, publishing and overwriting a master must stay inside the
   user's explicit authorisation for object, scope and cost. Query an already-created job before
   resubmitting it blind.
5. Default to ONE high-exposure pilot clip first, then expand to a scene or an episode. Script,
   director and storyboard default to batches of 1 to 3 episodes.
6. New projects default to 16:9, 1920x1080, 24 fps. A change of aspect ratio EXPIRES every
   non-source artefact.
7. Realistic subjects set `realityRequired` and must pass a three-item reality preflight before
   production. An "empty room" pass may not delete equipment and lived-in traces that reality requires.
8. Storyboard image prompts come BEFORE candidate assets; final H3 prompts come AFTER asset acceptance.
   Wrong postures, wrong-handedness, impossible support points and unreadable infographics must not
   enter the reference pack.
9. Ref2VA and I2VA/FL2VA/L2VA are separate routes. Several semantic references are NOT keyframes
   nailed to cut points.
10. Describe in-frame movement and camera movement SEPARATELY. Speed up pacing by re-timing, never by
    time-stretching the finished master.
11. New projects run a `pilot` first. A/B changes exactly ONE variable per round; a mixed-variable
    result can only say the whole package won, not which change did it.
12. Production H3 prompts follow the official English structure; Chinese stays only in the creative
    brief, dialogue, lyrics and visible on-screen text.

## Storyboard layer, the hard numbers (novel-storyboard)

Three-level structure: SEGMENT (one generation, 15 s max) contains CUTS (2 to 5 s hard gate) which
each claim consecutive script beats. Rationale stated up front: shots are generated, so one more cut
costs almost nothing. The only ceiling is the model's single-generation duration.

17 script-enforced gates, the transferable ones:

- Beat coverage: every script beat claimed by exactly one cut, in order, contiguous. Change the script,
  re-run validate, and the invalidated shots are named on the spot.
- Segment total 0 < seconds <= 15. Every cut 2 to 5 s.
- Claimed dialogue seconds must FIT inside the cut's seconds, checked per cut, not estimated.
- Episode total duration within plus or minus 15 percent of the script target.
- At most 3 people in frame; more requires a written decomposition note.
- A shot may not cross scenes. Change of location forces a change of shot.
- Shot-size phrase must appear in the corresponding keyframe prompt. Camera move must use the H3
  vocabulary and must sit in ITS OWN `[Shot k]` paragraph.
- Style phrase must be identical across the whole drama, so the art style cannot drift between frames.
- The H3 alignment instruction is DERIVED from the storyboard seconds and reconciled character by
  character; cut times are checked one by one. Not a single character may drift.
- Claimed dialogue goes into `<d>[Chinese] ...</d>` VERBATIM.
- Prompt language must match `promptLang` (checked both directions).
- Keyframe prompts must be all-English, non-empty, and must NOT contain character names.

Two prompts per cut: a FIRST-FRAME prompt for the image model (used with reference images) and a
MOTION prompt that is model-agnostic process description.

Batch sheet: shots sharing scene plus lighting are grouped into one batch sharing one environment
reference image. This is the AI version of a shooting schedule ordered by location.

Keyframe imaging: one call per frame, never batched. Reference images are the lifeline: attach the
scene sheet in the right lighting state, plus the character sheets of everyone in frame, plus the prop
sheets. The prompt then only handles framing and this moment's pose. Generate the FIRST segment's full
set of 3 to 5 frames and show the user before continuing, because an episode is 30 to 40 frames and a
wrong style wastes the whole batch.

## Art and character bibles (novel-art, novel-characters)

Premise stated as doctrine: this is generation, not live action. There is no scouting, building or
buying. Environments and props are assets that will be generated dozens of times and must still look
the same, so every deliverable is about CONSISTENCY.

- 3 to 5 consistency anchors per location, and they must be drawable, recognisable and checkable.
  "patched boat canopy" is an anchor. "an aged atmosphere" is an adjective, not an anchor.
- Lighting variants per time of day are RE-GENERATIONS, not re-lights, so each state is written out as
  a complete prompt. Derive the needed states backwards from the episodes; do not write the full set.
- Scene reference images must contain NO PEOPLE. Environment and character are two asset layers, and a
  person inside the environment reference destroys consistency.
- Prefer a VARIANT of an existing location (`variantOf`, mother-scene image passed in as reference) over
  a new location. Generating a new location is cheap, reusing the mother scene is more consistent.
- Narrative props only, typically 3 to 8, the same order of magnitude as the lead cast: things with a
  close-up, appearing across episodes, carrying plot. Prop sheets need STATE VARIANTS (a case closed and
  a case open are two reference images; scenes have no state arc, props do), a SCALE PHRASE in the prompt
  because models routinely draw a hand prop at furniture size, pure WHITE background so it can be cut
  out, and NO HANDS, since a hand holding the prop is the commonest contamination.
- Character sheets: half-body portrait plus three-view full body plus a detail strip. Style presets are
  taken as a WHOLE BLOCK (render, surface, lighting, negative, tags) and never mixed. Characters and
  scenes must use the SAME style preset, or the composite is unwatchable.
- Layout rules (16:9 three-zone) do not change with style; only the render quality changes.

## Script layer (novel-script)

- Script owns the drama, storyboard owns the shooting. Dialogue gets rewritten constantly; binding it to
  shots means every line change forces a re-storyboard. So no shot numbers at this layer at all.
- Dialogue must be STRUCTURED DATA, never prose. Each line is its own record (speaker, line, delivery),
  each action is its own beat. This is the ground of every deterministic check and it is what feeds TTS
  line by line.
- Duration is computed, not estimated: dialogue at 4.5 characters per second, action at 2.5 s per beat.
  A three-minute episode is about 50 beats. Over budget, cut action beats before compressing dialogue;
  under budget, add conflict, not pleasantries.
- Every scene needs at least one ACTION beat. An all-dialogue scene is a radio play and gives the
  generator nothing to render.
- ACTION BEATS MUST BE COMMON ACTIONS, the ones a model has seen ten million times (shouldering a load
  onto a boat, helping unload). Precise or unusual actions (parrying with a pole, eyelashes trembling)
  will reliably break in generation. This is the single most transferable rule in the set.
- Every episode's hook must be CONCRETE and delivered inside the first 3 beats (cold open), claimed by a
  `hookBeat` field and gate-checked for position. The last beat must be a cliffhanger.
- Single line of dialogue capped at 35 characters.

## Voice and delivery

Fish Audio for voice; free or unlicensed voices may only be registered as `evaluation-only`. Keys come
from environment or a local secrets file, never into the project, logs or the repo. Rough cut generates a
sequential edit plan and only touches FFmpeg with an explicit `--execute`.
