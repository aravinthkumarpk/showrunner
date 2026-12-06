---
name: ai-video-generation
description: Make watchable films with AI video models, not impressive clips. Covers Seedance 2.5 and 2.0, MiniMax H3, Veo 3.1, Kling 3, Runway Gen-4.5, Nano Banana Pro for key frames, and the music, SFX and edit tools around them. Executable prompt shapes with word counts, a reference strategy, a per-model parameter and price table, the motion grammar that kills frozen shots, candidate-count and one-variable discipline, music-first assembly, and what to never ask a generator to do. Use when writing any shot prompt, planning a film or ad, choosing a video model, diagnosing a flat or static cut, fixing character drift, briefing a score, or assembling a rough cut.
triggers:
  - ai video
  - video generation
  - seedance
  - minimax h3
  - veo
  - kling
  - runway gen-4.5
  - nano banana
  - shot prompt
  - image to video
  - text to video
  - reference to video
  - character consistency
  - key frame
  - storyboard prompt
  - rough cut
  - film score brief
  - why is my cut flat
metadata:
  license: MIT
  see_also:
    - references/method.md
    - references/models.md
    - references/sources.md
    - references/seedance-prompt-patterns.md
---

# AI video generation

Provenance on every rule. `[n sources]` means n independent sources assert it, and those come first.
`[lab]` a vendor guide, `[maker]` a practitioner with a shipped result, `[ours]` Film B
evidence (the author's abandoned generated film), `[yt]` YouTube only and lowest weight. Contradictions are kept, not averaged. See
`references/`: `sources.md`, `method.md`, `models.md`, `seedance-prompt-patterns.md`.

## The law

Cheap generation did not make good video easy. It moved the entire job into taste. You own selection,
the agent owns throughput. No one has shown a watchable film made end to end by an agent with no human
picking shots. [maker: EXM7777]

Second law: **code measures, the model judges, code reconciles the judgement against the measurement.**
Cut points, durations, motion and levels come from ffmpeg and ffprobe; shot size, camera move, rhythm
and whether it is any good are judged. A claimed camera move with measured inter-frame change near zero
is rejected: if the camera moved, the pixels cannot have stayed still. [A7 ReelBench]

## Order of operations

Style contract, bibles, script, storyboard, key frames, motion, audio, assembly, each gated by the one
before it. Full version in `references/method.md`. The four you cannot skip:

1. **Extract the style, do not invent it.** 5 to 10 real stills; a vision model names lens, lighting,
   palette, grain, contrast, blocking, era. One locked paragraph, pasted verbatim into every prompt.
   Skip it and every later stage makes beautiful footage of nothing. [maker: EXM7777]
2. **Bibles before frames.** Character sheets cropped one view per image, never a grid. Location sheets
   with NO PEOPLE. Prop sheets on white, no hands, with a scale phrase. [3 sources]
3. **Frames before motion.** Explore at the cheap layer, then animate the winner. [2 sources]
4. **One pilot before any batch**, per candidate model. [2 sources]

## Prompt shapes, with word counts

The single most reliable number in the corpus, and the one we broke:

| Route | Words | Source |
|---|---|---|
| Text-to-video | 120 to 280 | [EXM7777] |
| Image-to-video | **under 80** | [EXM7777] |
| H3 reference mode | 350 to 500 | [lab: H3] |
| Seedance multi-shot or 30 s one-take | median 384, p90 764 (n=135) | [measured] |
| One line of dialogue | under 6 words on fast cuts | [Higgsfield] |

Past about 80 words in an image-to-video prompt the text fights the image and the character drifts. The
first frame already carries the character; describing the face again invites a re-render. Our shot 6
prompt ran 743 words and re-pasted the whole character bible into a prompt whose first frame had it.
The 384-word median is not a contradiction but a different job, authoring a sequence rather than
animating a frame. **Budget by ROUTE, not by model.** [maker + ours + measured]

**Shot-structure declaration first.** Declare format before any creative description: duration, aspect,
single continuous shot or multi-shot, camera mode, photoreal or stylised. Named as the single biggest
quality lever on Seedance, and 62 percent of the 135-prompt library does this in sentence one. Weak
prompts open with the subject and let format drift. [3 sources]

**Close every timed beat with an exit state**: position, facing, what is in the hand, or the next beat
teleports. **State the audio decision even when it is silence**, since an unwritten audio line is one
handed to the model. **Bans go in ONE short constraints line**, not a pile that buries the subject; our
743-word shot 6 prompt is the counter-example that failed. [measured corpus + ours]

**One verb per shot.** "he turns" generates. "he turns, walks forward, reaches out and speaks"
collapses. And five small actions beat one adjective: "blank stare, slow blink, sips coffee, looks up"
reads as a person, "he looks confused" reads as a stock photo. [maker: EXM7777]

**Subject movement and camera movement go in separate sentences.** One clause carrying both is how you
get shaky nonsense. Also rule 10 of the Chinese production controller. [2 sources]

**Concrete over evocative.** "cinematic" alone is the most wasted word in AI video. Use reinforcement
pairs: "motivated warm lighting, 35mm grain, shallow depth of field, lifted blacks". The test: "patched
boat canopy is an anchor, an aged atmosphere is an adjective". [3 sources]

**Anchors first, and by frame position.** Put the identity anchor sentence at the FRONT; moving it there
is the only change that fixed our two-earring portrait. Give sides by frame position, not the subject's
handedness: models read "right" as frame right. [ours]

## The motion grammar

The named failure is figures standing frozen while the camera drifts past them: clips that technically
moved and visibly did nothing. Every image-to-video prompt carries three parts. [maker: EXM7777]

1. **A named camera move**, using the model's own vocabulary.
2. **An in-scene event**: something HAPPENS inside the 5 seconds.
3. **An explicit "no frozen figures".**

"slow dolly in, cinematic" gives a still image that drifts. "slow dolly in as the sail tears loose and
the crew scrambles to catch it" gives a film.

**Camera motion is type plus amplitude plus speed**, written as natural English INSIDE the shot
sentence, never stacked as labels at the end: Zoom versus Push (lens versus body), Pan versus Truck
(pivot versus translate), Tilt, Pedestal, Arc, Tracking, Static, Shake, POV, Roll, plus
`with small/large amplitude` and `at slow/fast speed` when not default. [lab: MiniMax H3]

**A cut must earn itself.** It introduces new information about subject, space, state, viewpoint or
time. If only distance or a slight angle changes, use camera motion instead. [lab: MiniMax H3]

**Shot length.** Isolated 3 to 5 second shots, 12 to 16 per minute. Identity drift shows past about 30
seconds of continuous scene and isolated beats never get there, so shot isolation is also the
consistency cheat. The Chinese pipeline gates 2 to 5 seconds per cut inside a 15 second segment.
[2 sources]

**Time-code inside one generation** when you want a cut you control: `[0-4s]` wide and static, `[4-8s]`
push in, `[8-12s]` close up at the peak, `[12-15s]` the reveal. 2.5 seconds per shot is the best rhythm
for multi-shot generations. Temper it: only 32 percent of the measured library uses timestamps, so it is
for shots that need a beat landed, not a default. [3 sources]

**Camera vocabulary the models have actually seen**, by frequency across 135 prompts: track (93),
handheld (75), follow (61), shake (47), orbit (41), aerial or drone (35), zoom (33), push-in (29), pan
(26), walking and static (21 each). Prefer these over invented words. [measured corpus]

**Chain shots.** The last frame of shot N becomes the reference frame of shot N+1, so continuity carries
forward without reloading a character sheet. Extended by the makers: feed the whole previous CLIP in
too, which carries style and recurring effects, not just the frame. [2 sources: EXM7777, yt]

## Reference strategy

- **Identity transfers through a reference image, not description.** Our full-body sheet take 1 was a
  different face; take 2, with the approved headshot attached as a reference, matched. Flick does the
  same: one clean hero image, a multi-view sheet from it, applied through a reference slot every scene
  rather than re-described. [3 sources]
- **Reuse the SAME reference across every shot**, under a single identity-lock block. [Higgsfield]
- **Name every reference and give it exactly ONE job** before any action is described: this image is the
  subject, this one the location, this one the voice. Never submit unlabelled references. [2 sources]
- **Stack the identity-lock phrases, redundancy helps**: `the same character`, `consistent across all
  shots`, `maintain exact appearance from reference image`, `no deformation, no drift, no face morph`,
  `do not alter clothing category or primary colour`. [Higgsfield]
- **More references is not better.** When a face morphs on take 1, SHORTEN the duration, tighten the
  lock language, and CULL to the 3 most consistent. [Higgsfield]
- **Check identity on silhouette, build, costume and gait, not just the anchors.** Our automated anchor
  check returned a pass on a take where the woman becomes a man seen from behind. A frame with no face
  counts as UNVERIFIED, never as passed. [ours]
- **Label references by role.** H3 uses `<Subject N>` for reusable visible content, `<Picture N>` only
  for an actual frame or planning anchor, `<Video N>` for whole-video relationships, `<Audio N>` for
  audio. Reference-to-video and first-frame are different routes. [2 sources]
- **Some models forbid mixing.** Veo 3.1 takes EITHER a first-frame image OR reference images, never
  both. When the key frame is good, the first frame locks identity harder. [lab + ours]
- **Prefer a variant of an existing location, generated with the mother scene as reference, over a new
  one.** [shuohao novel-art]

## Iteration discipline

- **3 to 4 candidates per shot.** [maker: EXM7777]
- **Change exactly ONE variable per pass**: the camera, or the lighting, or the speed. Never a full
  rewrite. A failure you changed five things on teaches you nothing, and a mixed-variable A/B can only
  tell you the whole package won. [2 sources: EXM7777, short-drama-production rule 11]
- **Ladder the cost.** 720p exploring, 1080p keepers, 4K only for the master. Block out on a `fast`
  variant, lock the seed, then upgrade to `standard`. [2 sources]
- **Budget the retries per shot before the batch.** We shipped a broken frame because the budget ran out
  after the fact. [ours]
- **Validate parameters locally before submitting.** Some fields fail free, others are validated inside
  the operation so a bad probe starts real paid work. One of ours produced a video nobody saw. [ours]
- **Log every generation**: prompt, model, result, kept or killed. Respect concurrency. [2 sources]
- **Show the first batch before continuing.** A wrong style on frame 30 wastes the batch. [shuohao]

## Music first, then the cut

- **Brief the score against the emotional arc in MOVEMENTS, not moods**: build, peak, quiet, resolve.
  Generate in one pass, then trim the cut to the score. [maker: EXM7777]
- **Do not ask a music generator to carry structure.** Composition plans buy exact section durations and
  pay with flat dynamics, and the plan itself is the cause. Rewriting the missing beats as concrete
  musical events produced no measurable drop and no landing, and cost us the opening. Every attempt that
  added structural instruction reduced structure. Take tempo, opening attack and final fade from the
  generator; cut the stop and the landing in ffmpeg. [ours, and the lab rule that a music field
  describes rhythm and dynamics, never mood]
- **Per-model character, measured:** ElevenLabs prompt-only reads a paragraph as an arc. The same model
  with a plan gives durations and flat dynamics. minimax-music writes a song, not a cue. ace-step gives
  texture. Numbers in `models.md`. [ours]
- **SFX structure that worked:** one ambience bed per shot, in 0.25 s before the cut and out 0.25 s
  after so every boundary is a 0.5 s crossfade, beds level-matched, discrete events on top at absolute
  times carrying the dynamics. The strongest cue available is an ABSENCE: our best moment is an 18 dB
  collapse to near silence that holds. Mix for 8 LU of separation and nothing has to duck. [ours]
- **Choose a TTS model by the controls it exposes, not its version number.** We rejected a newer model
  for taking no speed control, so a locked timing grid was inexpressible. [ours]
- **The cut is a text file**: one line per clip, in-point, duration, audio flag, rendered by ffmpeg.
  Mute generated clip audio exactly where it collides with the score. Upscale once, at the end. Speed up
  pacing by re-timing, never by time-stretching the master. [3 sources]

## Never ask a generator to do these

| Never | Why | Source |
|---|---|---|
| Put structure in generated music | More instruction gives less structure | [ours] |
| Render readable text or a logo in a clip | Unreliable. Overlay it in the edit | [2 sources] |
| Put two things in one clause | Subject plus camera in one clause gives shaky nonsense | [2 sources] |
| Hold 4+ simultaneous character actions in a shot | Motion coherence breaks; split it | [Higgsfield] |
| Mix conflicting lighting in one prompt | The model picks one and ignores the other | [Higgsfield] |
| Obey a prohibition about physics | "the lid never opens", four times, gave an open glowing laptop. Negation switches style and mode, not physics. Give it a positive event | [ours] |
| Carry a scene past ~30 s continuously | Identity drift starts there | [EXM7777] |
| Extend a clip with no reference or last frame | Veo 3.1 extension turned our woman into a man and morphed props within 7 s. Extension is a continuity tool only when a reference or last frame can be supplied; otherwise build long takes as anchored 8 s segments with first AND last frames | [ours] |
| Perform a precise or unusual physical action | Parrying with a pole, eyelashes trembling: breaks | [shuohao] |
| Speak more than ~6 words on a fast cut | Lip-sync drifts | [Higgsfield] |
| Be trusted about its own duration or audio | Endpoints round, some return no audio stream | [2 sources] |

## Contradictions, kept

**Negatives.** EXM7777: constraints stay positive, "no blur, no shaking" gets ignored. Higgsfield: state
what the camera IS and ISN'T doing, and `no cuts`, `no zoom`, `no cartoon` are load-bearing. Our evidence
lands between: negation worked as a style and mode switch on every frame, and failed completely as a
physics instruction. A YouTube source draws the same line more sharply, that negating an actor's inner
state ("he's not crying") can produce the opposite while object and text exclusion lists work fine. Use
negatives for mode and exclusion, positive events for physics and performance.

**Prompt density.** H3 reference mode asks 350 to 500 words; EXM7777 caps image-to-video at 80. Different
jobs. Budget by route.

**Audio.** Seedance's moat is single-pass synced audio and Higgsfield says keep it on; our film rule is
off because sound design is built in the edit. Generate audio when diegetic sound is the point and you
are not scoring, mute it when you are.

**Image model rankings.** Two YouTube channels call Nano Banana Pro plasticky and prefer GPT Image 2; a
third shows the opposite on props and concludes there is no best model. Our own evidence sides with the
third. Test per asset type, and distrust model rankings from this tier.

**Reference budget.** Seedance 2.5 accepts 30 images, but its own guidance asks for one to eight distinct
subjects, and both Higgsfield and our evidence say more references make drift worse. Capacity is not a
target.

## From the labs and makers

Asserted by a single lab or a single maker with results. Kept because the source is authoritative even
without corroboration. Fuller versions in `references/notes/`.

- The H3 alignment instruction is a fixed string derived from the shot structure and must reconcile
  character for character, cut time by cut time. [lab]
- H3 splits audio into three fields on purpose: the timeline carries dialogue and diegetic sound,
  `overall_soundscape` ambience and physical action, `non_diegetic_music` only what the audience hears,
  as instrumentation, rhythm and dynamics, never mood. Voiceover uses the exact phrase `says in an
  off-screen voiceover`, immediately followed by a statement that the lips stay closed. [lab]
- Objects hold emotion better than faces: faces drift between generations, objects lock. Hand the beat
  to the object. [maker: EXM7777]
- Give the character a cost. A figure walking is footage; a figure limping toward something is a story.
  One impossible thing in one normal place stops a scroll. [maker: EXM7777]
- Every scene needs at least one action beat. An all-dialogue scene is a radio play. [maker: shuohao]
- Duration is computed, not estimated, and the episode total is gated to within 15 percent of target.
  [maker: shuohao]
- Shots sharing a scene and a lighting state are one BATCH sharing one environment reference. [shuohao]
- Passing a validator is not passing, and a skipped gate is not a passed gate. [2 sources]
- AIFF 2026's category winners are each describable by a constraint the maker imposed, not a capability
  the model gave them. No jury criticism was published, so this supports nothing stronger. [UNVERIFIED]
- The final pass is pure honesty: any clip where you would check your phone gets deleted. [EXM7777]

## One voice

YouTube-only claims (22 transcripts, top of the last 6 months by views). Lowest weight here. Try them;
never let them override a lab guide or measured evidence. Counts are how many of the 22 assert it.
Per-video notes and Tier B contradictions in `notes/youtube-top20.md`.

- **Stitch the final clip from several generations.** [12 of 22] Nobody gets a usable shot in one take.
  Run the same prompt three or more times and cut the best seconds of each together. The most repeated
  craft claim in the tier, and the one our single-take-per-shot rough cut most obviously lacks.
- **Kill the dead frame with ambient motion.** [3 of 22] Wind in hair and cloth, moving foliage,
  background people crossing. A figure standing perfectly still outdoors reads as fake instantly.
- **Gray reference-sheet backgrounds, not white or black.** [4 of 22] White transfers and overexposes.
- **Three references per character:** turnaround sheet, close-up, and a close-up detail sheet for skin
  and hair. A turnaround alone has no face detail to lock on to. Real photographs beat a generated sheet.
- **Locations at a three-quarter angle, never head-on.** [2 of 22] Depth gives the camera move something
  to hold on to.
- **When words cannot pin something down, draw it.** A schematic marking object positions and relative
  heights, or a red arrow on a prop sheet pointing at the button to press.
- **Put a duration on a performance beat**: "laughs obnoxiously for half a second", or it runs two.
- **Build a second reference sheet for a state change** (dry and wet) rather than asking the model to
  improvise the change in words, which makes the face drop off.
- **Do not batch early.** One generation on a new prompt, check the camera physics, then batch.
- **Anything that must persist has to be a reference, not a description**, or it morphs or vanishes.
- **Editing an asset in a second image model degrades it.** Composite the edit back over the original.
- **Try the prompt in Chinese** on Seedance, a Chinese model. Single source, untested by us, cheap.
- **Fix it in the edit rather than regenerating**: trim slow motion you did not ask for, add the zoom the
  generation did not deliver, add your own grain and grade. Keep rejected takes; one often holds a shot.

## Pre-flight checklist

### Per shot, before you submit

1. Style-contract paragraph pasted verbatim, byte identical to every other shot?
2. Identity anchor the FIRST sentence, sides given by frame position?
3. Inside the word budget for its ROUTE: under 80 image-to-video, 120 to 280 text-to-video, 350 to 500
   H3 reference mode?
4. Opens with a format declaration before any creative description?
5. Exactly ONE verb of subject action, as small concrete actions rather than an adjective?
6. Subject movement and camera movement in SEPARATE sentences?
7. Camera move named from this model's vocabulary, amplitude and speed only where not default?
8. Does something HAPPEN inside the clip, an in-scene event and not just a camera drift?
9. Is "no frozen figures" present, and is there ambient motion (wind, foliage, background life)?
10. Every physical action a common one the model has seen ten million times?
11. Every timed beat closed with an exit state: position, facing, what is in the hand?
12. Every prohibition a mode or style switch rather than a physics instruction, and every physical
    requirement carried by a positive event instead?
13. Bans in ONE short line, not a pile?
14. Audio decision stated, even if the answer is silence?
15. Same references as every other shot, at most 3 if identity has drifted, each under 1.5 MB, each
    given exactly one named job, and the route legal for this model?
16. `duration`, `ratio` and `resolution` from THIS model's allowed set, validated locally?
17. Shot 2 to 5 seconds, or a stated reason, and the segment under the model's ceiling?
18. Candidate count, one-variable retry plan and retry budget written down first?
19. After the take: does ffprobe show the duration, frame rate, resolution and audio stream you asked
    for, and does measured inter-frame motion match the camera move you claimed?

### Per film, before you cut

1. Does every shot's rhythm role differ from its neighbours, and are there six consecutive shots doing
   the same job?
2. A hook in the opening, and setup in front of every payoff?
3. Do shot SIZES contrast, with at least one true close up and one true extreme wide?
4. Do shot LENGTHS contrast, or are they all within a couple of seconds of each other?
5. Is one shot held long enough to be felt?
6. Does the score have a measurable event to cut against, or is it a flat bed?
7. Is at least one shot carried by sound and picture alone, with no voiceover?
8. Does every voiceover line fit its shot with the headroom margin, checked per line?
9. Is the mix separation enough that nothing has to duck?
10. Has every anchor been checked on every shot in MOTION, and identity checked on silhouette, build,
    costume and gait, counting face-absent frames as unverified?
11. Any readable generated text, floating interface or hologram anywhere?
12. Is each shot the best seconds of several takes, or a single take you settled for?
13. Is the cut a text file, reproducible, with the upscale applied once at the end?
14. Is every generation logged with its prompt, model, cost and verdict?
15. Which clip would make you check your phone, and has it been deleted?
16. Could this be told with fewer shots? The $9 ad that beat everyone is three.
