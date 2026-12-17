# A Bouquet for Rain

[Watch on YouTube · 36 seconds](https://youtu.be/RR_ZveR3b38) · [Read the prompt](../prompt.txt) · [View a still](../poster.jpg)

An original pop-up film in three spreads, lasting 863 frames at 24 fps. The film uses hand-lettered English captions, an instrumental score and paper sounds. There is no spoken track.

## Story

All spring, Rain watered Fern’s flowers.

Everyone got a bunch. Except Rain.

Fern saved three tulips for one last delivery.

“For you, Rain!”

“For me?”

Rain cried three happy tears.

By breakfast… even the cracks had bouquets.

## Working with this edition

This project contains the original painted paths, timing and score, plus the small Pop-Up Storybook rendering studio. All artwork and sound can be rebuilt locally. No source bitmaps or recorded performances are required.

The build used Python 3.10, Node 22, a C++17 compiler, FFmpeg with H.264 and AAC, and ffprobe on macOS. To install the two sets of dependencies, open a terminal in the extracted folder and run the following commands.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
npm ci
python3 film.py doctor
```

Run individual steps as needed.

```sh
python3 film.py plan
python3 film.py look
python3 film.py still 120 448 767 --width 1920
python3 film.py sound
python3 film.py check
python3 film.py proof
python3 film.py film
```

The first paint compiles two local C++ libraries. The output movie is `out/film.mp4`. The separate `work` and `build` folders hold diagnostics, audio and generated paint.

| Where | What to edit |
| --- | --- |
| `movie/story.cjs` | Staging, movements, cover lettering, captions, duration and proof frames |
| `movie/art.py` | Fern, the shop, the street, the snail, the kite and its reel |
| `movie/florist.py` | Tulips, bouquet, bow, cloud and raindrops |
| `movie/design.py` and `movie/design.json` | Table, jacket and palette |
| `music.py` | Three-note theme, instrumental lines, breeze, reel sounds and water drops |
| `src/score.py` and `movie/foley.py` | Synthesised instruments and paper sounds |
| `studies/sources` | Gouache brushes and pigment rendering |
| `film.py` | Build, checks, encoding and audio synchronisation |

If you change the timing, the page-relative music follows the start of each spread. Match any new within-page cues in `music.py` to the changed movement in `movie/story.cjs`.

## Reuse

This example and its story-specific source are reserved. The shared studio code retains its [MIT licence](STUDIO-LICENSE.txt). See [repository licensing](../../../LICENSE.md) for the scope.
