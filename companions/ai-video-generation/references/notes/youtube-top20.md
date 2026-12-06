# Tier B: YouTube, last 6 months

Method. Five searches run with yt-dlp on 14 Sep 2026: "AI video generation workflow", "Seedance 2
tutorial", "Veo 3 filmmaking", "AI short film how I made", "consistent characters AI video", 40
candidates each. Filtered to uploads on or after 2026-03-14, duration over 480 seconds, deduplicated:
**60 unique qualifying videos**. Ranked by view count, subtitles pulled for the top 26, of which
**22 had English subtitles and were exported and read**. Four of the top 26 had no English subtitles
(three Hindi-language channels and one short-form channel) and were dropped rather than guessed at.

Transcripts were read locally and are not included.

**Weighting.** This is the lowest-weight tier in the skill. Nothing here overrides a lab guide or our
own measured evidence. Claims that appear ONLY here live in the "One voice" section of `SKILL.md`.
Note also that most of these channels are sponsored by a platform (Higgsfield sponsors four of them,
OpenArt one), so tool recommendations are discounted and only technique is kept.

Depth of mining: 6 videos read in full, 6 read in substantial part, 10 mined by targeted search.
That is stated per video below rather than implied.

---

## The 22, by views

| # | Title | Channel | Date | Views | URL | Mined |
|---|---|---|---|---|---|---|
| 1 | 3-Step Workflow To Make Ultra-Realistic AI Ads | Higgsfield AI | 2026-06-23 | 547,362 | https://youtu.be/3rDs6FhFoUQ | full |
| 2 | How To Make an AI Animated Short Film (Full Workflow) | Higgsfield AI | 2026-04-09 | 438,016 | https://youtu.be/zYPgz6sOy74 | full |
| 3 | Master AI Filmmaking in 30 Minutes, Advanced AI Video Course | Dan Kieft | 2026-06-25 | 360,363 | https://youtu.be/e9ZupmL9BcM | full |
| 4 | 5-Step Workflow To Make Ultra-Realistic AI Short Films (Seedance 2.0 4K) | Higgsfield AI | 2026-07-02 | 337,710 | https://youtu.be/HSON-SoFz7s | full |
| 5 | How to Create AI Movies with Consistent Characters (FREE) | Google Flow Storyboard Studio | 2026-07-09 | 312,999 | https://youtu.be/JOaR-v2oPJg | targeted |
| 6 | GPT-6 Astra Finally Solves AI Video Editing (full guide) | Nate Herk, AI Automation | 2026-09-08 | 250,589 | https://youtu.be/o3IEkKXXXvo | targeted |
| 7 | How to Start Making AI Videos in 2026, Full Course | Youri van Hofwegen | 2026-04-20 | 234,850 | https://youtu.be/gY9KTfMGauU | partial |
| 8 | How to Turn a Storyboard into a Full AI Video in Minutes | Jack Vs. AI | 2026-05-24 | 232,807 | https://youtu.be/Is4wgEpPMJQ | partial |
| 9 | How to Build a Kids Animation Channel with AI (Full Workflow) | Jack Vs. AI | 2026-06-28 | 194,064 | https://youtu.be/NnvRMs_0UQ8 | targeted |
| 10 | How To Create Long AI Animation Videos With Consistent Characters, Kling 3.0 | Dan Kieft | 2026-03-31 | 193,362 | https://youtu.be/0CjArtUh_Wg | partial |
| 11 | This is How I Made an Ultra Realistic AI Short Film Using Seedance 2.0 in 4K | Higgsfield AI | 2026-07-07 | 192,000 | https://youtu.be/0HIRIT7px9Y | partial |
| 12 | How I Make Ultra Realistic AI Videos using Seedance 2.5 | Dan Kieft | 2026-09-01 | 186,267 | https://youtu.be/Zo8KaTs0l6k | partial |
| 13 | Seedance 2.0 is CRAZY for AI Filmmaking, Full Course | Dan Kieft | 2026-04-24 | 178,599 | https://youtu.be/ZghLm9MXVIY | partial |
| 14 | Best AI Video Generator for Beginners in 2026 | Youri van Hofwegen | 2026-07-22 | 147,719 | https://youtu.be/t13MM2XKn1I | targeted |
| 15 | Seedance 2.5 Tutorial: My Full Cinematic AI Film Workflow | Rourke Heath | 2026-08-08 | 144,770 | https://youtu.be/MY6f9xnYOwU | full |
| 16 | Learn AI Filmmaking in 8 Minutes (Full Step-By-Step Workflow) | The Bhavya Shah | 2026-07-27 | 140,304 | https://youtu.be/IiOKhg4RUrw | targeted |
| 17 | Seedance 2.0 Turned My Claude AI Storyboard Into a Full AI Video in Minutes | AI Bunny | 2026-06-21 | 139,727 | https://youtu.be/96q3KHK9KEE | targeted |
| 18 | Seedance 2.5 is an ABSOLUTE MONSTER, Master it in 20 minutes | Dan Kieft | 2026-08-07 | 138,774 | https://youtu.be/UxwV16jDglA | full |
| 19 | How to Start Making AI Videos In 2026 (Beginner to Advanced) | Youri van Hofwegen | 2026-08-11 | 133,446 | https://youtu.be/0GO3-JzQjzg | targeted |
| 20 | How to Make Long AI Videos with Consistent Characters (2026) | Isa does AI | 2026-05-18 | 128,073 | https://youtu.be/dOmKYJoRboE | targeted |
| 21 | I Made AI Videos That Got 6M Views and Started a Trend, Here's the Exact Workflow | kaye.creatives | 2026-08-08 | 112,992 | https://youtu.be/9ytfzZMnVn8 | partial |
| 22 | Seedance 2.5 Transforms iPhone Footage into Cinematic AI Videos | Dan Kieft | 2026-09-06 | 108,091 | https://youtu.be/FJfMTvZvX7w | targeted |

