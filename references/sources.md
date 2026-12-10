# Sources

Every public source this skill draws on. The two case films (Film A and Film B) are the author's own work and are described only in `learnings.md` and `taste-library.md`.

## brag (latent-spaces/brag, MIT)

https://github.com/latent-spaces/brag. Seven rules were folded in from it:

| Rule | brag file | Where it lives here |
|---|---|---|
| Reading time: label at least 0.8 s settled, sentence about 0.3 s per word, counted from when the whole line is on screen; fast in, then hold | `skills/brag/SKILL.md`, `references/step-2-plan.md` | `techniques.md` section 7; `critic.md` read time gate; `board-format.md` check 5 |
| Mid-transition stills before any full render; stagger or dip, never a plain crossfade between busy layouts | `skills/brag/SKILL.md` | `pipeline.md` section 5; SKILL.md step 5; `critic.md` seams gate |
| Poster baked into frame 0, same duration and frame count, audio copied | `references/step-4-deliver.md` | `scripts/poster.sh`; `pipeline.md` section 7; SKILL.md step 6 |
| 1 to 3 strong cue locks; up to 0.15 s for a major reveal, 0.10 s for a smaller entrance | `references/step-3-compose.md`, `references/audio.md` | `techniques.md` section 7; SKILL.md steps 2 and 3 |
| Effects in the music's key and space, soft under the music | `skills/brag/SKILL.md`, `references/audio.md` | `techniques.md` section 8 |
| Subtle audio-reactive treatment; no visualisers, strobing or text scaling | `references/audio.md`, `references/step-3-compose.md` | `techniques.md` section 8; `scripts/envelope.py` |
| WCAG contrast gates as an error; zero text checked is unverified, not a pass | `references/step-4-deliver.md` | `scripts/contrast.mjs`; `critic.md` contrast gate; SKILL.md step 6 |

brag also bundles music by ende.app (CC BY 4.0, Sascha Ende; credit "Music by ende.app") and 13 CC0 effects (8 by Kenney, 5 keypresses by unicae_games).

## Code-rendered video repos (read, not run)

- https://github.com/lemomo-ai/lemo-opuscar (DIRECTOR.md, TECHNIQUE.md; gallery https://lemomo-ai.github.io/lemo-opuscar/)
- https://github.com/Vincentwei1021/mg-styles-15 (template.md, rubric.md; gallery https://vincentwei1021.github.io/mg-styles-15/)
- https://github.com/mexicat/pdoom-video (ENGINE.md, TREATMENT.md)
- https://github.com/JohnHeibel/ClaudeAnimationBase (ANIMATION_GUIDE.md)
- https://github.com/JohnHeibel/PDoomVideo
- https://github.com/joeseesun/opus-video-prompts (prompts #15 and #16 by @twoclipping)
- https://github.com/alchaincyf/huashu-motion (references/director.md, references/rhythm.md)

## Taste references

- Google, Gemini 4 Argon: https://x.com/Google/status/2110041297360699856
- Glaido: https://x.com/glaido_AI/status/2110791247950758386
- @twoclipping UI morph loop: https://x.com/twoclipping/status/2103273003555402193
- Taxtello: https://x.com/daniel_haida/status/2104139720829636937
- mexicat P(doom): https://www.youtube.com/watch?v=5EoO5413dBY
- The Slopcore films by anabology (ESCAPE VELOCITY, CLODYSSEY, BLISS), from their making-of notes

## The Launch Video Playbook (Signalful)

Gokul Rajaram, "The Launch Video Playbook", Signalful, 9 Dec 2026: https://www.signalful.com/p/the-launch-video-playbook. It watched nine AI launch videos frame by frame and compared their views on X. Only the introduction and rule 1 were free to read; rules 2 to 9 are known here by their titles, so where this skill words them, the wording is ours.

| Rule | Where it lives here |
|---|---|
| 1. Write the one-page press release before the script | `launch-brief.md`; SKILL.md step 0.5 |
| 2. Give people something to argue with | `grill.md` question 24 |
| 3. Attach the launch to a conversation already happening | `grill.md` question 25 |
| 5. Run 60 to 120 seconds | SKILL.md "Two formats"; `launch_check.py` length gate |
| 6. Put the payoff in the first five seconds | `board.mjs` payoff rule; `board-format.md`; `launch_check.py` payoff gate |
| 8. Keep the frame moving, and cut it 10% faster | SKILL.md step 5 trim pass; `check.py` pace gate; `launch_check.py` opening and moving gates |
| 9. Make it work on mute, and cut it down for every channel | `launch_check.py` mute and channels gates; SKILL.md step 6 deliverables |

## Storytelling craft (Lenny's podcast and newsletter)

- Matthew Dicks: https://www.youtube.com/watch?v=J4wguyJZI6A
- Nancy Duarte: https://www.youtube.com/watch?v=-kHkWgjGD7U
- Andy Raskin: https://www.youtube.com/watch?v=dkVJnaxDlXE
- Tony Fadell: https://www.lennysnewsletter.com/p/father-of-the-ipod-and-iphone-on
- Mihika Kapoor: https://www.lennysnewsletter.com/p/how-to-ship-like-a-startup and https://www.youtube.com/watch?v=uDq6_CPaRjM
- Josh Miller: https://www.youtube.com/watch?v=AZpo5785v8A
- Bob Baxley: https://www.youtube.com/watch?v=X-83gvgVaWc
- Wes Kao: https://www.youtube.com/watch?v=BIvVGhy_VxU
- Seth Godin: https://www.youtube.com/watch?v=UyWTDmDjNy4
- Billboard post (Bland, Vanta, Brex): https://www.lennysnewsletter.com/p/when-and-how-to-run-a-billboard-campaign
- Product Hunt guide: https://www.lennysnewsletter.com/p/how-to-successfully-launch-on-product-hunt-when-its-right-for-your-startup
- 60 ideas (launch videos): https://www.lennysnewsletter.com/p/60-ideas-to-boost-your-growth
- Drew Houston: https://www.youtube.com/watch?v=egdYKLBswgk
- Pixar's story rules and Andrew Stanton's TED talk on story
