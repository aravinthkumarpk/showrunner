// Tests for board.mjs. Needs Google Chrome and ffmpeg. Run: node --test 'scripts/tests/*.test.mjs'
import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, rmSync, writeFileSync, existsSync, readFileSync, mkdirSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { runNode, pngSize, makePng } from './helpers.mjs';
import { validateBoard, payoffStart, filmFolder, logOverride } from '../board.mjs';
import { findChrome } from '../lib/chrome.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const BOARD = join(here, '..', 'board.mjs');
const skip = findChrome() ? false : 'Google Chrome not found (set CHROME to its binary); board render tests did not run';
let tmp;

const panel = (i) => ({
  time: `${i * 3} to ${i * 3 + 3} s`, image: `p${i}.png`, frame: `Frame ${i}: the product window, one card moving`,
  words: `Line ${i}`, tool: 'code (seek(t))', sound: `kick on beat ${i}`, cost_usd: i === 2 ? 0.4 : 0,
});
const board = (n, extra = {}) => ({ film: 'Test film', version: 1, track: 'synth score, 120 BPM', duration_s: 20, line: 'Anyone can build an agent.', panels: Array.from({ length: n }, (_, i) => panel(i + 1)), ...extra });
const write = (name, obj) => { const f = join(tmp, name); writeFileSync(f, JSON.stringify(obj)); return f; };

before(async () => {
  tmp = mkdtempSync(join(tmpdir(), 'board-'));
  const colours = ['red', 'green', 'blue', 'orange', 'purple', 'gray', 'yellow', 'navy', 'teal', 'pink'];
  for (let i = 1; i <= 10; i += 1) await makePng(join(tmp, `p${i}.png`), colours[i - 1], '320x180');
});
after(() => rmSync(tmp, { recursive: true, force: true }));

test('validate: 6 to 9 panels only', () => {
  assert.throws(() => validateBoard(board(5), tmp), /6 to 9/);
  assert.throws(() => validateBoard(board(10), tmp), /6 to 9/);
  assert.doesNotThrow(() => validateBoard(board(6), tmp));
  assert.doesNotThrow(() => validateBoard(board(9), tmp));
});

test('validate: every panel names frame, time, words, tool, sound and cost', () => {
  const b = board(6); delete b.panels[2].sound;
  assert.throws(() => validateBoard(b, tmp), /panel 3.*sound/);
  const c = board(6); delete c.panels[0].cost_usd;
  assert.throws(() => validateBoard(c, tmp), /panel 1.*cost_usd/);
});

test('validate: words may be empty on purpose but must be stated', () => {
  const b = board(6); b.panels[1].words = '';
  assert.doesNotThrow(() => validateBoard(b, tmp));
});

test('validate: v2 and later need a one-line change log', () => {
  assert.throws(() => validateBoard(board(6, { version: 2 }), tmp), /changelog/);
  assert.throws(() => validateBoard(board(6, { version: 2, changelog: 'one\ntwo' }), tmp), /one line/);
  assert.doesNotThrow(() => validateBoard(board(6, { version: 2, changelog: 'Opening cut to 1 s.' }), tmp));
});

test('validate: a missing image is named', () => {
  const b = board(6); b.panels[4].image = 'nope.png';
  assert.throws(() => validateBoard(b, tmp), /nope\.png/);
});

test('validate: options need two or more images with labels', () => {
  const b = board(6); b.panels[2].options = [{ label: 'A', image: 'p7.png' }];
  assert.throws(() => validateBoard(b, tmp), /options/);
});

const launch = (payoffTime, extra = {}) => {
  const b = board(6, { format: 'launch', ...extra });
  b.panels[1].time = payoffTime; b.panels[1].payoff = true;
  return b;
};

test('payoff: the start time is read from the panel time in seconds', () => {
  assert.equal(payoffStart({ time: '3.2 to 5 s' }), 3.2);
  assert.equal(payoffStart({ time: '4 s, on the beat' }), 4);
  assert.equal(payoffStart({ time: '0-2.5 s' }), 0);
  assert.equal(payoffStart({ time: 'on beat 4' }), null);
});

test('payoff: a launch board with the payoff panel by 5.0 s passes', () => {
  assert.doesNotThrow(() => validateBoard(launch('3 to 6 s'), tmp));
  assert.doesNotThrow(() => validateBoard(launch('5 to 7 s'), tmp));
});

test('payoff: a launch board refuses a payoff panel that starts after 5.0 s', () => {
  assert.throws(() => validateBoard(launch('5.5 to 8 s'), tmp), /panel 2.*5\.5 s.*5\.0 s/);
});

