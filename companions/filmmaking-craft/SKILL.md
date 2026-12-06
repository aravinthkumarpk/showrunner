---
name: filmmaking-craft
description: >
  Cinematography, directing, editing and sound craft for very short films, drawn from
  Scorsese, Kurosawa, Deakins, Murch, Lubezki, Tarkovsky and the Malayalam new wave, with
  every rule carrying its provenance. Use when writing or reviewing a shot list, storyboard
  or prompt for a 30 to 40 second film; when choosing a lens, a light, a camera move or a
  cut; when deciding shot lengths, rhythm or where the score goes; and above all when a cut
  is described as flat, static, rhythmless, lifeless, "no pause", "music laid on after", or
  when a film looks good frame by frame and does not work as a film. Triggers: film craft,
  cinematography, directing, film editing, shot list, storyboard, rhythm, pacing, shot
  length, cuts per minute, coverage, blocking, lighting, lens choice, camera move, sound
  design, score, the rule of six, why does my cut feel flat.
---

# Filmmaking craft for a 36 second film

Provenance is on every rule. `[n sources]` counts independent documents asserting it, and those
rules come first. `From the masters` is one master only. `One voice` is YouTube only, lowest
weight. Contradictions are kept. Sources in `references/sources.md`, notes in
`references/notes/`, measured data in `references/shot-data/`, re-run steps in
`references/method.md`. For prompt syntax and model parameters use `ai-video-generation`.

Three questions decide a short film: where does the eye go in this frame at this instant, what
is moving and why has it not stopped, and what does the cut buy against what it cost.

## Weighted rules

**Declare one centre of attraction per shot, and point every department at it.**
[4 sources: Scorsese visual literacy, Murch masterclass, Murch rule of six, Dileesh Pothan]
Scorsese frames directing as "how do you point the audience's eye". Pothan: "there needs to be
a centre of attraction", with every department working toward it. Murch: know where 90% of the
audience is looking at the cut, and put something there in the incoming shot. Actionable: every
prompt names what the eye lands on first, and light, blocking and focus agree.

**Name the light source in one sentence, or the image reads as generically lit.**
[4 sources: Deakins workshop, Deakins technical, Lubezki, Shyju Khalid]
Deakins asks first on every set: "where is the light coming from". Lubezki calls light "the
broth that contains the soup" and says most directors "just use it to be able to see".
Actionable: "sodium street lamp through a grille, camera side", never "moody lighting".

**Put something moving in the background of every frame.**
[3 sources: Kurosawa via Every Frame a Painting, Tarkovsky, Scorsese visual literacy]
Kurosawa puts weather in every film's backgrounds: "even when people are still, there's rain in
the background to draw your eye". Tarkovsky's test for time flowing through a shot is the
quivering reed that reveals the current. Actionable: wind, water, smoke, rain, dust, a curtain,
breath, traffic behind glass. The cheapest fix for a dead generated frame, and the one Film B's
rough cut skipped in all ten shots.

**A camera move needs a beginning, a middle and an end, tied to a subject action.**
[3 sources: Kurosawa on cameras, Kurosawa via EFAP, Deakins technical]
Kurosawa: "The camera should follow the actor as he moves; it should stop when he stops",
or "the audience will become conscious of the camera". The named failure is a move with no
beginning or end, which is exactly generated camera drift. Deakins: a real move is often
three moves, each third named. Actionable: write the move as a sentence with a trigger and a
stop, never as a label.

**Specify the place in constraining nouns, and write the exclusions.**
[4 sources: Scorsese BFL, Scorsese Jefferson, Lijo method, Rajeev Ravi]
Scorsese does not ask for an atmospheric old town. He asks for a town, not a village, not a
city, gnarled and almost medieval, streets narrower and cobblestoned. He praises the Lumieres
for "what was left out of the frame". Lijo: "the place is definitely a character in a film".
Actionable: a stack of specifics and exclusions. "Generic Indian street" is the failure.

**Cut what is not working, whatever it cost to make.**
[3 sources: Kurosawa on editing, Murch rule of six, Shyju Khalid]
Kurosawa: "If it is not interesting, it simply isn't interesting", and effort bias is "the
most dangerous of all attitudes" in the cutting room. Actionable: a generated shot that took
forty attempts has zero claim on the edit.

