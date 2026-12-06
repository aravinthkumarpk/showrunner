# YouTube top 20, second harvest

The second pass over the Tier B YouTube pool: a source list and 27 per-video notes (20 for the ranked top 20, 7 bonus), kept in `notes/yt-*.md`.

## Method note (important, the brief's recipe did not work)

A plain `ytsearch20` over the four queries returned only **3** videos inside the 6-month window, because YouTube search ranks by relevance, not recency, and `--dateafter` drops search entries wholesale. I rebuilt the pool by issuing each query against YouTube's own upload-date filter (`sp=` protobuf param: "this year", sorted by views and by date, two duration buckets, 60 results per combination), which gave 227 candidates over 8 minutes. I then probed `upload_date` on the 103 genuinely on-topic ones. **Exactly 27 survived** the `>= 20260314` plus `>480s` filter.

All 27 had English subtitles, so **zero substitutions were needed for missing subs**. Three (including the top two by views) initially failed on a YouTube rate limit (HTTP 429 / "sign in to confirm you're not a bot") triggered by parallel fetching; a slow serial retry recovered all three, so the list is not view-biased by the failure.

Query D ("short film craft") contributed nothing usable: it returns actual short films and paper-craft videos, not craft instruction.

## Ranked top 20

| # | Title | Channel | Views | Dur | ID |
|---|---|---|---|---|---|
| 1 | Master AI Filmmaking in 30 Minutes | Dan Kieft | 360,363 | 30:50 | e9ZupmL9BcM |
| 2 | Good Lessons from Bad Movies | Cinema Therapy | 240,232 | 27:03 | Qf8B5yPYcTc |
| 3 | Complete Guide to Sound Design any Video like a PRO | Abhay PS Rajawat | 152,781 | 10:55 | FjpnOstqBvs |
| 4 | Seedance 2.5 Tutorial: My Full Cinematic AI Film Workflow | Rourke Heath | 144,770 | 26:47 | MY6f9xnYOwU |
| 5 | Why RoboCop is a Directing Masterclass | Rowan J Coleman | 107,306 | 12:46 | -aPzMg8kFP4 |
| 6 | We Rank the Best MATCH CUTS in Cinema History (EP 02) | Lazy Lakshay | 99,341 | 28:28 | uw8IlK-CWU0 |
| 7 | Why Total Recall is a Directing Masterclass | Rowan J Coleman | 82,224 | 10:26 | 0PLY8dMYl7s |
| 8 | The Ultimate FLOW EDIT Guide | Art 3 Studio | 67,765 | 13:14 | BtEJiXNA1kg |
| 9 | How To Film YOURSELF, Solo Cinematic B Roll Demo | Sean Kitching | 67,300 | 22:08 | QL7_qs0ws70 |
| 10 | Why Starship Troopers is a Directing Masterclass | Rowan J Coleman | 63,593 | 12:38 | LqfMdwBUX28 |
| 11 | Fincher's Directing Masterclass: Psychology of the Frame | Rory Anderson | 50,370 | 22:16 | yWpak2tO4Os |
| 12 | This AI Filmmaking Workflow Changes Cinematography Forever! | Curious Refuge | 49,118 | 20:06 | 4wva-82hHJ0 |
| 13 | How I Film + Edit Cinematic Car Videos | The Car Video Guy | 34,512 | 34:37 | Y_orXasL57Y |
| 14 | How Pro Editors Use B-Roll | Inside The Edit | 28,360 | 9:52 | 9jRZIqPQHm8 |
| 15 | How to Make Cinematic Fight Scenes with AI | Jack Vs. AI | 25,405 | 23:55 | Dh221nmMeQ8 |
| 16 | The Editing Trick That Won Best Picture | This Guy Edits | 20,722 | 28:32 | ngN8WTPFaNw |
| 17 | How To Make Cinematic AI Films With Kling 3.0 | Rourke Heath | 15,879 | 53:05 | KrEO2Hzv-PY |
| 18 | We Rank the BEST & WORST Cuts in Cinema History (EP 03) | Lazy Lakshay | 15,708 | 36:53 | 2s_e1mpc_-w |
| 19 | Cinematography and Visual Storytelling | Proko | 10,044 | 2:06:48 | NGxRvZRr7i0 |
| 20 | How I Turned My Emotions Into a Short Film | Tim Runia | 10,034 | 14:37 | nAEsQ4ghSd4 |

