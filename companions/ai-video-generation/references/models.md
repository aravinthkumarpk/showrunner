# Models: parameters, limits and price

Every number here is from a vendor page, a vendor SDK, or a live API probe. Anything that could not be
confirmed first-party is marked **UNVERIFIED** rather than guessed. Prices move; re-check before a batch.

Runway Dev credits are $0.01 each, so a credits-per-second figure divided by 100 is dollars per second.

---

## The comparison table

| Model | Max duration | Resolutions | Aspect ratios | Native audio | Max reference images | Key params | Price per second |
|---|---|---|---|---|---|---|---|
| **Seedance 2.5** | 30 s single pass, multi-round extension | 480p, 720p, 1080p | flexible | Yes, joint audio and video | 30 images + 10 video + 10 audio. fal reference-to-video allows 50 multimodal refs | `resolution`, `duration` (`auto` or 4 to 30), positional reference tokens | fal: $0.2205 (480p), $0.4730 (720p), $1.164 (1080p). Runway: $0.20 / $0.30 / $0.68, 80-credit minimum |
| **Seedance 2.0** | 15 s | up to 4K | flexible | Yes, dual channel | 9 images + 3 video + 3 audio | as above | Higgsfield-quoted fal: $0.3034/s T2V, $0.3024/s I2V standard, $0.2419/s fast. Runway: $0.36 (480p/720p), $0.40 (1080p), $1.50 (4K) |
| **MiniMax H3** | 4 to 15 s, integer only | 768P, 2K. H3 Max 480P / 768P | 21:9, 16:9, 4:3, 1:1, 3:4, 9:16, adaptive | Yes, native 32 kHz stereo | 9 images + 3 video + 3 audio, 12 files max on fal. Official caps video and audio refs at 3 each, 2 to 15 s each, 15 s total | five modes T2VA / I2VA / FL2VA / L2VA / Ref2VA; prompt up to 7,000 characters | MiniMax official: $0.08 (768P), $0.13 (2K), plus $0.04 per extra reference image, first 5 images free. Runway `hailuo3`: $0.10 (768P), $0.15 (2K), +$0.02 per ref image. Runway `h3_max`: $0.05 (480p), $0.08 (768p) |
| **Veo 3.1** | 4, 6 or 8 s only. Reference-image route supports 8 s only | 720p, 1080p, 4K output. 480p REJECTED (probed) | 16:9 and 9:16 only. 1:1 REJECTED (probed) | Yes | 3, "ingredients to video". Mutually exclusive with a first-frame image | `durationSeconds`, `resolution`, `aspectRatio`, `generateAudio`, `personGeneration`, `sampleCount`; scene extension and first/last frame | fal: $0.20 to $0.40 no audio, $0.40 to $0.60 with audio, by resolution. Runway: $0.40 with audio, $0.20 without; fast tier $0.15 / $0.10 |
| **Kling 3.0** (fal lists it as **Kling O3**, `fal-ai/kling-video/o3/...`) | 15 s, and a native multi-shot storyboard of up to 6 shots in one output | **UNVERIFIED.** 4K is widely claimed by third parties with no first-party confirmation | not specified in the first-party docs found | Yes, dialogue, ambient and voice tone | not specified; image-to-video start and end frame only | `duration` 3 to 15, multi-shot array with a prompt and duration per shot | fal: $0.084 standard audio-off, $0.112 pro audio-off, $0.112 standard audio-on, $0.168 pro audio-on |
| **Runway Gen-4.5** | 2 to 10 s, integer | 720p (1280x720) | 16:9 | No. Audio comes from separate models (`seed_audio`, `eleven_*`) | not a multi-reference model; image input | `ratio` (`1280:720` or `720:1280`), `duration`, 1,000 character prompt, both required; `outputFormat` including ProRes, PNG sequence, 10-bit SDR and true HDR | $0.12/s (12 credits). Professional and HDR formats add 5 to 40 credits/s |
| **Nano Banana Pro** (image, Gemini 3 Pro Image; Runway calls it `gemini_image3_pro`) | image model | 1K, 2K, 4K | 1:1, 3:2, 2:3, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9, auto | n/a | 14 | strong text rendering, a "Thinking" reasoning pass before generating, Search grounding for factual diagrams | fal: $0.15 per image, 2x at 4K, +$0.015 if web search is used. Runway: $0.20 at 1K/2K, $0.40 at 4K |

