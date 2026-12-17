# Pop-Up Storybook

Give a coding agent an idea, a question or a script. Pop-Up Storybook helps it turn that starting point into an animated pop-up book, complete with music. You get an MP4 and the editable source.

Every illustration, every movement and every note of music is created entirely through code.

[![A flower shop pops up as a cloud waters the flowers and a snail carries a bouquet.](examples/flower-shop/preview.webp)](https://youtu.be/RR_ZveR3b38)

[Watch A Bouquet for Rain on YouTube · 36 seconds](https://youtu.be/RR_ZveR3b38) · [Read the prompt](examples/flower-shop/prompt.txt)

## Make your first film

Download and unzip this repository or clone it. Open the top-level folder in a coding agent that can edit files, run commands and inspect images. Check the [rendering requirements](#requirements) before you start.

Try this prompt with your own topic.

> Follow `pop-up-storybook/SKILL.md`. Make a 30-second film explaining why bread dough rises. Save the project in a new folder called `my-book`.

The agent proposes a storyline and continues through the illustrated storyboard, music, animation and review. For this prompt, look for the finished film in `my-book/out/film.mp4`. Keep the project folder if you want to make changes later.

To use the skill across projects, copy the entire [pop-up-storybook folder](pop-up-storybook/) into your agent’s skills directory. In Codex, you can then start a request with `$pop-up-storybook`.

## Prompt options

A topic is enough. You can also tell the agent who the film is for, what to show or when to pause.

| Option | Example |
| --- | --- |
| Audience | “Explain it to someone baking their first loaf.” |
| Story approval | “Suggest two storylines and wait for me to choose.” |
| Storyboard only | “Show me the illustrated storyboard and stop there.” |
| Layout | “Make a vertical 9:16 version for phones.” |
| Language | “Write the captions in conversational Cantonese using Traditional Chinese characters.” |
| Review | “Show me a rough cut before rendering the final film.” |

The default 16:9 layout uses one continuous illustration across both pages. In 9:16, the action moves to the tall right page. Stories can be wordless or use on-page text. For scripts outside the built-in alphabet, [choose a compatible local font](pop-up-storybook/references/lettering.md).

## Example films

Choose a cover to watch the film on YouTube.

| A setting | A concept to explain | A plot with a twist |
| :---: | :---: | :---: |
| [![Watch A Bouquet for Rain on YouTube](examples/flower-shop/cover.jpg)](https://youtu.be/RR_ZveR3b38) | [![Watch When the Sky Sang Back on YouTube](examples/whale/cover.jpg)](https://youtu.be/Dl1w3_szBQI) | [![Watch Catch That Bug! on YouTube](examples/catch-that-bug/cover.jpg)](https://youtu.be/-XsTCb0YlwE) |
| [A Bouquet for Rain](https://youtu.be/RR_ZveR3b38) · 36 s | [When the Sky Sang Back](https://youtu.be/Dl1w3_szBQI) · 62 s | [Catch That Bug!](https://youtu.be/-XsTCb0YlwE) · 31 s |
| [Prompt](examples/flower-shop/prompt.txt) · [Source](examples/flower-shop/source/README.md) | [Prompt](examples/whale/prompt.txt) · [Source](examples/whale/source/README.md) | [Prompt](examples/catch-that-bug/prompt.txt) · [Source](examples/catch-that-bug/source/README.md) |

These films began with earlier versions of the skill. For v1.0.0, we rebuilt all three from the included source and matched the original 1080p masters. Each project includes instructions for rendering the film locally at 24 fps. Giving an agent the same prompt again can lead to a different story.

## Requirements

The examples were created in Codex with [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) at maximum reasoning effort. Other coding agents can follow the same instructions. Results vary with the agent and the brief.

Local rendering was tested on macOS with Python 3.10, Node.js 22, npm, a C++17 compiler, FFmpeg with libx264 and AAC, and ffprobe. Each project lists its Python and Node.js dependencies in `requirements.txt` and `package.json`.

[Setup and rendering guide](pop-up-storybook/references/studio.md) · [Film review checklist](pop-up-storybook/references/review.md)

Run `python3 tools/check.py` from the repository root to check the example files, YouTube link assignments and joint tests offline. After rendering all three films locally, add `--renders` to check the output files with FFmpeg.

## Licence

The skill and tools are [MIT-licensed](pop-up-storybook/LICENSE). You can use them to make and publish your own films. The three example projects, their story-specific source and the media are reserved. See [licensing details](LICENSE.md).