Subs: 16 auto-generated, 4 manual (FjpnOstqBvs, uw8IlK-CWU0, 2s_e1mpc_-w, Qf8B5yPYcTc).

## 15 strongest craft points, with convergence across the 20

1. **Lock screen direction per character and hold it even when they are not in the same frame** (7/20). Quaid moves right-to-left for a whole subway chase; the viewer infers a collision from two clips that never share a frame. The most portable fix for incoherent AI action.
2. **Shot size assigned by function, not by taste** (6/20). Throws and slams wide, punches and kicks medium, close-ups reserved for reactions. Plus the monotonic ladder: every return to a subject is tighter than the last.
3. **Never ship one generation** (6/20). Run 3 to 5, mine the best 2 to 3 second segment from each. Budget: about $1/sec at 1080p Seedance 2.5, 3 to 5 generations per usable angle. The shot-footage version is "10 takes of the same move, stabilisation cannot rescue a bad take".
4. **Audio leads picture on every cut** (6/20). J-cut the incoming line under the tail of the outgoing shot. It hides the frames where the generated eyeline was wrong, and a straight cut leaves a gap the brain registers as a jump.
5. **Multi-image reference sheet per character and per persistent prop** (6/20). Three references minimum (turnaround, close-up, skin/hair detail sheet), indexed by name inside the prompt text. Any prop without its own reference disappears across the cut.
6. **Shot-length ramp into impact, then release** (6/20). Long, shorter, shorter, hit, then breathe. Concretely: 3s / 1.5s / 0.8s in a 35-second film. Related and testable: cut **one frame before** the beat drops, because landing on the beat reads as late.
7. **A fixed camera and style block reused verbatim at the top of every prompt** (5/20). Camera body, lens, focal length, DOF, halation, grain. Identical wording across shots is what makes independently generated clips read as one film.
8. **The location sound bed is what makes a generated shot read as real** (5/20). Mix targets given as a grid: dialogue 0 to -3 dB, music -20 to -25, SFX -12 to -15. Place SFX by waveform **peak** on the cut frame, not by its start.
9. **A foreground layer in every frame** (5/20). Half-open door, wing mirror, heads. Costs nothing and is the standing fix for a shot that is technically fine and visually dead.
10. **Eye-trace: keep the viewer's landing point in roughly the same frame region across cuts** (4/20). Center-weighting is why short-form can cut fast without straining the eye.
11. **The location reference image locks your grade for the whole film** (4/20), so pick it for its grade first and its content second.
12. **Withhold one angle or device for the story turn** (4/20). Cover the profile shot for the whole scene and do not use it until the moment things change.
13. **Repair with a targeted image edit, never a full re-roll** (3/20). Each regeneration pass degrades overall quality; take the good generation into a raster editor and paint out the one bad element.
14. **Deep depth of field for spectacle and suspense** (3/20). See contradictions below.
15. **Grey reference background with visible tracking points, not white and not green** (2/20). Low count but two fully independent sources converge: white bleeds back as an overexposed subject, and the tracking marks let the model infer parallax.

## Contradictions worth testing (both sides named in the notes)

- **Shallow DOF vs deep focus.** Against the dominant "bokeh is cinematic" prompt habit: suspense needs goal, path, obstacle and threat legible in one frame, and spectacle needs deep focus or extras become blurry smudges and the scale dies. (Total Recall, Starship Troopers)
- **LLM-written prompts.** Rourke Heath claims LLM prompts wreck roughly 90% of Kling 3.0 generations, with two falsifiable tells (unrequested slow motion, morphing). Jack Vs. AI runs every prompt through Claude against a framework file. Same batch, flat disagreement, worth a head-to-head per model.
- **Fast cutting equals energy.** Spectacle needs *restrained* editing; two-frame cuts plus speed ramps destroy spatial legibility.
- **Invisible sound mix.** Fincher shifts sound perspective on **every** cut to manufacture anxiety, and stages "the world's quietest fight" against loud-chaos action mixing.
- **The 3-second hook.** Optimising the hook now hurts, because completion rate is weighted equally.
- **"Stop replaying your timeline."** Tim Runia argues the opposite for emotional pieces.
- **Long wide takes showing real choreography** (the John Wick orthodoxy) expose "the air" between stunt beats.
- **Prompt in English.** Seedance is a Chinese model and parses context better in Chinese.

Caption fallback: a serial yt-dlp retry recovered all three stragglers, so no other tool was needed.
