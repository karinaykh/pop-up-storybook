# Catch That Bug!

[Watch on YouTube · 31 seconds](https://youtu.be/-XsTCb0YlwE) · [Read the prompt](../prompt.txt) · [View a still](../poster.jpg)

A pond comedy in one continuous pop-up spread. The three frogs are fictional contestants. Fable 5.2 plots a landing, Neon races ahead and Astra 6.3 follows every change of direction. The last laugh belongs to a yellow bug in patent tap shoes.

The master is a 1920 × 1080, 24 fps film with 736 frames and 48 kHz stereo sound. Its running time is 30.67 seconds. The lettering is in English. The music and sound effects carry the dance without narration.

## Make a copy and render

Use Python 3.10, a C++17 compiler, Node 22, FFmpeg with libx264 and AAC, and ffprobe. The first build compiles the local paint engine. The following commands install the project dependencies and run a check from the extracted folder.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
npm ci
python3 film.py doctor
python3 film.py plan
python3 film.py look
python3 film.py check
```

Render a still, audition the stereo mix, make a 960-pixel proof or render the full film with these commands.

```sh
python3 film.py still 547 --width 1920
python3 film.py sound
python3 film.py proof
python3 film.py film
```

Find the picture and movies in `out/` and the music audition in `work/audition/mix.wav`. Subsequent renders can reuse the local `build/` cache. The project contains the painting instructions, stroke alphabet and synthesiser source. No pre-rendered actors or audio tracks are required.

## Change the story

| File | What to edit |
| --- | --- |
| `movie/design.py` and `movie/design.json` | Pond surface, cover paint, stitching and palette |
| `movie/art.py` | Sky, water, rushes, floating leaves, frog portraits, bug and tap shoes |
| `movie/story.cjs` | Cover words, physical layers, curtain timing and storyboard moments |
| `movie/chase.cjs` | Captions, flight path, predicted landing, three tongue paths and bow |
| `movie/players.cjs` | Eyes, limbs, balance, individual steps, jump and curtain call |
| `movie/cues.json` | Book timing and tap frames shared by sound and picture |
| `music.py` | The Bullrush Two-Step, shoe clicks, buzzing and slurps |

The open spread starts its local clock on global frame 96. The cues in `movie/cues.json` use local frames for events on the open spread. The table below uses zero-based global frames. Several flight and instrument phrases have individual timings in their source files. Check those after changing a cue.

| Frames | Action and sound |
| --- | --- |
| 0–67 | The opening jacket reads “Catch That Bug!” A clarinet pickup leads into the hinge. |
| 68–150 | The marsh rises, three frogs look up, and the bug tests the air. |
| 151–230 | Fable traces a dotted prediction, then strikes an empty target. Marimba counts the arc. |
| 231–299 | Neon makes two quick attempts against racing clarinet runs. |
| 300–386 | Astra steers after each swerve, with a new ending to each musical phrase. |
| 387–447 | All three frogs try together. Their tongues cross and loop as the bug flies up. |
| 448–509 | The knot tightens. The bug lands, then tests the new stage with two taps. |
| 510–582 | The band joins the tap routine and catches the jump on its final chord. |
| 583–626 | A second kind of bow. The frog audience follows the dancer. |
| 627–735 | The page folds flat. “It’s a Feature!” appears as the cover swings shut. |

The supplied Pop-Up Storybook studio handles binding, rendering and synthesis. The cast, scenes, choreography, dialogue-free story and score were made for this film.

## Reuse

This example and its story-specific source are reserved. The shared studio code retains its [MIT licence](STUDIO-LICENSE.txt). See [repository licensing](../../../LICENSE.md) for the scope.