---

## Per video

**1. 3-Step Workflow To Make Ultra-Realistic AI Ads** (Higgsfield, 547k)
- Test candidate assets IN MOTION before locking them. "A face that looks great as a still might fall
  apart the moment it moves." Keep two or three candidates and decide on actual footage.
- A/B assets with the SAME prompt, swapping exactly one thing, hero or location, nothing else.
- Erase the extra face from a multi-panel character sheet: with several faces in one image the video
  model does not know which to grab and drifts.
- Generate locations at a three-quarter angle, never head-on. It gives the room depth for the model to
  hold on to when the camera moves, and a measurably better hit rate.
- Do not write "he dances". Choreograph move by move: two head nods, shoulder rolls one at a time, a
  knee dip, a finger snap, a quarter spin at the door. Generic motion language means nothing.
- Text cannot pin a location down. Build a SCHEMATIC image instead: mark the fire hydrant, lock the sky
  dancer to its right at twice a person's height, on the same line. Called "the number one hack".
- When a character must change state, build a SECOND reference sheet (dry hero and wet hero) rather
  than asking the model to sweat him up in words, because it improvises and the face drops off.
  "Images are cheap, videos aren't."
- Editing an asset in a second image model softens it into AI slop. Composite the edit back over the
  original in a photo editor, masking only the changed region, so skin and background stay original.
- The finished ad is the best few seconds of about 100 tries cut together.

**2. How To Make an AI Animated Short Film** (Higgsfield, 438k)
- Feed the PREVIOUS VIDEO into the next scene's generation along with the new key frame and the
  previous prompt. That is what carries style, character and a recurring effect across scenes.
- Prop sheets must show multiple angles, because the model needs to know the object from every
  direction to hold it across eight shots.
- One generation per scene, each under 15 seconds, purely to make the edit manageable.
- Deliberate under-specification can work: a character never described at all was invented by the model
  and kept consistent with the established aesthetic.

**3. Master AI Filmmaking in 30 Minutes** (Dan Kieft, 360k, spent over $1,000 in credits)
- Character sheets on a GRAY background, not white. White transfers into the generation and overexposes
  the character. Gray is neutral.
- One reference is not enough. Use THREE: the character sheet, a close-up, and a close-up detail sheet
  for skin and hair. A turnaround sheet alone has no face detail to lock on to.
- Better still, if the character is a real person, use real photographs rather than a generated sheet.
- Anything that must persist in the scene (a TV, a carcass on the ground) has to be attached AS A
  REFERENCE, not merely described, or it vanishes or morphs between shots.
