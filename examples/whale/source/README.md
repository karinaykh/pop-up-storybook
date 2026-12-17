# When the Sky Sang Back

[Watch on YouTube · 62 seconds](https://youtu.be/Dl1w3_szBQI) · [Read the prompt](../prompt.txt) · [View a still](../poster.jpg)

Pip wants to dance with someone. A recording of her song reaches Astra, a little brass star. The two short notes and a long, rising note travel from Pip to her video, into a music box, and finally back to her as a duet.

This independent storybook introduces GPT-6.3 Astra. The star, the whales and the paper roll are invented. The roll stands for code, a set of instructions for a computer. One instruction plays a sound. Another changes the position of a drawing. When the computer does both at the right times, a tune and an animation play together.

## About the release

OpenAI’s [launch announcement](https://openai.com/index/introducing-gpt-6-3-astra/) discusses interpreting sound and motion in video and using code to create animation. The music box is a story metaphor.

In this film the computer follows real instructions. The score is synthesized in Python. The paper puppets are animated in JavaScript. Both use the same timing file. The story illustrates a way to use code to make music and animation. It is a fictional example, with no live model call or service needed to replay the film.

## Where to edit

- Change the musical entries in `tune.json`. The times are seconds from the opening of each spread. Each call lasts two short notes and a longer third note.
- Change the words, layout or page timing in `movie/story.cjs`.
- Change how Pip breathes, sings, turns and rises in `movie/swim.cjs`.
- Repaint the whales in `movie/art.py`, the sea and galaxies in `movie/sea.py`, the music box in `movie/box.py`, and the jacket and table in `movie/design.py`.
- Write new notes or change the shape of Pip’s voice in `music.py`. The instrument bank is in `src/score.py`. The rustle of paper and the hinges are in `movie/foley.py`.

## Rebuild

Use a terminal in the unzipped directory. The original environment used Python 3.10, Node.js 22, npm, a C++17 compiler, FFmpeg with libx264 and AAC, and ffprobe.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
npm ci
python3 film.py doctor
python3 film.py look
python3 film.py sound
python3 film.py check
python3 film.py proof
python3 film.py film
```

The master is `out/film.mp4` at 1920 × 1080, 24 frames per second. The stereo audio runs at 48 kHz. Try `python3 film.py still 1204 --width 1920` to render one frame. The build creates local folders for the generated artwork, previews and sound. The drawing and audio use fixed random seeds. Image and sound encoding can vary by platform.

## Reuse

This example and its story-specific source are reserved. The shared studio code retains its [MIT licence](STUDIO-LICENSE.txt). See [repository licensing](../../../LICENSE.md) for the scope.