**Restraint beats inflation, and silence is a material.**
[3 sources: Dileesh Pothan, Shyju Khalid, Kurosawa on editing]
Pothan added silences to make "a drier film". Shyju Khalid: Pothan "didn't want to make the
scenes louder or bigger for commercial purposes". Kurosawa: "You don't need what you don't
need." At 36 seconds, budget one shot with no voiceover and one real drop in the sound.

**Looking unlit takes a lot of light, and a flat image needs contrast, not exposure.**
[3 sources: Shyju Khalid, Deakins workshop, Lubezki via Variety]
Shyju Khalid on Nayattu: "I had to use a lot [of] lights to make it look real." Deakins on a
flat setup: "it needs something to give it contrast", and separately, "there's much too much
light". Lubezki's no-lighting Revenant was "planned out quite brilliantly". Actionable:
available light is a look you engineer. Ask for a hard shaft or a silhouette, not a brighter
key.

**Camera height, angle and distance are three separate decisions.**
[2 sources: Scorsese Jefferson, Deakins technical]
Scorsese on the Lumiere train: "if the camera had been placed even a little bit differently the
audience probably wouldn't have reacted the way they did." Deakins wants the lens "three or
four feet off the ground" to follow a child. State lens height, or it defaults to adult eye
level, the AI house style.

**Pre-visualise cheaply, then commit.**
[2 sources: Scorsese BFL, Lijo Angamaly]
Scorsese generates images to find staging "much much quicker". Lijo rehearsed the Angamaly
single take "with a normal phone". Generate to decide, not to browse, one variable per pass.
Scorsese's whole correction loop is "Yeah, even narrower."

## From the masters

Single-source rules, kept because the source is authoritative.

- **Rank every cut by six criteria, weighted.** Emotion 51, Story 23, Rhythm 10, Eye-trace 7,
  two-dimensional plane of screen 5, three-dimensional space of action 4. When a cut will not
  work, "sacrifice your way up, item by item, from the bottom". Break spatial continuity
  freely, never emotion. [Murch] The most useful rule we have for generated film, where
  shot-to-shot space never truly matches anyway.
- **Choose the last frame of every shot to be iconic.** "there's like a little flash bulb that
  goes off at the end of every shot, and those ending images are imprinted." Test: lay out the
  end frames of your film as stills and see whether they read as the film. [Murch masterclass]
- **Shape an emotional curve; do not go for the jugular every time.** [Murch]
- **Rhythm is time moving inside the shot, not the length of the pieces you join.** A shot with
  no internal change of time is dead however you cut it. Use Tarkovsky to judge whether a shot
  is alive, Murch to decide the order. [Tarkovsky]
- **Give the camera a job that states the character's status.** "He's like royalty. So the
  camera has to convey that he's led into the inner sanctum." [Scorsese BFL]
- **Cast with lived contradiction, not a type.** The driver is in his 40s but looks 60. That
  gap is what makes a generated face read as a person. [Scorsese BFL]
- **Give each character one repeated physical gesture.** At 36 seconds it is all the
  characterisation you get. [Kurosawa via EFAP]
- **Change direction between consecutive shots.** [Kurosawa via EFAP]
- **Assign each angle a distinct role:** orthodox, decisive, wild. [Kurosawa on cameras]
- **Never substitute a zoom for a move.** A zoom reads as a camera operating itself.
  [Kurosawa on cameras]
- **Use wide lenses even in close-up**, so you still feel the environment, the light changes,
  the wind. [Lubezki]
- **Cut away to one small natural detail, declaring more world than the plot needs.** What
  separates a film from an ad. [Lubezki via Variety]
- **Build one uncontrolled element into each shot**, and hold time apparently still while the
  story advances underneath. "The energy you feel and witness without planning for something
  is the best part of cinema." [Rajeev Ravi]
- **Block the move on the empty location first, then add the crowd.** In chaos the characters
  must never leave frame; the crowd flows through. [Lijo]
- **Give generated subjects weight, ground contact and occlusion.** "I am never convinced
  about a VFX animal on screen." [Lijo] The audience detects weightlessness.
- **Do the complex shot because it is right, never because it is impressive.** "When somebody
  says oh that shot was incredible, you wonder if you failed." [Lubezki]

## One voice

Only in the YouTube tier. Lowest weight, kept because each is specific and testable. Full set
and per-video notes in `references/notes/youtube-top20.md` and `references/notes/yt-*.md`.

- **Cut the film before you generate it.** Rajamouli's unit has "80% of the scene cut ready
  before the actor comes on the set". Build the timeline from stand-in frames first, then
  generate into the gaps the cut demands. [Fusion Flix, 116k views]
