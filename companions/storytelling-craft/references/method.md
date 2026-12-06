# Method

How the rules in SKILL.md were produced, 14 Sep 2026.

## Ranking principle

Sources are ranked by authority, not popularity. Tier A is people who made the thing and taught it (McKee, Stanton, Vonnegut, Sorkin, Truby, Duarte, Coats, Pandey) plus documented case evidence on brand films. Tier B is the YouTube sweep. Tier C is the actual project texts and the two reference ads.

A Tier B video never establishes a rule on its own. It can corroborate a Tier A rule (which raises that rule's source count), or it can appear in "One voice" flagged as single-source. That is why kishotenketsu, the dopamine framing and the ad-hook taxonomy are quarantined rather than promoted, even though they are the most immediately usable-sounding ideas in Tier B.

## Weighting

- **Three or more independent sources**: promoted to the numbered list, tagged `[n sources]`, ordered by count then by how directly the rule bites at 36 seconds.
- **One or two master sources with no Tier B corroboration**: "From the masters". These are not weaker, they are simply less cross-checked, and they include the things nobody on YouTube says (wonder, the promise, the end of the line).
- **Single Tier B source**: "One voice", with channel and month, so the reader can discount it.
- **Contradictions** are kept with both sides and a resolution stated for our specific format, rather than silently picking a winner.

Two sources by the same person (McKee's two lectures, Stanton's TED and interview) count once toward a rule's source count.

## Actionability constraint

Every promoted rule carries an "At 36 s:" line stating what it forces you to do inside a 36 second film: what the turn is, what the cost is, what the viewer wants at second 5, what changes by second 30. A rule that could not be reduced to that was not promoted, however famous.

## Gathering

Tools as specified: `~/.local/bin/yt-dlp` for search and caption export, `curl https://r.jina.ai/<url>` for articles, `WebSearch` to locate article URLs, `ffmpeg` and `ffprobe` to measure the reference ads.

Caption export: `--write-auto-sub --write-sub --sub-lang en --skip-download --sub-format vtt -o "%(id)s"`. VTT cleaned with tag stripping, timing-line removal and `awk '!seen[$0]++}'` deduplication.

Two gotchas cost time and are recorded so they are not repeated:

1. `--print` implies `--simulate`, so a call that both prints metadata and asks for subtitles writes no subtitle files. Export and metadata must be separate calls.
2. `--flat-playlist` search prints `upload_date` as `NA`, so a `--dateafter` filter silently does nothing on a flat search. The 6-month window was therefore enforced twice: once by re-fetching each flat candidate's metadata individually, and once by running date-filtered non-flat searches. Both passes were merged and de-duplicated.

`npx -y @steipete/summarize --extract --plain` was tried as the fallback for master sources with no captions (the three Piyush Pandey videos, the short McKee clip). It returned empty output for all four, including with `--youtube yt-dlp`, so those are marked NOT OBTAINED in sources.md rather than being quietly dropped. Pandey's principles come from text sources instead.

## Measurement of the reference ads

Not described from memory. Both files were run through `ffmpeg -vf "select='gt(scene,T)',metadata=print"` at several thresholds and, for the Runway ad, a `fps=1/3` tile grid was rendered and looked at, to check that a zero-cut reading was real and not a detector failure. Numbers are in `notes/reference-ads-measured.md`.

## What would improve this next time

- The three Piyush Pandey talks need a transcription path (local Whisper or an API key for the summarize tool). Indian ad craft is currently the thinnest evidenced tier-A strand.
- The Apple *Shot on iPhone* strand is thin. A real craft analysis, not an encyclopedia entry, is missing.
- Three Tier B transcripts (PvWWKx1KeNE, _rVlr1MVADI, XmTcFIaRdFc, 6anD6VzoeiU) were listed but not exported before the time cap. None of them currently carries a rule, so nothing in SKILL.md rests on them.
