# Runway AI Film Festival 2026, and the Flick residency

Tier A, result-weighted taste evidence. Both are thinner than hoped, and the honest finding is recorded
rather than padded.

## Runway AI Film Festival 2026

Source: aif.runwayml.com, plus Deadline's January 2026 report on the festival widening its scope.
Held at Alice Tully Hall, Lincoln Center, and in Los Angeles. Prizes: $15,000 first place for film,
$10,000 per category winner, plus Runway credits.

**Ten film winners.** *A Face Only A Mother Could Love* (Robert Gaudette), *THE WELL* (Dorian and
Daniel), *Where Knights Fall* (Mathery), *Costa Verde* (Léo Cannone and New Forest Film),
*TAIRELL ISN'T REAL* (Dave Clark), *Little Mes* (Lucas Levitan and Fabián Jiménez), *Between Before and
After* (Sifang Chen and Yang Wang), *POSTMAN* (YUUUKI), *살(煞) Divine Retribution* (Minju Choi),
*Simiyu, Lies and Happiness* (John Kirk Kelly).

**Category winners, and what each was praised for.**

| Category | Winner | What it was rewarded for |
|---|---|---|
| Advertising | *Shaping New Futures*, UNVEIL, a Salomon campaign | Using AI "not as a tool, as the creative partner" |
| Design | *NESSUNO*, Ricardo Villavicencio | Real paintings trained into a model, so the output has a physical provenance |
| Fashion | *Puma: Memory Trace*, Dmytro Horeniuk | |
| New Media | *SYNAPTICON*, Albert Barqué-Duran | A live loop from neural signal to audiovisual output |
| Gaming | *Pluck 'Em*, Adam Prusinowski | A complete game built in 12 hours with no code |

**Jury.** Roger Avary, Jane Rosenthal (Tribeca), Bill Hensler (Adobe), Randall Bobbitt (Roku), Bruce
Markoe (IMAX), Kia Brooks (Gotham Film and Media Institute), Joel Kuwahara, Richard Kerris (NVIDIA),
Cristobal Valenzuela (Runway). Panels featured Ron Howard, Roger and Gala Avary, and Girish
Balakrishnan with Joel Kuwahara.

**UNVERIFIED, and worth stating plainly: no published jury criticism was found.** The festival's own
copy is celebratory throughout. So this source supports a weak claim only: a filmmaker jury rewarded
work with a real physical or human provenance (paintings trained into a model, live neural signal,
brand campaigns with a real product) over pure synthesis. It does not tell us what the jury rejected,
and it should not be cited as if it did.

**The transferable pattern anyway.** Every category winner is describable in one sentence in terms of a
constraint the maker imposed on themselves, not a capability the model provided. That matches the
strongest rule in this whole corpus: the model is throughput, the constraint is taste.

## Flick residency and flickpedia

Sources: flick.art/blog/kling-character-consistency, flick.art/blog/img2img-consistent-character,
flick.art/blog/echoes-of-the-sun, plus the flickpedia gallery index cached at
`video-engine/context/flickpedia.md` and six individual tutorial pages checked one by one.

**The honest finding: flickpedia's "tutorials" are mostly example videos with a one-line caption, not
written how-tos.** Of the six pages checked:

- `long-take-template-349e78` (Zoey Z.): a video gallery post with an autoplay clip and no written
  technique.
- `character-consistency-af2382` (Hannah L.): ONE paragraph of real technique, recorded below.
- `i-turned-a-simple-idea-into-a-full-ai-film-with-consistent-visuals-full-tutorial-54d8c3`: video post,
  no body text despite the title.
- `character-consistency-across-shots-tutorial-e416d7` and `visual-character-consistency-templates-636ffd`:
  failed to load or were CAPTCHA-gated. **UNVERIFIED, technique not extracted.**
- `two-character-dialogue-scene-tutorial-b6329b`: fetch failed.

**The one extractable executable technique**, from the blog posts and the single paragraph that had
body text:

1. Build ONE clean, front-facing hero reference image of the character.
2. Generate a CHARACTER SHEET from it: front, side, back, three-quarter views.
3. Apply that sheet through a "character reference" slot across every scene, rather than re-describing
   the character in each prompt.
4. Chain the models: Nano Banana Pro for the stills, Kling 3.0 for the video, on one canvas.

This corroborates, from a third independent source, the rule that identity travels through a reference
image and a multi-view sheet, not through description. [EXM7777 and shuohao say the same, and our own
portrait retake proved it.] It adds nothing new about long takes, and the long-take template page has
no technique in it to steal.

**What flickpedia IS good for.** 913 named visual-style presets, usable as shared VOCABULARY when
agreeing a look: Vintage Naturalistic Photography, Gritty Film Portrait, Realistic Cinematic Portrait,
Dramatic Chiaroscuro Cinematic, Moody Vintage Photograph, Hyperrealistic Photography, 60s Realistic
Photography, Vintage Film Photography, Dramatic Portrait Lighting, 90s Classic Film Noir. Use the names
to talk about a look, not as a substitute for extracting a style contract from real stills.

## The two reference ads

Sources: `video-engine/context/neubert-9-dollar-ad.md` and `escapation-ref.md`, cross-checked against
search snippets. The precise tweet status IDs are **UNVERIFIED**; the quotes and the video structure are
corroborated by the locally cached media and read notes.

**Nicolas Neubert, @iamneubert (Runway): "This ad cost $9 and took 10 minutes to make."** 30 seconds,
1920x1080, made with Runway Agent, tied to the May 2026 Runway Agent launch. The whole structure:

1. ONE scene held for about 15 seconds: a young man on an orange doughnut pool float, sunglasses,
   scrolling his phone. Medium, then close on the phone, then he looks up.
2. A cut to a very wide top-down of the float alone in the sea.
3. Three plain white text cards over empty ocean: "You deserve your time off." / "Let agents do the
   work." / "Now available on runway.com."

No narration. Roughly three shots in thirty seconds.

**Escapation, replying: "I have no clue how @iamneubert did it under $9, but it can do it faster I
suppose? This ad cost $13.95 and took 4m 58s to make."**

**What these two actually prove.** The argument is carried by one image and three cards. Half the
running time is a single held shot. The cheapest, fastest, most-shared AI ad of the season has fewer
shots than Film B's 36 seconds had, not more. Cost and speed were not achieved by generating more; they
were achieved by needing less.

This is the direct rebuke to Film B's rough cut v1, which has eight shots, seven voiceover lines, and no
single held moment. Ours should differ from Neubert's in SPECIFICITY (a real founder, real work, a real
customer), not in structure.