- **Directing is making fast moments slow and slow moments fast.** Fincher reduces the job to
  editing behaviour over time, then inverting a beat's expected pace. Name which shot in your
  36 seconds is slower than its content wants, and which is faster. [Rory Anderson, 11k views]
- **The modern "cinematic" look is an accident, and it is the generated default.** Dim, murky,
  desaturated, shallow, teal and grey came from soft Kino Flo sources meeting very sensitive
  sensors around 2011, not from taste. Skin-tone exposure tracks it: roughly 55 to 65 IRE
  before 2010, 45 to 60 through the 2010s, 35 to 50 now. Pick a face IRE before grading and
  hold it. The named fix is a strong edge light, "not in favour anymore". Prompt for
  "cinematic" and you get the mud. Prompt for the edge. [tographer, 76k views]
- **Grade for the delivery path, not the timeline.** "Making things darker is the absolute
  worst for video compression." A film landing on LinkedIn or in a deck must survive
  re-encoding, so check it after upload, not before. [tographer, 76k views]
- **Deep focus, not shallow, makes a space legible.** Verhoeven's action reads because deep
  depth of field shows the goal, the path and the obstacle in one frame, against "the tiresome
  shallow focus blurry backgrounds we see in so many movies today". Directly against the
  generated default of everything bokeh. [Rowan J Coleman, 82k views]
- **Keep screen direction consistent across cuts.** Independently generated shots share no
  space, so vector is the only continuity available: right to left stays right to left until
  you mean it to change. [Rowan J Coleman, 82k views]
- **Introduce a character with silhouette, then backlight, then the face**, centre framed,
  crowd looking up. A copyable recipe for one shot. [Fusion Flix, 116k views]
- **Fix the voice track's performance before cutting any picture to it.** Dialogue editors
  remove false starts, filler and uneven pauses first, and only then "paint B-roll around
  this". Film B's order was the reverse. [Inside The Edit, 6k views]


## Contradictions, kept

- **Cut versus unbroken take.** Murch: the no-cut film is less immersive, not more, and "has
  a limited shelf life". Lubezki and Lijo build long takes precisely for immersion. Our
  references split the same way, 93.6 cuts per minute against 2.0. Both work. The failure is
  landing between them.
- **Invisible versus felt cut.** Kurosawa cuts on movement so the edit disappears. Murch drops
  the cut on action for an iconic end frame, accepting the shock. Choose per cut.
- **Long versus wide lens for naturalism.** Kurosawa shoots long from a distance so performance
  reads unforced; Lubezki goes wide even in close-up so the world stays attached. Pick by
  whether the shot's subject is the person or the place.
- **Where life comes from.** Kurosawa calls editing "a process of breathing life into the
  work". Tarkovsky holds the life is already in the shot and editing merely joins.
- **Generated reference images.** Scorsese makes them the core of previsualisation. Rajeev Ravi
  warns image bombardment "has become a pain" and prefers oblique reference. Synthesis:
  generate to decide staging, not to decide look.
- **Available light.** Rajeev Ravi organises around light he did not make. Shyju Khalid lit
  heavily to look real. Deakins refuses naturalism as a goal: "those are just styles one
  chooses, just like one would choose expressionism."

## Applied to the references

Measured data in `references/shot-data/`, method in `references/method.md`.

| | BKU montage | Neubert | Escapation | Film B rough cut v1 |
|---|---|---|---|---|
| Duration / shots | 11.54 s / 19 | 30.12 s / 2 | 30.08 s / 2 | 36.00 s / 10 |
| Cuts per minute | 93.6 | 2.0 | 2.0 | 15.0 |
| Median shot | 0.48 s | 15.06 s | 15.04 s | 4.25 s |
| Longest ÷ median | 4.67 | 1.16 | 1.00 | 1.18 |
| Motion median | 45.25 | 3.30 | 2.38 | 3.48 |
| Visual change per second | 1.108 | 0.022 | 0.021 | 0.113 |
| Camera moves | 13 of 19 | 2 of 2 | 2 of 2 | 0 of 10 |
| Audio jump percentile at cuts | 41 | n/a | n/a | 54 |

