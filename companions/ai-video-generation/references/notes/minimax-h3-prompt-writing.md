# MiniMax H3 prompt writing, official guide

Tier A, lab primary. Source: the `h3-prompt-writing` skill inside eternityspring's public `short-drama-production`
(`SKILL.md`, `references/base-en.txt`, `references/ref-en.txt`). This is the vendor's own structure, not
a community reconstruction.

## Five input modes

- T2VA, build the whole audiovisual timeline from text.
- I2VA, first frame given, develop FORWARD from it.
- FL2VA, first and last frame given, describe the continuous PATH between them.
- L2VA, last frame given, infer a plausible opening and CONVERGE to it.
- Ref2VA, full multimodal reference mode, six sections.

Bundled guides target 4 to 15 seconds. A provider advertising longer output does not extend the prompt
contract; route longer requests to a compatibility workflow rather than silently stretching timestamps.

## Base mode prompt shape (T2VA / I2VA / FL2VA / L2VA)

Line 1 is a fixed ALIGNMENT INSTRUCTION, then one blank line, then exactly three fields in this order:

```
integrated_multimodal_description: [Shot 1] ...
overall_soundscape: ...
non_diegetic_music: ...
```

Alignment instruction, verbatim forms:

- I2VA: `For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.`
- FL2VA: `How the reference pictures align with the target video - Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot N) aligns with the S.SS-second mark of the target video.`
- L2VA: `How the reference pictures align with the target video - <Picture 1> (from [Shot N]) aligns with the S.SS-second mark of the target video.`
- T2VA: no alignment instruction at all.

`S.SS` is the effective duration to exactly two decimal places.

## Recommended internal structures

- I2VA: first-frame anchor, action onset, continuous development, result or reaction.
- FL2VA: first-frame state, observable intermediate changes, progressively narrowing differences,
  last-frame state. FL2VA generally favours a SINGLE shot so the model can interpolate continuously.
- L2VA: plausible preceding state, explicit action and transition path, gradual convergence, landing.

## Shots and cuts

`[Shot 1]` carries NO timestamp. Later shots open with a strictly increasing cut time inside the
duration: `[Shot 2] At 00:03.500, the camera cuts to ...`. Allowed cut verbs: the camera cuts to,
the shot cuts to, the shot transitions to, the shot changes to, the shot switches to. Cross-dissolve,
fade and wipe only on explicit request.

Rule worth stealing: a CUT must introduce new information about subject, space, state, viewpoint or time.
If only distance or a slight angle needs to change, use CAMERA MOTION instead of a cut.

## Camera motion grammar: type plus amplitude plus speed

Types: Zoom In/Out (focal length changes, body still), Push In/Pull Out (body moves), Pan Left/Right
(pivot horizontally in place), Truck Left/Right (translate horizontally), Tilt Up/Down (pivot vertically
in place), Pedestal Up/Down (whole camera rises or falls), Arc Shot, Tracking Shot, Static Shot,
Shake Slightly/Strongly, POV, Roll Clockwise/Counterclockwise.

Amplitude: `with small amplitude` / `with large amplitude`. Speed: `at slow speed` / `at fast speed`.
Omit amplitude and speed when medium and normal.

Camera motion must be written as a natural English action INSIDE the shot sentence, not stacked as
labels at the end. Example: "The camera pushes in with small amplitude at slow speed toward the folded
letter in her hands."

## Dialogue

Stable speaker IDs `(S1)`, `(S2)`, compound `(S1,S2)` for simultaneous speech. A speaker keeps the same
ID across shots; silent characters get no ID. Identifying phrase, action and delivery go OUTSIDE `<d>`.
Inside `<d>` only the language tag and the verbatim user-provided words, preserved with original
punctuation, never translated or rewritten.

`The young woman with a quiet, breathy voice (S1) says: <d>[English] I get off at the next station.</d>`

Voiceover uses the exact phrase `says in an off-screen voiceover`, and IMMEDIATELY after the `<d>` block
you must state that the on-screen character's lips remain closed. Dialogue crossing a cut uses
`<scenetrans>` at both connecting points; speech truncated by the end uses `<cutoff>`.

## On-screen text

Any visible banner, sign, label or neon goes in English double quotation marks, verbatim, untranslated:
`A red neon sign reading "营业中" glows above the doorway.`

## The two audio fields

- `overall_soundscape`: 1 to 4 English sentences, one paragraph. Ambient, physical action sounds,
  non-verbal human sounds. Dialogue, singing and diegetic music belong in the description, NOT here.
  `N/A` only for requested total silence.
- `non_diegetic_music`: 1 to 3 English sentences. Instrumentation, speed, rhythm, dynamic changes.
  Explicitly DO NOT use abstract mood words and DO NOT explain the emotional function of the score.
  Music a character can hear (radio, TV, phone, live instrument) is diegetic and belongs above. `N/A`
  when there is none.

## Ref2VA, six sections in fixed order

`subject_definitions`, `summary`, `retention_analysis`, `detailed_description`, `overall_soundscape`,
`non_diegetic_music`.

Four label types, meaning fixed once assigned and reused in every section:

- `<Subject N>` reusable VISIBLE content: people, animals, objects, scenes, clothing, props, interfaces,
  VFX, styles, actions, expressions, poses. One subject may come from several assets and one asset may
  supply several subjects.
- `<Picture N>` a reference image acting as a concrete target frame or a shot-planning anchor. If an
  image only DEFINES a character, scene, costume or style, do NOT give it a standalone Picture entry,
  cite it inside the `<Subject N>` definition instead.
- `<Video N>` whole-video relationships only: editing a source, continuing from its end, or referencing
  its camera movement, cuts, rhythm or temporal structure. Visible content lifted from a video is still
  a `<Subject N>`.
- `<Audio N>` a standalone audio asset or an enabled synced track. Video and audio labels are numbered
  independently, so the same source file can be `<Video 1>` and `<Audio 2>`.

`summary` opens with a bracketed task-type prefix, combined with ` + ` when several apply:
`keyframe completion`, `reference generation`, `video editing`, `video continuation`, `audio reuse`,
`audio reference`. Presence of a video or audio file does not by itself create a task type.

`retention_analysis`, one line per label, with fixed markers. Visual: `fully_preserved`,
`partially_preserved`, `attribute_transfer`, `weak_reference`. Audio: `fully_copy`, `partially_copy`,
`reference`, `weak_reference`.

`detailed_description` for GENERATION tasks is normally 350 to 500 English words. Dialogue-dense content
prioritises fitting the spoken timeline over hitting a word count. A single shot does not justify a
shorter description; distribute detail by information load. Style opening goes in one or two sentences
BEFORE `[Shot 1]` in reference mode, versus after `[Shot 1]` in T2VA.

Natural anchor phrasing: `the shot begins from <Picture 1>`, `the shot's keyframe corresponds to
<Picture 2>`, `the shot ends on <Picture 3>`.

When a referenced subject speaks, keep BOTH labels: `<Subject 2> (S1) turns and says, <d>...</d>`.
Never write `(Sx)` in `retention_analysis`.

## Stated output rules

Write rewrite sections in English; keep dialogue, lyrics and visible scene text in their original
language. Describe every shot by composition, subjects, environment, actions, camera, sound, and the
exact point where referenced content appears. Avoid plot summaries, unresolved reference labels, and
timing that does not match the requested duration. Prefer concrete visual and audio detail over abstract
words like "cinematic" or "beautiful".
