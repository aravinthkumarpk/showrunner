# ReelBench video-shots and video-sync: measure, then judge, then reconcile

Tier A, production tooling. Source: `skills/video-shots/SKILL.md` in https://github.com/eternityspring/reelbench-skills (bundled here under `third_party/reelbench-skills/`)
and `video-sync/SKILL.md`. Author 烁皓 / eternityspring, same author as shuohao-skills.
Chinese source, rules translated.

## The principle (adopt this for our own QC)

> Shot boundaries are MEASURED, not eyeballed.

The least reliable thing a model does when watching video is report time. "About 3 seconds" versus
"2.97 seconds" is not a difference of precision, it is the difference between a usable table and an
unusable one. So the division of labour is drawn as a hard line:

| Who decides | What | How |
|---|---|---|
| CODE | cut points, shot duration, total length, frame rate | ffmpeg scene detection plus ffprobe, two decimal places |
| CODE | measured motion per shot | median of the frame-difference curve over the shot interval, both ends trimmed to avoid the spike at the cut |
| MODEL | shot size, category, camera move, frame description, rhythm role | judged from key frames, and ONLY these |
| CODE | whether the model's judgement is true | 15 quality gates, reconciled line by line |

**The hardest gate is camera-move reconciliation.** If the camera really moved, the pixels cannot have
stayed still. So a claim of push, pull, pan, truck or track with measured inter-frame change near zero
is BLOCKED outright. This is named as the commonest hallucination when a model analyses footage.
The reverse (claims static, measures high motion) is NOT blocked, only flagged, because a locked-off
camera in front of a dancer produces the same frame difference.

**When the a/b frame comparison and the measured motion disagree, believe the measurement.**

## Workflow worth copying

- Two key frames per shot, at 15 percent and 85 percent of its length. `a` frames show content,
  `b` frames show the camera move. Same cell, before and after, and whether the framing changed is
  obvious at a glance.
- Read the CONTACT SHEET first, single frames only for the few shots you cannot call. One contact sheet
  is 20-odd shots; paging through a whole film one frame at a time is a waste.
- Batch size for judgement is 25 shots, exactly one contact sheet.
- Fill order: shot size, then category, then camera, then frame description, then rhythm.
- Check the seed line before doing anything: an average shot length in the teens with too few shots means
  the detection threshold is too high (drop to 0.15 for dark, slow, or same-setup dialogue films); many
  more shots than you counted by eye means it is too low (raise toward 0.4). A three-minute film seeds in
  seconds, so running it twice beats settling for a bad draft.
- Scene detection fails in two predictable places: it MISSES cuts on dissolves and dark-to-dark, and it
  ADDS cuts on handheld shake and flashes. An `a` frame and a `b` frame that are plainly two different
  scenes is proof of a missed cut. Fix with explicit split and merge, which renumbers and recomputes
  duration and motion; hand-edited boundaries fail the gate.
- Machine fields (`start`, `end`, `seconds`, `motion`, `seedCuts`, `meta`) may not be edited by the model.
  Editing them is fabricating evidence and the gate names you for it.
- When a shot is split or merged, its descriptions are CLEARED, not carried over. Whether the two halves
  are the same thing has to be looked at again.

## The rhythm field, which is the one that answers flatness

`rhythm` answers "why has the viewer not scrolled away yet". Eight roles, pick one per shot: hook, setup,
escalation, accent, turn, payoff, breath, close. Plus one sentence on what the viewer sees at this moment.
It is optional, but all-or-nothing: mark every shot or none, and the gate blocks a half-filled table.

Once filled, validation flags three things automatically:
1. Does the opening have a HOOK.
2. Does the PAYOFF have setup in front of it.
3. Are there SIX CONSECUTIVE SHOTS with a flat rhythm role.

That third check is exactly the diagnostic for a flat cut.

## Other gates worth stealing

Timeline contiguous and starting at zero; `seconds` equals `end` minus `start`; shot numbers contiguous;
shot size, category and camera each from a closed vocabulary; frame description checkable (at least 8
English words, no filler-word list, and may not begin "This shot..."); no duplicate frame descriptions;
subjects reconciled against the cast list; CATEGORY MUST HAVE EVIDENCE (a dialogue shot must have a line,
a title card must have on-screen text, a reaction must name who is reacting, an empty-scene shot may not
contain a person); boundaries must come from detection unless declared as a manual cut; key frames present.

A skipped gate is NOT a passed gate, and the report must say why it was skipped.

## Boundaries

No speech transcription (burned-in subtitles only), no face recognition or automatic character merging,
NO judgement of whether the film is good. The report gives facts and statistics only.