## Things the table cannot say

**Never carry `ratio` or `duration` from one model to another.** Request bodies on these endpoints are
discriminated unions keyed on the model, so the valid values differ even between models that share a
ratio set. Runway names this as the mistake that breaks most integrations: `gen4.5` needs both `ratio`
and `duration` and takes 2 to 10 seconds, while `gemini_omni_flash` accepts the same two ratios, takes 3
to 10 seconds, allows a 4,000 character prompt, and requires neither field. [lab: Runway]

**Some parameters cost money to probe.** On Veo, `resolution` and `aspectRatio` are validated
synchronously and a bad value returns 400 for free, but `durationSeconds` and `personGeneration` are
validated INSIDE the long-running operation, so a bad probe starts real paid work. One of ours succeeded,
produced a video nobody downloaded, and was pure waste. Validate locally against the allowed set first.
[ours]

**Veo forbids mixing routes.** `GenerateVideosConfig.reference_images` states that if reference images
are provided, the image, video and last_frame fields are not supported. So a request carries either a
first-frame image or reference images, never both. When the key frame is already approved, the first
frame locks identity harder. [lab + ours]

**Verify the output, do not trust the request.** Some endpoints round the duration, and some return a
file with no audio stream at all even where audio is nominally supported. Our Veo files came back at
exactly 6.000 s, 1920x1080, 24 fps, one video stream and nothing else. ffprobe every take.
[2 sources: Higgsfield, ours]

**Moderation is not an HTTP error.** On Runway it surfaces as a task with `status: "FAILED"`; inspect
`failure` and `failureCode`. Moderated generations cost the same as successful ones, and repeated
moderated requests can suspend an account. [lab: Runway]

**Inputs are auto-cropped to the target aspect ratio** when they do not match, which silently changes
your composition. [lab: Runway]

**Send small frames.** Key frames over about 1.5 MB should be downscaled to a 1920 wide JPEG before
upload. Our 6 to 7 MB PNGs base64 to roughly 9 MB inline and were dropped mid-upload by a corporate TLS
proxy, surfacing as an SSL error that looked like a certificate problem and was not. [ours]

## Model selection, short version

- **Whole-film or long single-take pass, native audio, many references:** Seedance 2.5. It is the only
  model in the table that does 30 seconds in one pass with tens of references, and it is also the most
  expensive per second at 1080p by a factor of roughly ten against H3.
- **Bulk shot coverage on a budget, with usable native audio:** MiniMax H3 at 768P. It carried our
  entire rough cut. Cheapest credible option in the table.
- **A hero shot where the first frame is already approved:** Veo 3.1 with a first-frame image and
  `generateAudio: false`. Both of our trial shots landed on take 1.
- **Multi-shot coverage with per-shot durations declared:** Kling 3.0's six-shot storyboard, or
  Seedance's in-prompt shot list.
- **Delivery formats a colourist will accept (ProRes, PNG sequence, true HDR):** Gen-4.5 or Aleph 2.0
  are the only two that offer them, at a surcharge.
- **Key frames and surgical edits:** Nano Banana Pro. It held our anchor set across seven frames with
  zero face drift and zero readable generated text, at $0.15 a frame.

## Adjacent tools

| Job | Tool | Note |
|---|---|---|
| Score | ElevenLabs Music, PROMPT ONLY | Best prose comprehension: reads a paragraph as an arc, gets tempo, first attack and final fade right. Never use a composition plan when you need contrast [ours] |
| Score, alternative | fal minimax-music | Hardest transients and best dynamics, but writes a song not a cue: ignores your length and your tempo [ours] |
| Bed or texture | fal ace-step | Fast, cheap, exact on duration, produces texture rather than music [ours] |
| SFX | ElevenLabs sound effects | One bed per shot at shot length plus a 1 s handle, plus discrete events at absolute times [ours] |
| Voice | ElevenLabs `eleven_multilingual_v2` | Chosen over a newer model because it exposes `style` and `speed`, which a locked timing grid needs [ours] |
| Upscale | Runway `magnific_video_upscaler_creative` | Inputs at most 30 s. Upscale once, on the finished cut |
| Assembly | ffmpeg from a cut file | One line per clip: source, in-point, duration, audio flag |
| Shot analysis and rhythm | ReelBench `video-shots` | Measures cut points, durations and per-shot motion so a claimed camera move can be reconciled against the pixels |
