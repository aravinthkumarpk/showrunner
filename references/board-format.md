# The storyboard: panel spec and versioning

Step 3. The board is where the director says no cheaply. The director's words: "iterate as much as feasible here ... so that cost is reduced later". On Film A, every "show me the board" round cost minutes; every change after a render cost a re-render.

## What a board is

One PNG image, 6 to 9 panels, laid on the measured grid from step 2. Made with `scripts/board.mjs` from a JSON file. Panel images are real stills: for a code film, capture them from the timeline with `capture.mjs --stills` (so the board and the film are the same pixels, the BLISS "build the tool first" lesson); before any code exists, use rough frames, and say so on the panel.

## Panel spec

Every panel carries all six. `board.mjs` refuses a panel that misses one.

| Field | What goes in it | Example |
|---|---|---|
| `time` | Start to end on the grid, in seconds, or "on beat n" | "12 s, on the beat" |
| `image` | The frame (a still) | `t_12.95.png` |
| `frame` | What the viewer sees, in one sentence. Where the eye lands. | "The mascot hatches; the panel lists the team." |
| `words` | Every on-screen word, exactly as it will appear. `""` means none, on purpose. | "Failed payment win-back" |
| `tool` | What makes it: code (seek(t)), product art, generated (model), live footage | "code + product art" |
| `sound` | The cue that lands on this panel | "snare + sparkle on beat 25" |
| `cost_usd` | Money to build this panel if locked. 0 for code. | 0 |

Optional `options`: two or more `{ label, image }` for a doubtful beat. They render side by side with a "choose one" tag. Recommend one in your message; do not leave the director a menu.

Optional `payoff`: `true` on the one panel where the payoff lands on screen. A board may mark at most one.

Board-level fields: `film`, `version`, `changelog` (required from v2, one line), `track`, `duration_s`, `line` (the agreed one line), `format` (`demo` or `launch`; leave it out for a demo), and `payoff_override` (launch boards only, below). The sheet shows the total build cost at the top right, so every board says what a yes costs.

```sh
node scripts/board.mjs <film>/board/board-v2.json
```

## Launch boards: the payoff by 5 s

A launch film shows its payoff in the first 5 s (Signalful launch playbook, rule 6). On a board with `"format": "launch"`, `board.mjs`:

- needs exactly one panel with `"payoff": true`;
- needs that panel's `time` to start with seconds, like `"3.2 to 5 s"` or `"4 s, on the beat"` (`"on beat 8"` is refused, because it cannot be checked);
- refuses the board if the payoff panel starts after 5.0 s.

The only way past is an override with the director's reason, on one line:

```json
"payoff_override": { "reason": "The director wants ten seconds of the founder's problem first." }
```

