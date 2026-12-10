"""Tests for launch_check.py, the gates for a launch film and its deliverables. Fixtures are made with ffmpeg.

Run: python3 -m unittest discover -s scripts/tests -p 'test_*.py'
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), 'launch_check.py')


def make(path, seconds, size='160x90', still=False):
    src = f'color=c=gray:s={size}:r=10:d={seconds}' if still else f'testsrc2=s={size}:r=10:d={seconds}'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', src, '-t', str(seconds),
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', path], check=True)


def write(path, text):
    with open(path, 'w') as f:
        f.write(text)
    return path


def board(path, payoff_time, override=None):
    panels = [{'time': f'{i * 3} to {i * 3 + 3} s', 'image': 'p.png', 'frame': 'f', 'words': '', 'tool': 'code',
               'sound': 's', 'cost_usd': 0} for i in range(6)]
    if payoff_time is not None:
        panels[1]['time'] = payoff_time
        panels[1]['payoff'] = True
    b = {'film': 'Test', 'version': 1, 'format': 'launch', 'track': 't', 'line': 'l', 'panels': panels}
    if override:
        b['payoff_override'] = {'reason': override}
    return write(path, json.dumps(b))


def run(*args):
    r = subprocess.run([sys.executable, '-I', SCRIPT, *args], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'ffmpeg and ffprobe are needed')
class LaunchCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        t = cls.tmp = tempfile.mkdtemp()
        cls.main = os.path.join(t, 'main.mp4')
        make(cls.main, 62)
        cls.still = os.path.join(t, 'still.mp4')
        make(cls.still, 20, still=True)
        cls.vertical = os.path.join(t, 'v916.mp4')
        make(cls.vertical, 30, size='90x160')
        cls.vertical_long = os.path.join(t, 'v916-long.mp4')
        make(cls.vertical_long, 61, size='90x160')
        cls.wide_short = os.path.join(t, 'wide-45.mp4')
        make(cls.wide_short, 45)
        cls.tall_not_916 = os.path.join(t, 'tall.mp4')
        make(cls.tall_not_916, 30, size='120x160')
        cls.too_long = os.path.join(t, 'long.mp4')
        make(cls.too_long, 70, size='90x160')
        cls.poster = os.path.join(t, 'poster.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc2=s=160x90:d=1',
                        '-frames:v', '1', cls.poster], check=True)
        cls.not_image = write(os.path.join(t, 'poster.txt'), 'not a picture')
        cls.srt_ok = write(os.path.join(t, 'ok.srt'),
                           '1\n00:00:00,500 --> 00:00:02,000\nYour inbox, sorted\n\n'
                           '2\n00:00:02,000 --> 00:00:05,000\nIn one tap, while you sleep\n')
        cls.srt_fast = write(os.path.join(t, 'fast.srt'),
                             '1\n00:00:00,000 --> 00:00:01,000\nThis line has far too many words to read in one second\n')
        cls.board_ok = board(os.path.join(t, 'ok.json'), '3 to 6 s')
        cls.board_late = board(os.path.join(t, 'late.json'), '7 to 9 s')
        cls.board_override = board(os.path.join(t, 'over.json'), '7 to 9 s', 'Cold open on the founder first.')
        cls.board_none = board(os.path.join(t, 'none.json'), None)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp)

    def full(self, *extra, film=None):
        return run(film or self.main, '--board', self.board_ok, '--srt', self.srt_ok, '--poster', self.poster,
                   '--cutdowns', self.vertical, *extra)

    def test_all_pass(self):
        code, out = self.full('--strict')
        self.assertEqual(code, 0, out)
        self.assertIn('7 passed, 0 failed, 0 skipped', out)

    def test_short_film_fails_launch_length(self):
        code, out = self.full(film=self.vertical)
        self.assertEqual(code, 1)
        self.assertRegex(out, r'FAIL length')

    def test_payoff_from_the_board(self):
        self.assertRegex(self.full()[1], r'PASS payoff .*3 s')
        code, out = run(self.main, '--board', self.board_late, '--srt', self.srt_ok, '--poster', self.poster,
                        '--cutdowns', self.vertical)
        self.assertEqual(code, 1)
        self.assertRegex(out, r'FAIL payoff')

    def test_board_override_passes_and_names_the_reason(self):
        code, out = run(self.main, '--board', self.board_override, '--srt', self.srt_ok, '--poster', self.poster,
                        '--cutdowns', self.vertical)
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r'PASS payoff .*override.*Cold open on the founder first\.')

    def test_late_payoff_at_fails(self):
        code, out = run(self.main, '--payoff-at', '9', '--srt', self.srt_ok, '--poster', self.poster,
                        '--cutdowns', self.vertical)
        self.assertEqual(code, 1)
        self.assertRegex(out, r'FAIL payoff')

    def test_no_payoff_fails(self):
        code, out = run(self.main, '--srt', self.srt_ok, '--poster', self.poster, '--cutdowns', self.vertical)
        self.assertRegex(out, r'FAIL payoff')
        code, out = run(self.main, '--board', self.board_none, '--srt', self.srt_ok, '--poster', self.poster,
                        '--cutdowns', self.vertical)
        self.assertRegex(out, r'FAIL payoff')

    def test_still_picture_fails_opening_and_moving(self):
        code, out = run(self.still, '--min', '15', '--payoff-at', '2', '--no-voice')
        self.assertEqual(code, 1)
        self.assertRegex(out, r'FAIL opening')
        self.assertRegex(out, r'FAIL moving')

    def test_captions_too_fast_fail_mute(self):
        code, out = run(self.main, '--payoff-at', '3', '--srt', self.srt_fast)
        self.assertEqual(code, 1)
        self.assertRegex(out, r'FAIL mute')

    def test_no_captions_fails_mute_unless_no_voice(self):
        self.assertRegex(run(self.main, '--payoff-at', '3')[1], r'FAIL mute')
        code, out = run(self.main, '--payoff-at', '3', '--no-voice', '--poster', self.poster,
                        '--cutdowns', self.vertical, '--strict')
        self.assertRegex(out, r'SKIP mute')
        self.assertEqual(code, 2, out)

    def test_channels_need_a_9x16_cut(self):
        self.assertRegex(self.full('--cutdowns', self.wide_short)[1], r'FAIL channels .*no 9:16')
        self.assertRegex(self.full('--cutdowns', self.tall_not_916)[1], r'FAIL channels .*no 9:16')

    def test_channels_need_a_cut_under_60_s(self):
        code, out = self.full('--cutdowns', self.vertical_long)
        self.assertRegex(out, r'FAIL channels .*no cut under 60 s')

    def test_channels_two_cuts_can_cover_both(self):
        code, out = self.full('--cutdowns', f'{self.vertical_long},{self.wide_short}')
        self.assertRegex(out, r'PASS channels')

    def test_channels_refuse_a_cut_longer_than_the_main_film(self):
        self.assertRegex(self.full('--cutdowns', f'{self.vertical},{self.too_long}')[1], r'FAIL channels .*longer than the main film')

    def test_missing_deliverables_fail(self):
        code, out = run(self.main, '--payoff-at', '3', '--srt', self.srt_ok)
        self.assertEqual(code, 1)
        self.assertRegex(out, r'FAIL channels')
        self.assertRegex(out, r'FAIL poster')

    def test_poster_must_be_a_picture(self):
        self.assertRegex(self.full('--poster', self.not_image)[1], r'FAIL poster')


if __name__ == '__main__':
    unittest.main()
