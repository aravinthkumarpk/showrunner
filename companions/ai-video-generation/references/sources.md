# Sources

Ranked by authority and by evidence of results, not by views. Three tiers, all consulted.

Notation used throughout the skill: `[n sources]` = n independent sources assert the rule.
`[lab]` = a model vendor's own guide. `[maker]` = a practitioner with a shipped result.
`[ours]` = Film B evidence (the author's abandoned generated film). `[yt]` = YouTube only, lowest weight.

---

## Tier A, primary and practitioner-with-results

| # | Source | What it is | Why it ranks | Note file |
|---|---|---|---|---|
| A1 | MiniMax H3 prompt-writing guide (`h3-prompt-writing/SKILL.md`, `references/base-en.txt`, `references/ref-en.txt`) | The vendor's own five-mode prompt contract: T2VA, I2VA, FL2VA, L2VA, Ref2VA | Lab primary. Exact field names, label syntax, camera vocabulary and word-count ranges, not a reconstruction | `notes/minimax-h3-prompt-writing.md` |
| A2 | EvoLink Seedance 2.5 prompt library (https://evolink.ai/seedance-2-5-prompts, a 572 KB local copy) | Large corpus of working Seedance 2.5 prompts with categories | Evidence at volume. Word counts, structure and camera vocabulary are measured from it, not asserted | `seedance-prompt-patterns.md` |
| A3 | Higgsfield Seedance 2.0 methodology (Higgsfield's public `seedance-2-0` agent skill) | Prompt openers, identity-lock language, parameter guidance, what to avoid | Lab-adjacent practitioner doctrine with named empirical findings and fal prices | `notes/higgsfield-seedance-methodology.md` |
| A4 | EXM7777, "How to build an AI video studio in Claude Code" | Six-stage pipeline behind a shipped short film | Maker with a finished film and named failure modes, not a tool demo | `notes/exm7777-six-stage-studio.md` |
| A5 | shuohao-skills, 烁皓 / eternityspring (the public shuohao-skills repo): novel-outline, novel-characters, novel-art, novel-script, novel-storyboard | Five-stage Chinese short-drama pipeline, 14 / 11 / 10 / 17 script-enforced quality gates | The most mechanically enforced pipeline in the corpus. Rules are executable gates, not advice. Chinese, translated | `notes/short-drama-pipeline-cn.md` |
| A6 | short-drama-production (eternityspring's public short-drama-production skill) | Production controller: stages, dependency hashes, approvals, paid-submission boundaries | Encodes the discipline around generation, which is where money and rework go | `notes/short-drama-pipeline-cn.md` |
| A7 | ReelBench video-shots and video-sync, same author (`refs/reelbench-skills`) | Shot-breakdown tooling with 15 gates and the measure-then-judge split | Source of the QC principle this skill adopts: code measures, model judges, code reconciles | `notes/reelbench-measure-then-judge.md` |
| A8 | Google Veo 3.1 via Vertex (`video-engine/context/vertex-veo-schema.md`, `vertex-veo-api.md`, `gemini-veo.md`) | Allowed parameter values established by probing the live API, with verbatim error strings | Stronger than docs: the allowed sets were proved, and one probe cost a paid generation | `models.md` |
| A9 | Runway Dev model and pricing docs (`video-engine/context/runway-models.md`, `runway-pricing.md`, `runway-ai-context.md`, `runway-llms.txt`) | Full model list and per-second credit pricing, plus the discriminated-union parameter warning | Lab primary, and the only place with directly comparable per-second prices across Seedance, H3, Hailuo, Veo and Gen-4.5 | `models.md` |
| A10 | Runway Gen-4.5 prompting guide, docs.dev.runwayml.com | Vendor prompting guidance for Gen-4.5 | Lab primary | `models.md` |
| A11 | ByteDance Seedance 2.0 and 2.5 prompt guide, plus the fal Seedance 2.5 model page | Vendor prompt structure and per-second price | Lab primary | `models.md` |
| A12 | Kling 3 official guide | Vendor prompting guidance and parameters | Lab primary | `models.md` |
| A13 | Nano Banana Pro (Gemini 3 Pro Image) guidance | Reference limits, text rendering, aspect ratios, price | Lab primary. This is the image model our own key frames were made on | `models.md` |
| A14 | Runway AI Film Festival 2026, winners and jury notes | What a jury of filmmakers actually rewarded and criticised | Result-weighted taste evidence, not tutorial content | `notes/aiff-2026-and-flick.md` |
| A15 | Flick residency, flick.art and flick.art/flickpedia tutorials | Character-consistency and long-take tutorials, plus 913 named visual-style presets | Practitioner tutorials on exactly the two hardest problems | `notes/aiff-2026-and-flick.md` |
| A16 | iamneubert, the $9 ad in 10 minutes, and Escapation's $13.95 in 4m58s reply (`video-engine/context/neubert-9-dollar-ad.md`, `escapation-ref.md`) | Two shipped ads with stated cost and stated build time | The clearest evidence in the corpus that structure beats shot count | `notes/aiff-2026-and-flick.md` |

## Tier B, YouTube

Five searches run 14 Sep 2026 ("AI video generation workflow", "Seedance 2 tutorial", "Veo 3
filmmaking", "AI short film how I made", "consistent characters AI video"), 40 candidates each,
filtered to uploads on or after 2026-03-14 and duration over 480 seconds, deduplicated to **60 unique
qualifying videos**. Ranked by views; subtitles pulled for the top 26, of which **22 had English
subtitles and were exported and read**. The other four were dropped (three Hindi-language channels, one
with no English track) rather than guessed at. Transcripts were kept local and are not included. Full table, per-video notes, repeat counts and Tier B contradictions in
`notes/youtube-top20.md`.

Depth is stated honestly per video in that file: 6 read in full, 6 in substantial part, 10 mined by
targeted search.

Two discounts applied to this tier. Most of these channels are platform-sponsored (Higgsfield sponsors
four of the 22, OpenArt one), so tool recommendations are discarded and only technique is kept. And Tier
B carries the LOWEST weight in the skill: a YouTube-only claim appears in the "One voice" section and
nowhere else, and never overrides a lab guide or our own measured evidence. Where Tier B contradicts our
evidence (image-model rankings, per-second cost), our evidence wins and the contradiction is recorded.

## Tier C, our own evidence

Film B, the author's abandoned 36 second generated film: frame reviews, a Veo 3.1 trial, six music generations across four models, the SFX and voice notes, the generation ledger and the cut file. The files are private. Every finding from them appears in the skill as a rule marked `[ours]`.