The sheet shows the reason under the title, and `board.mjs` appends one line per board version to `<film>/overrides.md` (the folder above `board/`, or the JSON's own folder if it is not called `board`): the date, the board version, the payoff time and the reason. Record the director's words in the ledger too. An override nobody asked for is a gate passed on the director's behalf, which this skill never does.

`launch_check.py --board` reads the same panel from the locked board at step 6, so the cut is checked against the time the director agreed.

## Before you show a board

1. Re-capture every still from the current timeline. A stale still is how the rejected floating box came back on an earlier Film A board.
2. Diff it against the last board the director saw: list what changed in the changelog, and check nothing the director rejected has returned (keep a "rejected" list at the bottom of the ledger).
3. Check alignment, highlights and finish on every still (rule 17). Run the `impeccable` critique on the frames if anything looks generic.
4. Read the words on every panel against the board JSON and against the real product.
5. Check that each panel's on-screen words fit their hold. Time the hold from when the whole line is settled to when it starts to leave, and compare: a short label needs at least 0.8 s, a sentence about 0.3 s per word (at least 1.2 s). Fast in, then hold; never fast in, then gone. A panel whose words do not fit gets a longer hold, fewer words, or a staggered reveal that holds the full set. Text that is only texture is exempt; say so in the panel's `words` field. The full rule is in `techniques.md` section 7. Source: brag (github.com/latent-spaces/brag, MIT), `references/step-2-plan.md`. Why: the board is the cheapest place to find a line that flashes past, and a feed viewer gets one pass at it.
6. For a film with chat messages or more than a few lines of text, attach the reading-time table and the legibility table below, measured on the current timeline. A row that fails is fixed on this board, before any cut. On Film D a board went out with nine messages held too briefly, flagged in a note but not fixed, and the first cut came back as hard to read (rules 42 to 44).
7. If a panel locks to a music cue, say so in its `sound` field (`cue lock: beat 12`). Use 1 to 3 cue locks per film (`techniques.md` section 7).
8. Open the PNG and look at it yourself.

## The reading-time and legibility tables

Make these for any film where text carries the story: chat messages, captions or more than one giant line a beat. Measure them in the page, not by eye, and keep them in the film folder next to the board (for example `copy-vN.md`, which also lists every on-screen word in order). Make one pair of tables for every format the film ships in.

**Reading time, one row per message or line:**

| Message | What | Words | Readable for (s) | Needs (s) | Result |
|---|---|---|---|---|---|
| m1 | assistant, text: 9 orders came back last week. Want a fix? | 9 | 3.90 | 3.70 | PASS |
| m2 | assistant, text + 2 reply buttons | 13 | 4.95 | 4.90 | PASS |

- Needs: 0.3 s a word plus 1 s for a message, and the floors in `techniques.md` section 7 for stage lines.
- Readable for: sample every 0.05 s, and count only the time the message is opaque, unblurred, inside the frame and its chat view, and not covered by a scrim, a menu or a sheet.
- Words: leave out time stamps, and count reply buttons.
- Giant lines get their own rows: words a line (at most 5, at most 2 lines), time on screen, time needed.

**Legibility, one row per text element:**

| Message | Element | Text | Size on screen (px) | Cap height (px) | Contrast (ratio, need) | Result |
|---|---|---|---|---|---|---|
| m5 | hero | 13 of 16 | 151.3 | 110.0 | 8.89:1, 3 | PASS |
| m5 | image word | orders confirmed | 44.5 | 32.4 | 10.05:1, 3 | PASS |

- Measure the rendered size at the middle of each hold, with the camera where it is at that moment.
- Floors at 1080p: hero numbers at least 64 px; other words inside an image at least 28 px; chat text a cap height of at least 30 px (about a 41 px font for a typical sans). In a 9:16 cut, a chat font of at least 40 px, and every label at least 30 px.
- Contrast comes from `scripts/contrast.mjs` at the same time.
- Time stamps, a voice-note length and dimmed older bubbles are texture. Mark them as texture, not as passes.

When the tables and the brief's length disagree, the tables win. Cut a message or show two short ones at once. Never shorten a hold (rule 44).

## Versioning rules

- `board-v1.png`, `board-v2.png`, and so on. Never overwrite a version; `board.mjs` refuses.
- From v2, a one-line changelog on the sheet. The detail goes in the ledger.
- Keep what worked. Each new version lists, in the ledger, what it kept from earlier versions (the director asked "what can we bring in from the previous version" three times on Film A).
- "Lock the board" is the director's words, recorded verbatim in the ledger with the version. Nothing else locks it.
- After the lock, any change to story, words, order or timing is a new board version, shown to the director, before it reaches the build. Polish inside a panel (finish, easing, glow) is not a story change.
- A change to the brief after a cut (a new point to show, a new figure, a beat cut) goes into the ledger verbatim and becomes a new board version, locked again before the next cut. On Film D a first-cut verdict became board v8, and a change to one figure and one beat became board v9 (rule 48).

## The animatic

After the board looks right and before the lock:
1. Put the panel stills on the real track at their grid times: `ffmpeg -f concat` of the stills with each one's duration, plus the score. For a code film, a 1080p render with low effort settings is the animatic.
2. Show it to the director with sound.
3. Run the cold-viewer test (below).

## The cold-viewer retell test (sound off)

1. Give a fresh agent with no project context only the animatic frames in order, as stills or a contact sheet, with no sound and no captions beyond what is on screen.
2. Ask it to retell the film in three sentences: who it is for, what changes, what the viewer should do.
3. Compare against the five agreed lines. Each line it misses is a story fault on the board, not a polish fault.
4. Report the result to the director with the animatic. This test supports the director's eye; it never replaces it. Film B's animatic passed a model retell and it was rejected on sight (rule 28).

Feeds autoplay muted, so a film that fails sound-off fails in the feed.
