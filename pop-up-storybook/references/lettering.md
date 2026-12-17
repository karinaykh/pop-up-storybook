# Lettering on paper

Decide first what a reader needs to see. A wordless page needs no caption space. If words help, give them a quiet piece of paper, a reading direction and a time when the reader can look away from the action. Let a short answer sit near its speaker. Place the thought before adding flourishes.

## A small painted alphabet

The studio includes an original stroke alphabet, with no font download. `movie/lettering.cjs` draws a line once, then attaches the same grain to the moving paper on each frame. `cap` is the height of a capital in the active stage units. Brush size, tracking and arch are in hundredths of that height. Try the words on the actual spread at 384 pixels wide. Watch the counters in small letters, punctuation and decimal points.

```js
const {letter, say, words} = require('./narrative.cjs')

// Landscape jacket 772 × 722. Portrait jacket 787 × 1327.
letter(g, title, 386, 170, 82, {
  limit: 560, minCap: 52, color: C.light, weight: 17, arch: 10
})

// A single reply on a resting spread. x comes from the page choice.
say(g, reply, {side: 'right', cap: 45, y: 750})

// Within draw(g, {local,u}), use seconds relative to the settled page.
if (u === 1) words(g, local, [
  [start, end, thought, 54, {side: 'auto', cap: 43}]
])
```

Use the calls separately where appropriate. `letter` centres on x with baseline y and accepts `align`, `angle` in radians, `slant`, `weight`, `tracking`, `arch`, `color`, `accent`, `texture`, `seed`, `brushwork` and a uniform width `limit`. Check the actual edges of ink and curved baselines against the jacket art. For a busy sign, reduce the wording and choose quieter strokes. A short heading and a small reading line need different spacing.

For portrait, keep the thought together on the right page. Use `side: 'auto'` or `'right'`. A single line defaults to y = 1220. Use `|` in `words` for a deliberate second line. Rewrite long phrases to fit and check both baselines. Avoid the landscape break `~`.

For landscape narrative lines, `say` protects the spine. `auto` chooses one page for a short phrase and a balanced word break for longer phrases. Use `side` of `left`, `right` or `spread` when staging matters. Put a single `~` at a meaningful word space to choose the break yourself. Enclose a phrase in `*…*` for an accent colour. Close emphasis before a break. `words` fades in and out on a stable baseline and supports a second line separated by `|`. The fourth tuple item preserves the old nominal type size. Explicit `cap` in the options overrides it. A line below `minCap` asks for a rewrite or another beat. Inspect the settled pose for collisions with art.

Use a different face when the story or language calls for one. Set `font` and optional `style` to use a locally available family. A phrase with unsupported glyphs uses `STORY_FONT` or the configured `face`. Check actual rendering and shaping. Choose breaks by hand for scripts without spaces. Full title masks remain available in `movie/jacket.py`. Never redistribute a system font.

## Read a finished film

```sh
python3 "$SKILL/scripts/reading.py" out/film.mp4
```

Use the matching work folder from that render. This extracts the covers and a full-opacity sample of each recorded passage from the encoded film at 384 pixels wide, with a spread sample for silent pages. `reading.json` records timing and capital heights at that width. Add `--frames` followed by frame numbers for painted signs and free lettering. Read without pausing once. Check gutter, margins, contrast, word breaks and what the viewer misses while reading. If the action and words compete, change their timing, scale or placement.
