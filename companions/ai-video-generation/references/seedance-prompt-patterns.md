# Seedance 2.5 Prompt Patterns

Source: the EvoLink Seedance 2.5 Prompt Library, https://evolink.ai/seedance-2-5-prompts (a 572 KB local copy of the page, measured here).

One edit was made to the quoted prompts below: em dashes in the source were normalised to hyphens, to
match this project's house rule. Nothing else in any quoted prompt was changed.

Mined by parsing the file's Markdown structure with `grep`/Python (never loaded whole into a model context). 135 prompt entries were extracted, matching the page's own "All 135" count, across 7 job categories plus an 8-item "Trending"teaser section that duplicates entries already counted elsewhere (excluded from all stats below to avoid double counting). Word counts use whitespace tokenization..."text-to-video" vs "image-to-video" directly, but presence of an explicit reference-addressing token (`@image`, `<<<image_N>>>`, "Image1", "REFERENCE LOCK", "ACTIVE REFERENCES", `@voice`) is a reliable proxy. | Type | n | median words | p90 | max | |---|---|---|---|---| | Reference-based (image/voice..."Epic Fantasy Continuous Long Take") is text-only: it spends its length on a single continuous camera path and a from-scratch character description instead of on reference..."vlog", "handheld", "photoreal", etc.) | 72 / 116 (62%) |
| Contains explicit numeric timestamp beats (`0-5s`, `[0-5s]`, `0.0-2.0s`) | 37 / 116 (32%) |
| Contains at least one explicit "no X" / "forbidden" constraint | 77 / 116 (66%) |
| Mentions audio, dialogue, ambience, or voiceover explicitly | 58 / 116 (50%) |
| Uses an explicit `AUDIO:` field label | 5 / 116 (4%) |
| Uses "HARD CUT" as an explicit edit marker between beats | 4 / 116 (3%) |
| Uses "100% match to reference"identity-lock language | 3 / 116 (3%) | | Uses numeric x/y frame-position coordinates | 1 / 116 (under 1%) | The..."Image1 - the subject", "Image2 - the location", "@voice1 - her voice".
  A locked identity line often follows: "Maintain her exact facial identity...
  throughout the entire video" or "100% match to reference image."[SCENE / LOCATION / WARDROBE] One dense paragraph of nouns: place, props, lighting quality, wardrobe, palette. Usually stated once, up front, then..."0-5s: ... 5-12s: ... 12-20s: ..."each beat carrying ONE main event and ONE camera goal. Strong prompts close every beat with an exit state (position, facing direction..."slow push-in", "handheld tracking",
  "smooth Steadicam", "crane down" rather than "cinematic camera work."
  Lens/focal length sometimes stated once for the whole piece (e.g. "35-40mm").

[AUDIO / DIALOGUE]
  Stated explicitly even when the answer is silence: "ambient sound only,
  no music," or "Diegetic only... no music." Quoted dialogue lines are
  placed inside the beat where they are spoken, not collected separately.

[CONSTRAINTS / NEGATIVES]
  One short line, not a long ban list: "No readable text, no logos, no
  extra characters, preserve identity." 66% of prompts include at least
  one explicit "no X." The site's own guidance: "There is no separate
  negative-prompt field, write bans as one short constraints line...
  a long ban list buries the subject."``` Field-label conventions seen directly in the prompts (ALL-CAPS labels followed by a colon), ranked by how often they appear as a..."pan" no longer inflates on "japan" or "panning"). | Rank | Term | Count | |---|---|---| | 1 | track / tracks / tracking | 93 | | 2..."wide shot") | 100 |
| 2 | close-up (incl. "close up") | 91 |
| 3 | medium (incl. "medium shot") | 47 | | 4 | low angle / low-angle | 38 | | 5 | macro | 24 | |..."film grain") | 39 |
| 3 | photoreal (incl. "photorealistic") | 36 | | 4 | shallow depth of field / bokeh | 18 | | 5 | vintage | 17..."Cinematic" is by far the most common word in the corpus but the site's own guide flags it as an anti-pattern: "'Cinematic' tells the model nothing, name the exact move." The prompts that actually work hardest (the exemplars below) use "cinematic"once, if at all, and spend the rest of their camera language on named moves and specific focal lengths. ## 4. Reference-addressing..."ACTIVE REFERENCES @ image1 - the hotel suite. Curved cove ceiling with warm LED coving..." (New York Self-Shot Day)
> "@image1, warm deep brown skin, long dark box braids pulled half-up..." (Casual Apartment Tour Phone Video)

