# Higgsfield methodology for Seedance 2.0

Tier A, lab-adjacent practitioner doctrine. Source: Higgsfield's public `seedance-2-0` agent skill (SKILL.md).

## Capability claims (Seedance 2.0)

Single-pass native synced audio (speech plus SFX plus ambience generated jointly, not post-synced);
multi-shot cuts inside one generation; camera language honoured (dolly, tilt, arc, crane, handheld);
lip-sync keyed off quoted dialogue; reference conditioning up to 9 images plus 3 video clips plus
3 audio clips; max shot 15 s; 720p default on fal, 1080p on some endpoints.

fal pricing quoted: standard $0.3034/s text-to-video, $0.3024/s image-to-video; fast $0.2419/s.
So standard 10 s is about $3.03, fast 5 s about $1.21.

## The single biggest quality lever

Open EVERY prompt with a shot-structure declaration before any creative description. Seedance rewards
format-first prompts. Three opener templates given verbatim:

- Multi-shot action: "Montage, multi-shot Hollywood action, don't use one camera angle or single cut,
  cinematic lighting, photorealistic, 35mm film quality, ARRI ALEXA aesthetic, heavy film grain, ...
  no 3D, no cartoon, no VFX aesthetic."
- Single continuous POV: "Single continuous shot, first-person POV perspective, the camera IS his eyes,
  hyper-chaotic handheld motion, completely unstabilized, ... no cuts, no zoom, 35mm film, photorealistic."
- Locked POV reaction: "One continuous shot, POV setting perspective, no cuts, no zoom, natural head
  movement, photorealistic, 35mm film grain."

## Body order after the opener

1. Environment with sensory detail. 2. Character block with reference tags and identity-lock language.
3. Secondary character block at the same detail level. 4. Beat-by-beat choreography with TEMPORAL
MARKERS `0-3s: ... 3-6s: ... 6-10s: ...`. 5. VFX inline in brackets. 6. Slow motion markers, write
`RAMPS TO SLOW MOTION` before impact and `SNAPS BACK TO REAL TIME` on resume. 7. Sound design block.

2.5 seconds per shot is the empirically optimal rhythm for multi-shot generations.

## Camera: state what it IS and ISN'T doing

Seedance misfires when camera intent is ambiguous. Explicitly negate: `no cuts`, `no zoom`,
`no stabilization`, `no smoothness at all`. Also `no 3D, no cartoon, no VFX aesthetic` forces
photoreal skin and texture even when the scene carries heavy VFX.

NOTE, this CONTRADICTS the EXM7777 rule that constraints must stay positive and negatives get ignored.
Both are practitioner claims. Reconciliation used in this skill: negation works as a STYLE/MODE switch
(no cuts, no zoom, no cartoon) and fails as a PHYSICS instruction (no blur, no shaking, lid never opens).

## Verbs

Proven to hit: snaps forward, lunges, sprints, weaves, chambers, drives, pivots, redirects, ducks, slips,
explodes outward, compresses, erupts, fractures, ripples. Avoid soft generic verbs: attacks, hits, fights.

## Identity anchors that measurably reduce face drift (stack them, redundancy helps)

`the same character` / `consistent across different scenes` / `maintain exact appearance from reference
image` / `no deformation, no drift, no face morph` / `Do not alter clothing category or primary color`.

Single-reference workflow: one clear front-facing portrait, neutral light, no motion blur, no occlusion.
Reuse the SAME reference across all shots, do not generate new refs per shot. Put all shots in ONE prompt
under a single `[identity_lock]` block.

Anti-drift fallback when the face morphs on take 1: SHORTEN duration (5 to 6 s instead of 10 s), tighten
the identity-lock language, and CULL references to the 3 most consistent rather than flooding with 9.

## Parameters

duration 5 to 8 for hero shots, 10 to 12 for multi-shot scenes, 4 for inserts, `auto` when unsure.
aspect 21:9 trailers, 16:9 broadcast, 9:16 vertical. resolution 720p default, 480p only for cost-capped
previews. generate_audio ON unless there is a reason. `fast` variant only for b-roll and previews, never
first-try for slow-mo, multi-shot or dolly-heavy prompts. Set a seed only once the composition reads.

## What to never ask the generator to do

- Four-plus simultaneous character actions in one shot. Motion coherence breaks, split into multi-shot.
- Readable text or logos inside the clip. Text rendering is unreliable, do it as an overlay.
- Conflicting lighting in one prompt ("bright noon" plus "neon night"). The model picks one and ignores
  the other.
- Dialogue longer than about 6 words on fast-cut shots. Lip-sync drifts.
- Real scoring through the video model's audio. Texture only is fine; score in a music model and mix.

## Iteration ladder

Block out shape with one 5 s `fast` pass at the intended framing, confirm composition, lock the seed,
upgrade to `standard` with the same seed and tighten camera and lighting, then extend and add shots only
after a single-shot version is clean. Keep a per-clip README with prompt, seed and variant.
