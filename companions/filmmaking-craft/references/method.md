# Method: how to re-run everything in this skill

Nothing here needs an API key. Node 18+ and ffmpeg are the only requirements.

## 0. Scratch space

Raw transcripts and intermediate video artefacts never go in a repo or in this skill folder. Use a
scratch directory, for example `$SCRATCH/learn/filmmaking/`. Only the distilled notes, the source
table, and the four shot tables live here.

## 1. Tier A, the masters

YouTube captions, for anything on YouTube:

```
yt-dlp --skip-download --print "%(title)s|%(channel)s|%(upload_date)s|%(duration)s|%(view_count)s|%(id)s" "<url>"
yt-dlp --write-auto-sub --write-sub --sub-lang en --skip-download --sub-format vtt \
       -o "$SCRATCH/%(id)s.%(ext)s" "<url>"
```

Clean a VTT to plain text:

```
sed -e 's/<[^>]*>//g' in.en.vtt | grep -vE '^(WEBVTT|NOTE|Kind:|Language:|[0-9:.]+ -->)' \
  | grep -v '^$' | awk '!seen[$0]++' > out.txt
```

No captions (podcast audio, some lectures, article pages, PDFs):

```
npx -y @steipete/summarize "<url>" --extract --plain
```

Plain article text:

```
curl -sL --max-time 60 "https://r.jina.ai/<url>" -o out.txt
```

Notes on gotchas that cost time the first round: `--flat-playlist` prints `upload_date` as NA, so do
not use it when you need dates. The impersonation warning yt-dlp prints is harmless. Rate limiting
is handled with `--sleep-requests 1`. The Apple Podcasts feed for Team Deakins is region-blocked
from this network, so use the Team Deakins YouTube channel instead.

### When YouTube blocks the anonymous path

Heavy parallel probing will trip HTTP 429 and then "Sign in to confirm you are not a bot", after
which no subtitle download succeeds. Three things were needed together to recover:

```
export SSL_CERT_FILE=<certifi bundle + system keychain certs, concatenated>
export REQUESTS_CA_BUNDLE=$SSL_CERT_FILE
yt-dlp --js-runtimes node --remote-components ejs:github --cookies-from-browser chrome ...
```

- The corporate TLS proxy makes yt-dlp's own HTTPS fetch of its challenge-solver script time out,
  while curl succeeds. Building a CA bundle from `certifi` plus
  `security find-certificate -a -p /Library/Keychains/System.keychain` and exporting it as
  `SSL_CERT_FILE` fixes that.
- `--js-runtimes node` is required because no JS runtime is enabled by default (only deno is, and
  deno is not installed here).
- **`--cookies-from-browser chrome` reads the user's logged-in YouTube session.** Use it only when
  the anonymous path is actually blocked, never as a default. It sends the user's identity and
  their watch activity to YouTube with every request. Safari's cookie store is sandboxed and
  returns "Operation not permitted"; Firefox is not installed.

Prefer backing off and retrying over reaching for cookies. Serial fetching with
`--sleep-requests 2` and a 2 second pause between videos was stable once the block cleared.

## 2. Tier B, YouTube last six months, top twenty by views

Per query, search without `--flat-playlist` so `upload_date` is real:

**Do not use `--dateafter` with `ytsearch`.** Search entries carry no upload_date at extraction
time, so the filter discards everything and returns zero rows. `ytsearchdate` is also not supported
by the installed build. Use YouTube's own date-filtered search URL:

```
yt-dlp --skip-download --flat-playlist --playlist-end 120 \
  --print "%(view_count)s|%(duration)s|%(id)s|%(channel)s|%(title)s" \
  "https://www.youtube.com/results?search_query=filmmaking+cinematography+lesson&sp=EgQIBBAB"
```

`sp=EgQIBBAB` is "this year" plus video type. Repeat for "directing masterclass", "film editing
rhythm", "short film craft". Merge, de-duplicate by id, filter to duration over 480, then probe the
real upload date per candidate (`yt-dlp --skip-download --print "%(upload_date)s|..." <id>`) and
keep those inside the window. Sort by view count, apply the relevance gate and per-channel cap
documented in `notes/youtube-top20.md`, then export captions as in step 1.

## 3. Tier C, the films themselves

The `video-shots` skill does the measuring. Read `~/.claude/skills/video-shots/SKILL.md` first. For
each film:

```
node $VS seed <video> --track track.json --title "<name>" --lang en > shots.json
node $VS frames shots.json --video <video>
node $VS sheet shots.json --cols 5 --rows 4
node $VS sheet shots.json --cols 5 --rows 4 --pick b
# fill size / category / camera / frame from the contact sheets, then
node $VS validate shots.json --track track.json --frames frames --lang en
node $VS render shots.json --md --track track.json --lang en > shots.md
```

`$VS` is `~/.claude/skills/video-shots/scripts/video-shots.mjs`.

**Threshold gotcha that matters for ad-style films.** Both Runway ads returned 0 cuts at the default
scene threshold of 0.3, and still 0 at 0.12, because their only cut is between two similar wide
seascapes. Probe for the real cut first:

```
ffmpeg -hide_banner -nostats -i <video> -vf "select='gt(scene,0.03)',showinfo" -an -f null - 2>&1 \
  | grep -o "pts_time:[0-9.]*"
```

then add it by hand and let the tool re-derive everything:

```
node $VS recut shots.json --track track.json --split 17.46 --lang en > s.json && mv s.json shots.json
```

A fast sanity check on any short film, one frame per second tiled into a single image:

```
ffmpeg -y -i <video> -vf "fps=1,scale=320:-1,tile=6x5" -frames:v 1 grid.jpg
```

## 4. The extra rhythm measurements

Three numbers in `references/shot-data/rhythm-metrics.md` are not produced by `video-shots`.

**Within-shot reframing (SSIM between the head and tail keyframe).** Run after `frames`:

```
for f in frames/*a.jpg; do id=$(basename $f a.jpg);
  ffmpeg -hide_banner -nostats -i "$f" -i "frames/${id}b.jpg" \
    -lavfi "[0][1]scale2ref[x][y];[x][y]ssim" -f null - 2>&1 | grep -o "All:[0-9.]*";
done
```

Visual change rate is then `(1 - ssim) / shot_seconds`.

**Audio-to-cut alignment.** `references/shot-data/scripts/audio-cut-alignment.mjs` reports, for each
cut, the size of the audio level step exactly at that cut and its percentile against the whole track:

```
node references/shot-data/scripts/audio-cut-alignment.mjs <video> <shots.json> "<label>"
```

Mean percentile below 50 means a continuous bed with the picture cut to it. Above 50, with
individual cuts above the 70th percentile, means each clip brought its own audio and the track was
spliced with the picture.

**Per-frame luminance, for finding dips to black at cuts:**

```
ffmpeg -hide_banner -nostats -i <video> \
  -vf "scale=64:36,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-" -an -f null - \
  2>/dev/null | grep -A1 pts_time | paste - -
```

## 5. Consolidation rules used to build SKILL.md

- A rule enters the skill only with its provenance attached.
- Points made by three or more independent sources lead, tagged `[n sources]`.
- Points only the masters make go in "From the masters".
- Points only the YouTube tier makes go last, in "One voice".
- Contradictions stay contradictions, with both sides named. They are not averaged away.
- Every rule has to be executable on a generated film: a frame, a prompt, a cut, or a number. A rule
  that cannot change what gets generated or where a cut lands is cut from the skill.