**`@voiceN`** for voice/audio references:
> "with this voice @voice1: 'Okay fine, we're doing this. Welcome in.'" (Casual Apartment Tour Phone Video)

**`ImageN` (no @, capitalized, used inline in a parenthetical)**:
> "A woman (use Image1 only for facial identity and hairstyle) does laundry alone..." (Quiet Laundry Morning Home Vlog)

**`<<<image_N>>>`** (bracket-delimited form, used in the most heavily engineered multi-shot prompts):
> "**[ACTIVE REFERENCES]** <<<image_1>>>: Female singer in her twenties, long straight pink hair with gold hair clips... 100% match to reference image. <<<image_2>>>..." (Y2K Pop Duo Music Video)

**`REFERENCE LOCK` as a named block, used with character references in an action sequence**:
> "REFERENCE LOCK Use only the two attached character references. LIN: keep exactly the same face, youthful appearance, twin-bun hairstyle... MASTER RYU: keep..." (Kung Fu Battle with Ambient Audio Only)

**Same syntax family in non-English prompts** (Japanese numbered references, one of which is itself a full previz video):
> "Image1: [character's face reference, highest priority]... Image2: [character design sheet, front/back hairstyle, body, black gothic-lolita outfit, shoes, expression reference]... Image4: 30-second previz..." (Gothic Twins Previz-Driven POV, translated from Japanese)

Underlying mechanics, stated directly in the site's own guide: a single request accepts "up to 30 images, 10 videos, and 10 audio clips," and the working practice across the corpus is to "reuse the same labeled pack across every shot of a project so subjects stay consistent." First-frame and last-frame references are addressed the same way as any other reference (named, then given a role), most often "first frame" and "the reference image" in plain English rather than a separate dedicated token, e.g. "Preserve both identities, costumes and proportions from the first frame to the last"(Kung Fu Battle with Ambient Audio Only). ## 5. What the best prompts do in their first sentence Comparing the ten longest/most-engineered..."16:9, 30 seconds, an epic photorealistic fantasy cinematic long take, original worldbuilding, one continuous shot, continuous camera movement, no hard cuts..." (Epic Fantasy Continuous Long Take) states five constraints before the first character appears. Weak prompts open with the subject ("A woman walks...") and let format be inferred, which is exactly where drift starts.
2. **It states what the shot is NOT, immediately, rather than deferring negatives to the end.** The same sentence above ends with "no references to any existing film, character, actor, or recognizable cinematic scene" as part of sentence one, not a bolted-on constraints line. The France 3AM Nightlife Handheld POV prompt resolves its hardest logical trap ("we never see the phone itself at any point") in its own first sentence rather than letting the model discover the contradiction mid-generation.

Both moves are absent from the weakest, shortest prompts in the corpus (median 3-35 words), which tend to be one plain action clause with no format framing and no constraint until, if at all, a trailing bullet.

## 6. Ten exemplar prompts

The full prompts are EvoLink's and are not copied here. Read them on the source page; these are the ten worth reading, by title:

- 1. Epic Fantasy Continuous Long Take (30s Stories & One Take, 1939 words)
- 2. New York Self-Shot Day (UGC & Vlog, 856 words)
- 3. Courier Chase with Five Locked References (Character & Product Consistency, 804 words)
- 4. Y2K Pop Duo Music Video (More styles & techniques, 834 words)
- 5. Kung Fu Battle with Ambient Audio Only (Dialogue & Native Audio, 719 words)
- 6. France 3AM Nightlife Handheld POV (UGC & Vlog, 782 words)
- 7. Silk Road Pomegranate Journey (Product Ads & Brand, 687 words)
- 8. Quiet Laundry Morning Home Vlog (UGC & Vlog, 170 words)
- 9. IMAX Tokyo with the Camera as Protagonist (30s Stories & One Take, 996 words)
- 10. Gothic Twins Previz-Driven POV (Character & Product Consistency, 75 words)