- Generate at 480p to test the prompt, then re-run at 1080p. 840 credits versus 4,800.
- Three prompt formats: simple (camera, subject, action, further action, with each reference tagged to
  an image number), timeline (timestamps), and the timeline prompt WRITTEN IN CHINESE, because Seedance
  is a Chinese model and sometimes understands context better in Chinese.
- Timestamps are optional. "Shot one, shot two, shot three" works and lets the model set the lengths.
- Continuity between scenes: feed a screenshot of the previous generated shot back in as a reference,
  plus the new angle, then ask for the one change ("add a small carcass beside the man, keep everything
  else exactly the same, colour grading and framing").
- "No one really gets a perfect generation in one shot." Generate repeatedly and stitch the best
  segments of several takes into one clip.
- Voice consistency by prompt (age, accent, timbre described), by uploading an audio reference, or by
  video-to-video which carries your own recorded voice. If you record, use a proper microphone.
- Motion transfer: record yourself performing, then "have image one play the performance and dialogue of
  video one". Keep your recording's framing close to the target shot, and explicitly ask for background
  motion or the background comes back stiff.
- Hard text (a phone screen) should be filmed or composited, not generated.

**4. 5-Step Workflow, Seedance 2.0 in 4K** (Higgsfield, 338k)
- Gray background again, "after tons of testing", better than white OR black.
- The sheet needs one image where the face is clearly readable and one full body for the outfit, so the
  model does not have to guess either.
- Prop sheets get the same treatment as character sheets: gray, multiple views.
- Reject a prop sheet that looks flat. With no shadows or highlights the model renders the object as a
  2D cutout. Pick the sheet with visible depth and volume.
- "Your video quality depends mostly on this one image", the location. Examine it and regenerate if
  anything is off (levitating sneakers, headphones attached to nothing).
- No single best image model. Here GPT Image 2 produced flat props and Nano Banana Pro produced the
  usable one, the opposite of the ranking two other channels give.
- When the model keeps pressing the wrong button, draw a RED ARROW on the prop sheet pointing at the
  right one. Same family as the schematic trick.
- To show a video playing on a screen inside the scene, attach the clip as a video reference AND match
  the requested duration exactly, or the model invents content.
- If a location appears in only one shot, skip the asset and describe it.

**5. How to Create AI Movies with Consistent Characters** (Google Flow Storyboard Studio, 313k)
- Storyboard-first workflow across 20-plus scenes; character and voice are both pinned at the storyboard
  stage rather than per shot.

**6. GPT-6 Astra Finally Solves AI Video Editing** (Nate Herk, 251k)
- Editing-side automation. No prompt-craft rules extracted that are not better sourced elsewhere.

**7. How to Start Making AI Videos in 2026, Full Course** (Youri van Hofwegen, 235k)
- Decide the EMOTION before generating anything. It determines the lighting and the composition; skip it
  and every technical decision afterwards is made at random and the result feels cheap.
- Do not centre the subject. Rule of thirds, subject slightly off a vertical line.
- Use leading lines (roads, corridors, walls) to pull attention to the subject.
- A foreground element at the edge of frame (a railing) is enough to create depth.

**8. How to Turn a Storyboard into a Full AI Video in Minutes** (Jack Vs. AI, 233k)
- Build character and product reference sheets from a few phone photos at different angles with good
  lighting and a neutral expression; then reuse the identical reference set and prompt framework,
  changing only the style phrase at the end, to restyle the same character.

**9. How to Build a Kids Animation Channel with AI** (Jack Vs. AI, 194k)
- A fixed prompt framework applied per shot, with voice consistency handled inside the video prompt.

**10. Long AI Animation with Consistent Characters, Kling 3.0** (Dan Kieft, 193k)
- Always make a character sheet. Images are cheap: "make the best ones and make a lot of them, because
  you can make mistakes now. You don't want to make these mistakes when you're generating videos."
- Three image references per shot: character sheet, plus the specific others the shot needs.
- Kling 3.0 multi-shot puts several camera angles in one generation; supply a per-shot prompt and the
  character sheet so wardrobe holds across the shots.
- Use start frame and end frame with a simple edit instruction ("remove the guy and close the door") to
  author the change between them.

**11. Ultra Realistic AI Short Film in 4K** (Higgsfield, 192k)
- Write "three-quarter angle" into every location prompt. It adds volume and depth and gives the model a
  better sense of the distance between objects.
- When cutting to a new location or a flashback, set the COLOUR PALETTE explicitly in the prompt.
- When a scene reads basic, split it into MORE shots with varied framing: "in a good film, the movement
  alone isn't enough to carry the emotion. You need dynamic camera work to take over."
- Every single shot has to be a hook, or nobody watches.

**12. How I Make Ultra Realistic AI Videos using Seedance 2.5** (Dan Kieft, 186k)
- "Don't let the AI direct your art." Trim out motion you did not ask for. His first edit move is cutting
  the unrequested slow motion, which makes the clip read faster and more believable.
- His second edit move is adding zoom-ins and zoom-outs IN THE EDIT, to create movement the generation
  did not deliver.
- An accent needs more than "add an Irish accent"; it needs the delivery described.
- A non-cinematic starting frame cannot be rescued later. Spend the time at the image layer.

**13. Seedance 2.0 is CRAZY for AI Filmmaking** (Dan Kieft, 179k)
- Do not throw away rejected generations. A take rejected as a whole often contains one shot you use
  later.
- Expect to fix things with ordinary post: a mismatched voice was solved with a TV-speaker effect in
  Premiere. "You sometimes got to think out of the box and use traditional techniques to fix your AI
  videos."
- Video-to-video is the tool for putting footage on a screen inside a shot.

**14. Best AI Video Generator for Beginners** (Youri van Hofwegen, 148k)
- Model comparison. No transferable craft rule beyond what is better sourced above.

**15. Seedance 2.5 Tutorial: My Full Cinematic AI Film Workflow** (Rourke Heath, 145k)
- The LOCATION reference is what locks the colour grade for the whole project. Choose a real still whose
  grade you love (Pinterest, Cosmos) and generate your location inside that grade.
- Put a DURATION on a performance beat: "he laughs obnoxiously for half a second". Without it the model
  laughs for two seconds and the pacing dies.
- Add moving elements to the background deliberately, or the scene reads like a ghost town.
- Write the script as a director dictating: the camera shot first, then the actions, then what you hear.
- Bake camera body, lens, focal length, depth of field, halation and grain into the prompt prefix for
  every shot, so every cut looks shot on the same camera.
- Run THREE full generations and mine the best parts of each, then hand-trim the awkward silences.
- Add your own subtle grade and film grain in the edit so it does not look straight out of a model.
- A Blender camera move can be uploaded as a video reference to dictate exact camera motion.
- Claimed cost: $40 to $60 for one 30-second Seedance 2.5 generation. See the contradiction note below.

**16. Learn AI Filmmaking in 8 Minutes** (The Bhavya Shah, 140k)
- Compressed version of the asset-then-prompt-then-generate pipeline; nothing additional.

**17. Seedance 2.0 Turned My Claude Storyboard Into a Full AI Video** (AI Bunny, 140k)
- Plan first: asking the model to invent an entire film at once makes it decide pacing and inter-shot
  action simultaneously, and the result "can feel random or inconsistent".
- Put MULTIPLE storyboard panels in ONE image rather than one image per shot. Cheaper, and the style
  stays consistent across the sequence because it was drawn in one pass.

**18. Seedance 2.5 is an ABSOLUTE MONSTER** (Dan Kieft, 139k)
- The reference budget, stated precisely: 30 images, 10 videos, 10 audio clips PER REQUEST. The video
  clips must total 30 seconds or less between them, and so must the audio.
- And the restraint: "Would I recommend using that many references? No. Would Seedance? No." Their own
  guidance asks for ONE TO EIGHT distinct subjects across the subject reference images.
- Use the larger budget for DEPTH, not breadth: four angles of one face and four of the body beats one
  combined sheet.
- Keep audio references separated by role. Do not put music and voice in the same track.
- Reference-image prompt template: image type, subject, design, pose, environment, camera, exclusions.
- Shoot object references at 4:5, not 16:9, so the whole object fits the frame.

**19. How to Start Making AI Videos In 2026** (Youri van Hofwegen, 133k)
- Updated version of #7; same principles.

**20. How to Make Long AI Videos with Consistent Characters** (Isa does AI, 128k)
- Lock the story before touching a generator: "you are just translating something that already exists".
- Build three assets before any video: a consistent character, a full-body styled image of them, and a
  location. Each solves a different consistency problem and they work as a system.
- "The model has no anchor yet." Every generation afterwards references those three directly.

**21. I Made AI Videos That Got 6M Views** (kaye.creatives, 113k)
- Do not batch early. Run ONE generation on a new prompt and check the camera physics before batching
  variations.
- Test new prompts at 480p or lower before committing.
- ADD WIND. A character in a cloak outdoors standing completely still instantly reads as fake; a breeze
  in the hair and clothes makes the generation look "10 times more realistic".

**22. Seedance 2.5 Transforms iPhone Footage** (Dan Kieft, 108k)
- Shoot your own footage on a phone as the motion and performance source, then transform it. No special
  equipment needed.
- Put several different shots inside one generation rather than paying for six separate ones.
- Test at 480p first.

---

## What repeats, with counts

Counted across the 22 exported transcripts.

| Claim | Videos | Notes |
|---|---|---|
| Build a character sheet before generating video | 16 | The single most universal practice in the tier |
| Some form of consistency discipline is the core problem | 17 | |
| Named reference images are attached, not described | 13 | |
| The final clip is stitched from the best parts of several generations | **12** | Strongest craft rule in the tier |
| A first frame, last frame or previous shot is carried forward | 12 | |
| Voice or dialogue consistency handled explicitly | 11 | |
| Test at a lower resolution or cheaper tier first | 6 | |
| Timestamps or numbered shots inside one prompt | 5 | Note: a minority practice, matching the 32 percent in the measured Seedance corpus |
| Prop sheets as a separate asset class | 5 | |
| Gray background for reference sheets | 4 | All four assert it improves results; two explain the mechanism |
| Ambient motion (wind, foliage, background people) to defeat the dead frame | 3 | |
| A written shot list as one connected document | 3 | |
| The location image sets the colour grade for the project | 2 | |

## Contradictions found inside Tier B

1. **Which image model gives realistic skin.** Rourke Heath and Dan Kieft both say GPT Image 2 beats
   Nano Banana Pro, and Rourke calls Nano Banana Pro "plasticky". Higgsfield's own 4K walkthrough shows
   GPT Image 2 producing flat, depthless props and Nano Banana Pro producing the usable one, and
   concludes "there's no one best model that does everything perfectly". **Our own evidence sides with
   the third position**: Nano Banana Pro held our anchor set across seven frames with unretouched,
   believable skin. Treat model rankings in this tier as untrustworthy and test per asset type.
2. **Cost of a 30-second Seedance 2.5 generation.** Rourke Heath says $40 to $60. The fal list price for
   720p works out at about $14 for 30 seconds, and Runway's credit rate at 720p is about $9. The claim
   is plausible only at 1080p on a reseller. Do not budget from a YouTube number.
3. **Whether to use the full reference budget.** Rourke Heath emphasises 50 references as the headline
   feature; Dan Kieft, covering the same model, reports the vendor asks for one to eight distinct
   subjects and says he would not recommend using the full budget. Kieft's position matches our own
   evidence and the Higgsfield anti-drift guidance, and is the one this skill adopts.


---

# Second independent harvest (cross-check)

A second pass over the same five queries was run independently, with a slightly different candidate set
(20 videos, 16 of them shared with the list above). It is kept because it resolves things the first pass
could not, and because where two independent passes agree the claim is stronger.

## What it settles

- **"Veo 3 filmmaking" returns ZERO results after the 2026-03-14 cutoff.** Every Veo 3 video that ranks
  is older. Both passes found this independently, so the absence is real, not a query error. No Veo
  filmmaking content made either top 20 on its own merits.
- **One high-view candidate was lost to rate limiting, not to missing subtitles**: oi98KpzUdTc
  ("Create Consistent AI Characters with Google Whisk AI", 200k) failed subtitle download with repeated
  HTTP 429. Recorded so the drop is not mistaken for an editorial judgement.
- **Channel skew is severe.** Dan Kieft supplies 5 of 20 and Higgsfield AI 3 of 20. Cross-video
  agreement that involves only those two channels reflects one creator's house style, not independent
  consensus, and is discounted accordingly.
- **Nothing in this tier is measured.** Only one video (gY9KTfMGauU) ran an actual controlled
  side-by-side. Everything else is asserted. This is the single best reason Tier B sits at the bottom.

## Rules this pass adds that the first did not have

1. A face-lock or character-tag feature locks IDENTITY but not OUTFIT or HAIRSTYLE. A separate
   full-body styled reference is needed to hold the whole look. [dOmKYJoRboE]
2. Update the character sheet when the character's look changes mid-project. Do not keep reusing a
   stale sheet. [ZghLm9MXVIY]
3. Match the reference image's aspect ratio to the target video's aspect ratio. [dOmKYJoRboE]
4. A whip pan needs a stated duration AND labelled subjects, and must END on the same shot type it
   started on, or it reads as a broken jump cut. [0HIRIT7px9Y]
5. **Negation fails specifically on an actor's internal state.** "He's not crying" can make the model do
   the opposite; state it positively ("an anxious look"). Exclusion lists for unwanted objects, text and
   logos work fine. This is the sharpest statement in the corpus of the negation boundary this skill
   draws, and it was arrived at independently. [0HIRIT7px9Y, nuanced by UxwV16jDglA]
6. **If a whole batch fails the same way, the fault is the prompt, not luck.** Rewrite rather than
   re-roll. [0HIRIT7px9Y]
7. When one moment in an otherwise good take fails, screenshot the frame just BEFORE the failure and use
   it as a new start frame to regenerate only that transition. Do not re-roll the shot. [ZghLm9MXVIY,
   0GO3-JzQjzg]
8. Costume and prop state can flip between shots (helmet on, helmet off) with no textual cause, and
   duplicate copies of a character can appear. Fix with a start frame that already shows the correct
   state rather than relying on text. [ZghLm9MXVIY]
9. Keep visual style uniform across every element in a shot. A 3D-animated character against photoreal
   people reads as broken unless the mismatch is the joke. [0CjArtUh_Wg]
10. Prefer a model with a longer native per-clip duration for long-form narrative: fewer clips means
    fewer consistency seams. [dOmKYJoRboE]
11. Layer a continuous music bed under all the stitched clips. Per-clip generated audio only covers
    in-scene sound; the overlaid track is what makes several clips read as one piece. [dOmKYJoRboE]
12. Manual lip-sync fix: nudge the audio slightly earlier in post to correct drift on dialogue-heavy
    shots. [0CjArtUh_Wg]
13. To play two characters without a second actor, record each performance separately on a locked
    tripod at the same framing and composite. [FJfMTvZvX7w]

## Two contradictions this pass surfaces

- **Character sheets may be obsolete on Seedance 2.5.** One creator says that with 30 image references
  available he would no longer build a character sheet at all, and that feeding several raw
  single-angle photos as one grouped subject beats compositing them into a sheet. [UxwV16jDglA] This
  cuts directly against the sheet-first doctrine that 16 of the 22 videos treat as foundational, and
  against the Flick and shuohao pipelines. Unresolved. Worth one controlled test.
- **Whether voice needs separate handling.** Two creators treat inconsistent voice as a real failure
  needing a fix (video-to-video, an audio reference, explicit vocal prompting, or an ElevenLabs pass).
  A third states that locking the visual sheet in Seedance automatically locks a matching voice.
  [e9ZupmL9BcM and 0CjArtUh_Wg versus 0HIRIT7px9Y] Genuine disagreement, possibly version-dependent.

## Where the two passes agree, raising the count

- Gray reference-sheet backgrounds: 4 videos.
- Three-quarter angle on location and product references: 4 videos (first pass found 2).
- Three or more references per character for identity lock: 4 videos.
- Tag every reference inline by name or number: 5 videos, the most repeated mechanical habit.
- Test in motion before locking, because images are cheap and video is not: 6 or more videos, the
  strongest cross-cutting rule in the tier.
- Feed the previous CLIP, not just a still, as the reference for the next generation: 4 videos.
- Stitch the finished shot from the best slices of 4 to 9 generations: 3 videos here, 12 in the first
  pass by a looser match.
- GPT Image 2 preferred over Nano Banana Pro for skin: 3 videos. Still contradicted by Higgsfield's own
  4K walkthrough and by our own evidence. Unchanged verdict: distrust model rankings from this tier.