**Why the BKU montage feels alive.** It obeys the movement rules at maximum: motion median
45.25, 1.108 units of visual change per second, and 13 of 19 shots reframe inside themselves,
so no frame is ever dead (Tarkovsky's time inside the shot). It has a real pause: shot 1 holds
2.24 s at a flat luminance of 58 while the music ramps, 4.67 times its own median, so
stillness registers as stillness (Murch's emotional curve). The first cut lands on the arrival
of the music, not a beat inside it. Then 17 shots sit on a 12-frame grid at 25 fps (0.48 s,
125 bpm), broken deliberately twice, short at 0.32 s and long at 1.08 s, which is shot length
as authorial signature rather than a metronome. Every shot is born out of black, luminance 17
for two to four frames then ramping over three to five, so 40% of each shot is a built-in
flashbulb (Murch's end frame). One face carries all 17 shots in different light and wardrobe.
And the audio jump percentile at cuts is 41, below the track's own median: the bed runs
unbroken through all 18 cuts, so the picture was cut to the music.

**Why the Neubert ad works with two images.** Same rules, opposite route. One continuous
17.46 s pull-out carries the whole argument: SSIM head to tail 0.612, so the image is
completely transformed, but at 0.022 per second, slowly enough that the viewer never catches
it happening. The transformation IS the thesis, the man shrinking to a speck, so "you deserve
your time off" arrives already proven before the words appear (Scorsese: one well-chosen angle
interprets and tells a story by itself; Tarkovsky: never state the idea, present the
observation). Motion never reaches 0 in either shot, and the second holds all three text cards
over one unbroken aerial so the copy never competes with a new image. Two shots is enough
because both are alive.

**Why Film B's rough cut v1 is flat.** Film B is the author's own abandoned generated film. Every verdict is a measured rule violation.

*Static*: camera static in 10 of 10 shots, head and tail keyframes near identical, so not one
move has a beginning, a middle and an end. Motion median 3.48, and 4 of 10 shots under 2: the
dead frame, no weather, no smoke, nothing behind the subject that moves.

*Flat*: 0.113 units of visual change per second, ten times slower than the montage and five
times faster than the ad. It commits to neither strategy and gets the benefit of neither.

*No pause*: the longest shot is 1.18 times the median, so nothing reads as held. A pause is
only a pause at several times the prevailing shot length; the montage's is 4.67.

*No rhythm*: cut points 4.50 / 6.04 / 7.50 / 9.00 / 12.50 / 17.00 / 21.00 / 26.00 / 31.00 are
generation clip lengths laid end to end, ending 5.00, 5.00, 5.00, the generator's ceiling
three times running, so the film decelerates into a metronome exactly where it should land. No
cut was chosen; each is where a clip ran out, the opposite of Murch's iconic end frame.

*Music laid on after*: the audio level jump at the cuts sits at the 54th percentile of the
track, three cuts above the 73rd and one at the 85th. The audio steps AT the cuts, which is
per-clip audio spliced with the picture rather than a bed the picture was cut to, the exact
inverse of the montage's 41.

The last 5.00 s, 13.9% of runtime, is a blank navy card at motion 0, SSIM 1.000, audio
-66.6 dBFS, and the end card the brief specifies is missing from the render. The rules explain
all five verdicts without amendment.

## Checklist: a 36 second film must pass all of these

1. Does every shot name the one thing the eye lands on first?
2. Does every shot's prompt name where the light comes from, in one sentence?
3. Does something move in the background of every shot, and is no shot's measured motion
   under 2?
4. Does every camera move have a trigger, a middle and a stop tied to a subject action?
5. Is there at least one real camera move, and is the count of static shots under half?
6. Do the head and tail keyframes of each shot differ, so the frame transforms as it plays?
7. Is there one held shot at least 3 times the median shot length, so a pause reads as a pause?
8. Are shot lengths chosen, not inherited from the generator's clip ceiling, and do no three
    consecutive shots share a duration?
9. Is the last frame of every shot worth imprinting, and do the end frames laid out as stills
    read as the film?
10. Does the score run unbroken across the cuts, with the audio level jump at cuts below the
    track median rather than above it?
11. Was the picture cut to the music, rather than the music laid under the picture?
12. Is there one shot carried by picture and sound alone, with no voiceover?
13. Is there one real drop in the sound, not just a quieter passage?
14. Is there one small natural detail insert that declares more world than the plot needs?
15. Does every subject have visible weight, ground contact and occlusion?
16. Is every location named and particular, with its exclusions written, rather than generic?
17. Does every shot change direction or size from the one before it?
18. Is any shot there only because it was expensive or difficult to generate?
19. Does the end card render, with the line on it, and is no part of the runtime blank?
