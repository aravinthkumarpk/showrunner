# Measured rhythm, all four reference films

Every number here came from code, not from watching. Cut points are ffmpeg scene detection
(`video-shots seed`), shot length is a subtraction, motion is the median of the frame-to-frame
difference curve inside the shot, SSIM is measured between the head keyframe (15% in) and the tail
keyframe (85% in) of the same shot, and the audio numbers come from an 8 kHz mono RMS envelope at
20 ms hop.

## The table

| | BKU montage (deyy-ref) | Neubert ad | Escapation ad | Film B rough cut v1 |
| --- | --- | --- | --- | --- |
| Duration | 11.54 s | 30.12 s | 30.08 s | 36.00 s |
| Shots | 19 | 2 | 2 | 10 |
| Cuts per minute | 93.6 | 2.0 | 2.0 | 15.0 |
| Average shot length | 0.61 s | 15.06 s | 15.04 s | 3.60 s |
| Median shot length | 0.48 s | 15.06 s | 15.04 s | 4.25 s |
| Shortest / longest | 0.32 / 2.24 s | 12.66 / 17.46 s | 15.00 / 15.08 s | 1.46 / 5.00 s |
| Longest ÷ median (the pause ratio) | **4.67** | 1.16 | 1.00 | **1.18** |
| Longest ÷ shortest | 7.0 | 1.4 | 1.0 | 3.4 |
| Shot-length CV | 0.68 | 0.16 | 0.00 | 0.40 |
| Motion median (all shots) | **45.25** | 3.30 | 2.38 | **3.48** |
| Motion range | 0 to 91.4 | 1.1 to 5.5 | 1.1 to 3.65 | 0 to 15.6 |
| Shots with motion under 2 (frozen) | 2 of 19 (11%) | 1 of 2 | 1 of 2 | **4 of 10 (40%)** |
| Visual change rate, median (1 − SSIM) / s | **1.108** | 0.022 | 0.021 | **0.113** |
| Camera moves annotated | 12 of 19 move | 2 of 2 move | 2 of 2 move | **0 of 10 move** |
| Mean percentile of the audio level jump at cuts | **41** | n/a (1 cut) | n/a (1 cut) | **54** |

## What each column is for

- **Pause ratio (longest ÷ median).** A held shot only reads as a pause when it is several times the
  prevailing shot length. BKU's opener is 4.67x its median, so 2.24 s registers as stillness. The
  rough cut's longest shot is 1.18x its median, so its 5 s shots register as more of the same.
- **Motion median.** The per-shot median of the frame-difference curve, ends trimmed so the cut spike
  does not count. It measures whether anything in the frame is actually moving, regardless of whether
  the camera or the subject is the cause.
- **Visual change rate.** (1 − SSIM between the head and tail keyframe) divided by the shot's length.
  It normalises "how much did this image transform" against "how long did it have to do it in", so a
  17 s pull-back and a 0.5 s flash can be compared on the same axis.
- **Audio jump percentile at cuts.** The size of the log-energy step exactly at each cut, expressed
  as a percentile against every step in the track. Below 50 means the audio is quieter at the cuts
  than it is on average, so the bed is continuous and the picture was cut to it. Above 50 means the
  audio steps AT the cuts, which is the signature of per-clip audio spliced along with the picture.

## The BKU luminance finding

A per-frame mean-luminance trace of deyy-ref (25 fps) shows the same shape at every one of the 18
cuts: luminance drops to about 17 for two to four frames, then ramps to full over the next three to
five frames. Example, the cut at 5.00 s: `17 17 18 37 83 113 118 119 120 121 121 122`.

So each 12-frame shot spends roughly its first 5 frames (40% of its length) being born out of black.
The cut interval is locked to 12 frames at 25 fps (0.48 s, which is 125 bpm), with deliberate breaks
off the grid: one 8-frame accent (S02, 0.32 s) and one 27-frame breath (S09, 1.08 s).

Shot S01 holds a steady luminance of 58 for the full 2.24 s before any of this starts, and the music
reaches full level at 2.2 s. The first cut lands on the arrival of the music, not on a beat inside it.

## The rough cut's cut points

4.50, 6.04, 7.50, 9.00, 12.50, 17.00, 21.00, 26.00, 31.00.

Read as durations: 4.50, 1.54, 1.46, 1.50, 3.50, 4.50, 4.00, 5.00, 5.00, 5.00. These are generation
clip lengths laid end to end, and the last three are the generator's 5 s ceiling three times in a
row. No cut in this film was chosen; each one is where a clip ran out. The final 5.00 s (13.9% of
the runtime) is a flat navy card with no text, no logo and no movement, measured motion 0 and
SSIM 1.000.

## Re-running any of it

See `references/method.md`.
