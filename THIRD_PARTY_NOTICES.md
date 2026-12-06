# Third-party notices

## reelbench-skills (video-shots, video-sync)

- Source: https://github.com/eternityspring/reelbench-skills
- Author: eternityspring (https://x.com/eternityspring)
- Licence: Apache License 2.0, full text in `third_party/reelbench-skills/LICENSE`
- Version: upstream commit 75520c7b32ab5af8b22c5e4f79705efbbc0d8e07
- Changes: none. The two skills, their READMEs and the licence are copied unchanged into `third_party/reelbench-skills/`. Upstream's demo videos and reports are left out to keep this repo small; see the source repo for them.

showrunner uses `video-shots` at step 0 to break a reference film into a shot-by-shot table, and `video-sync` for an annotated review video. For the newest version, install them from the source repo instead: `git clone https://github.com/eternityspring/reelbench-skills && ./reelbench-skills/scripts/install.sh --claude`.

## brag (latent-spaces/brag, MIT)

Seven rules in `references/` are adapted from brag. Details and file mapping in `references/sources.md`.

## Sources quoted in the companion skills

`companions/` is the author's own writing under MIT. It summarises and briefly quotes public interviews, talks, books and videos, each named where it is used and listed in that skill's `references/sources.md`. `ai-video-generation/references/seedance-prompt-patterns.md` reports statistics measured over the EvoLink Seedance 2.5 Prompt Library (https://evolink.ai/seedance-2-5-prompts) with short excerpts; the full prompts are EvoLink's and are not copied. Notes on eternityspring's `short-drama-production` and `shuohao-skills`, MiniMax's H3 prompt guide and Higgsfield's Seedance skill are summaries in our words, with the source named in each note.