test('payoff: a launch board needs exactly one payoff panel', () => {
  const none = board(6, { format: 'launch' });
  assert.throws(() => validateBoard(none, tmp), /payoff/);
  const two = launch('2 to 4 s'); two.panels[2].payoff = true;
  assert.throws(() => validateBoard(two, tmp), /one payoff panel/);
});

test('payoff: the payoff panel time must be in seconds on a launch board', () => {
  assert.throws(() => validateBoard(launch('on beat 4'), tmp), /seconds/);
});

test('payoff: an override needs a stated one-line reason', () => {
  assert.doesNotThrow(() => validateBoard(launch('7 to 9 s', { payoff_override: { reason: 'The director wants the cold open on the founder first.' } }), tmp));
  assert.throws(() => validateBoard(launch('7 to 9 s', { payoff_override: { reason: '' } }), tmp), /reason/);
  assert.throws(() => validateBoard(launch('7 to 9 s', { payoff_override: { reason: 'one\ntwo' } }), tmp), /one line/);
  assert.throws(() => validateBoard(launch('7 to 9 s', { payoff_override: 'because' }), tmp), /reason/);
});

test('payoff: demo boards keep their old rules', () => {
  const b = board(6); b.panels[4].payoff = true; b.panels[4].time = '12 to 15 s';
  assert.doesNotThrow(() => validateBoard(b, tmp));
  assert.doesNotThrow(() => validateBoard(board(6, { format: 'demo' }), tmp));
  assert.throws(() => validateBoard(board(6, { format: 'hero' }), tmp), /format/);
});

test('payoff: an override is logged in the film folder', () => {
  const film = join(tmp, 'film'); const dir = join(film, 'board'); mkdirSync(dir, { recursive: true });
  assert.equal(filmFolder(dir), film);
  assert.equal(filmFolder(tmp), tmp);
  const b = launch('7 to 9 s', { version: 3, payoff_override: { reason: 'Cold open on the founder first.' } });
  const log = logOverride(b, dir);
  assert.equal(log, join(film, 'overrides.md'));
  logOverride(b, dir);
  const text = readFileSync(log, 'utf8');
  assert.match(text, /board v3.*7 s.*Cold open on the founder first\./);
  assert.equal(text.match(/Cold open/g).length, 1, 'one line per board version');
  assert.equal(logOverride(launch('3 to 5 s'), dir), null);
});

test('render: writes board-v1.png at 2400 px wide and keeps the HTML beside it', { skip }, async () => {
  const b = board(7); b.panels[3].options = [{ label: 'A: hard cut', image: 'p8.png' }, { label: 'B: glide', image: 'p9.png' }];
  const f = write('board.json', b);
  const r = await runNode(BOARD, [f]);
  assert.equal(r.code, 0, r.stderr);
  assert.ok(existsSync(join(tmp, 'board-v1.png')));
  assert.equal(pngSize(join(tmp, 'board-v1.png')).width, 2400);
  assert.ok(existsSync(join(tmp, 'board-v1.html')));
  assert.match(r.stdout, /USD 0\.40/);
});

test('render: never overwrites an existing version', { skip }, async () => {
  const f = write('board-again.json', board(6));
  const r = await runNode(BOARD, [f]);
  assert.notEqual(r.code, 0);
  assert.match(r.stderr, /already exists/);
});

test('render: bad JSON fails loudly', async () => {
  const f = join(tmp, 'bad.json'); writeFileSync(f, '{nope');
  const r = await runNode(BOARD, [f]);
  assert.notEqual(r.code, 0); assert.match(r.stderr, /JSON/);
});

test('render: a launch board with an override renders and logs it', { skip }, async () => {
  const dir = join(tmp, 'film2', 'board'); mkdirSync(dir, { recursive: true });
  const b = launch('7 to 9 s', { payoff_override: { reason: 'Cold open on the founder first.' } });
  b.panels.forEach((p) => { p.image = join('..', '..', p.image); });
  const f = join(dir, 'board-v1.json'); writeFileSync(f, JSON.stringify(b));
  const r = await runNode(BOARD, [f]);
  assert.equal(r.code, 0, r.stderr);
  assert.match(readFileSync(join(dir, 'board-v1.html'), 'utf8'), /Payoff/);
  assert.match(readFileSync(join(tmp, 'film2', 'overrides.md'), 'utf8'), /Cold open/);
  assert.match(r.stdout, /override/);
});
