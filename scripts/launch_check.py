#!/usr/bin/env python3
"""Gates for a launch film and its deliverables. Run it after check.py, before calling a launch film done.

From "The Launch Video Playbook" (Gokul Rajaram, Signalful, 9 Dec 2026). The article's numbers are
used where it gives them: 60 to 120 s, the payoff in the first 5 s. Every other threshold is marked
"our pick" below, so it can be tuned.

Python standard library plus ffmpeg and ffprobe. One line per gate: PASS, FAIL or SKIP, then a
summary. Exit 1 on any FAIL. With --strict, exit 2 when any gate was skipped (skipped is not passed).

Usage:
  python3 -I launch_check.py out/final/main.mp4 --board board/board-v7.json --srt out/final/main.srt \\
      --poster out/final/poster.png --cutdowns out/final/main-9x16.mp4,out/final/main-45s.mp4 --strict

Gates:
  length    the main film runs 60 to 120 s (article). Override with --min and --max.
  opening   the picture moves within the first --open-still s (default 1.0, our pick)
  payoff    the payoff panel starts at 5.0 s or earlier (article). Read from the locked board (--board),
            where a "payoff_override" reason passes it and is shown; or give the time with --payoff-at.
  moving    no still stretch of --max-still s or more anywhere (default 1.5, our pick)
  mute      an .srt exists and each cue holds long enough to read: max(0.8 s, 0.3 s a word)
            (showrunner's reading floor). --no-voice turns this into a SKIP for a film with no spoken words.
  channels  --cutdowns include a 9:16 cut and a cut under 60 s, and none runs longer than the main film
  poster    --poster is a picture ffprobe can read
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys

RESULTS = []
LAUNCH = (60.0, 120.0)
UNDER = 60.0


def die(msg):
    sys.stderr.write(f'ERROR: {msg}\n')
    sys.exit(1)


def gate(status, name, detail):
    RESULTS.append(status)
    print(f'{status:<4} {name:<9} {detail}')


def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return None
    info = json.loads(r.stdout)
    v = next((s for s in info['streams'] if s['codec_type'] == 'video'), None)
    if not v:
        return None
    return float(info['format'].get('duration', 0) or 0), int(v['width']), int(v['height'])


def film_info(path):
    if not os.path.isfile(path):
        die(f'file not found: {path}')
    got = probe(path)
    if not got:
        die(f'{path} has no video stream ffprobe can read')
    return got


def stills(path, min_len, limit=None):
    """(start, end) of stretches where the picture does not change for min_len s or more; end None means to the end."""
    args = ['ffmpeg', '-hide_banner', '-nostats']
    if limit:
        args += ['-t', str(limit)]
    args += ['-i', path, '-map', '0:v:0', '-vf', f'freezedetect=n=-60dB:d={min_len}', '-f', 'null', '-']
    err = subprocess.run(args, capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r'freeze_start: ([\d.]+)', err)]
    ends = [float(x) for x in re.findall(r'freeze_end: ([\d.]+)', err)]
    return [(s, ends[i] if i < len(ends) else None) for i, s in enumerate(starts)]


def srt_cues(path):
    text = open(path, encoding='utf-8-sig').read()
    ts = r'(\d+):(\d+):(\d+)[,.](\d+)'
    cues = []
    for block in re.split(r'\n\s*\n', text.strip()):
        m = re.search(ts + r'\s*-->\s*' + ts, block)
        if not m:
            continue
        g = [int(x) for x in m.groups()]
        start = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
        end = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        cues.append((start, end, ' '.join(block[m.end():].split())))
    return cues


def board_payoff(path):
    """(start seconds or None, override reason or None, problem or None) from a board JSON."""
    try:
        b = json.loads(open(path, encoding='utf-8').read())
    except (OSError, ValueError) as e:
        die(f'cannot read board {path}: {e}')
    marked = [p for p in b.get('panels', []) if p.get('payoff') is True]
    if len(marked) != 1:
        return None, None, f'the board marks {len(marked)} payoff panels; mark exactly one with "payoff": true'
    m = re.match(r'\s*(\d+(?:\.\d+)?)\s*(?:s\b|to\b|-|$)', str(marked[0].get('time', '')))
    if not m:
        return None, None, f'the payoff panel time {marked[0].get("time")!r} is not in seconds'
    reason = (b.get('payoff_override') or {}).get('reason') if isinstance(b.get('payoff_override'), dict) else None
    return float(m.group(1)), (reason or '').strip() or None, None


def main():
    ap = argparse.ArgumentParser(description='Gates for a launch film and its deliverables.')
    ap.add_argument('film', help='the main film')
    ap.add_argument('--min', type=float, help=f'minimum length, default {LAUNCH[0]:g} s')
    ap.add_argument('--max', type=float, help=f'maximum length, default {LAUNCH[1]:g} s')
    ap.add_argument('--board', help='the locked board JSON; its payoff panel gives the payoff time')
    ap.add_argument('--payoff-at', type=float, help='seconds; the payoff time, when there is no board')
    ap.add_argument('--payoff-max', type=float, default=5.0)
    ap.add_argument('--open-still', type=float, default=1.0)
    ap.add_argument('--max-still', type=float, default=1.5)
    ap.add_argument('--srt', help='captions for the mute test')
    ap.add_argument('--no-voice', action='store_true', help='the film has no spoken words')
    ap.add_argument('--cutdowns', default='', help='comma separated channel cuts')
    ap.add_argument('--poster', help='the poster image')
    ap.add_argument('--strict', action='store_true', help='exit 2 when any gate was skipped')
    a = ap.parse_args()

    for tool in ('ffmpeg', 'ffprobe'):
        if not shutil.which(tool):
            die(f'{tool} is not installed (brew install ffmpeg)')
    dur, w, h = film_info(a.film)
    print(f'film: {a.film}  ({w}x{h}, {dur:.2f} s)')

    lo = a.min if a.min is not None else LAUNCH[0]
    hi = a.max if a.max is not None else LAUNCH[1]
    gate('PASS' if lo <= dur <= hi else 'FAIL', 'length', f'{dur:.2f} s (want {lo:g} to {hi:g})')

    opening = [s for s in stills(a.film, a.open_still, limit=a.open_still + 2) if s[0] < 0.05]
    gate('FAIL' if opening else 'PASS', 'opening',
         f'the picture is still from 0 for {a.open_still:g} s or more. Open on motion.' if opening
         else f'moves within the first {a.open_still:g} s')

    want = f'want {a.payoff_max:g} s or earlier'
    if a.board:
        at, reason, problem = board_payoff(a.board)
        if problem:
            gate('FAIL', 'payoff', problem)
        elif at <= a.payoff_max:
            gate('PASS', 'payoff', f'payoff panel starts at {at:g} s ({want})')
        elif reason:
            gate('PASS', 'payoff', f'payoff panel starts at {at:g} s, after {a.payoff_max:g} s by override: {reason}')
        else:
            gate('FAIL', 'payoff', f'payoff panel starts at {at:g} s ({want})')
    elif a.payoff_at is not None:
        gate('PASS' if 0 <= a.payoff_at <= a.payoff_max else 'FAIL', 'payoff', f'payoff at {a.payoff_at:g} s ({want})')
    else:
        gate('FAIL', 'payoff', 'no --board or --payoff-at. Pass the locked board, whose payoff panel gives the time.')

    still = stills(a.film, a.max_still)
    gate('FAIL' if still else 'PASS', 'moving',
         ('still at ' + ', '.join(f'{s:.2f} to {e:.2f} s' if e is not None else f'{s:.2f} s to the end' for s, e in still))
         if still else f'no still stretch of {a.max_still:g} s or more')

    if a.srt:
        if not os.path.isfile(a.srt):
            die(f'captions not found: {a.srt}')
        cues = srt_cues(a.srt)
        short = [f'{s:.2f} s "{words[:30]}" holds {e - s:.2f} s, needs {max(0.8, 0.3 * len(words.split())):.1f}'
                 for s, e, words in cues if e - s + 1e-6 < max(0.8, 0.3 * len(words.split()))]
        if not cues:
            gate('FAIL', 'mute', f'{a.srt} has no cues')
        else:
            gate('FAIL' if short else 'PASS', 'mute', '; '.join(short) if short else f'{len(cues)} cues, each holds long enough to read')
    elif a.no_voice:
        gate('SKIP', 'mute', 'no spoken words (--no-voice). Still run the cold-viewer retell with sound off.')
    else:
        gate('FAIL', 'mute', 'no --srt. A muted viewer misses every spoken line. Pass the captions, or --no-voice.')

    paths = [p.strip() for p in a.cutdowns.split(',') if p.strip()]
    if not paths:
        gate('FAIL', 'channels', 'no --cutdowns. A launch film ships a 9:16 cut and a cut under 60 s.')
    else:
        notes, has_916, has_short, too_long = [], False, False, []
        for p in paths:
            cd, cw, ch = film_info(p)
            has_916 = has_916 or abs(cw / ch - 9 / 16) <= 0.01
            has_short = has_short or cd < UNDER
            if cd > dur + 0.05:
                too_long.append(os.path.basename(p))
            notes.append(f'{os.path.basename(p)} {cw}x{ch} {cd:.1f} s')
        why = ('' if has_916 else ' (no 9:16 cut)') + ('' if has_short else f' (no cut under {UNDER:g} s)') + \
              (f' (longer than the main film: {", ".join(too_long)})' if too_long else '')
        gate('FAIL' if why else 'PASS', 'channels', '; '.join(notes) + why)

    if not a.poster:
        gate('FAIL', 'poster', 'no --poster. Pass the poster.png that ships beside the film.')
    elif not os.path.isfile(a.poster):
        die(f'poster not found: {a.poster}')
    else:
        got = probe(a.poster)
        gate('PASS' if got else 'FAIL', 'poster', f'{os.path.basename(a.poster)} {got[1]}x{got[2]}' if got
             else f'{os.path.basename(a.poster)} is not a picture ffprobe can read')

    fails, skips = RESULTS.count('FAIL'), RESULTS.count('SKIP')
    print(f'\n{RESULTS.count("PASS")} passed, {fails} failed, {skips} skipped. Skipped is not passed.')
    if fails:
        sys.exit(1)
    if skips and a.strict:
        sys.exit(2)


if __name__ == '__main__':
    main()
