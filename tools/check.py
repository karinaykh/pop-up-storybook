"""Check example projects and links offline. Use --renders to check local exports too."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
STUDIO = ROOT / 'pop-up-storybook'
# Project folder, YouTube video ID and expected frame count at 24 fps.
EXAMPLES = {
    'flower-shop': ('RR_ZveR3b38', 863),
    'whale': ('Dl1w3_szBQI', 1487),
    'catch-that-bug': ('-XsTCb0YlwE', 736),
}


def require(test, name, condition):
    if not test:
        raise ValueError(f'{name} failed the {condition} check')


def check_project(name, video_id, readme):
    project = ROOT / 'examples' / name
    source = project / 'source'
    for item in ('cover.jpg', 'poster.jpg', 'prompt.txt', 'source/film.py', 'source/README.md',
                 'source/music.py', 'source/movie/story.cjs', 'source/studies/sources/pigment.cpp'):
        require((project / item).is_file(), name, item)
    prompt = (project / 'prompt.txt').read_text(encoding='utf-8')
    require(prompt.startswith('$pop-up-storybook '), name, 'skill name')
    for shared in ('posture.cjs', 'camera.cjs', 'binding.cjs', 'director.cjs', 'foley.py'):
        actual = source / 'movie' / shared
        expected = STUDIO / 'assets/studio/movie' / shared
        require(actual.read_bytes() == expected.read_bytes(), name, 'studio copy of ' + shared)
    require((source / 'STUDIO-LICENSE.txt').read_bytes() == (STUDIO / 'LICENSE').read_bytes(),
            name, 'studio licence')

    video = 'https://youtu.be/' + video_id
    notes = (source / 'README.md').read_text(encoding='utf-8')
    title = notes.splitlines()[0].removeprefix('# ')
    require(f']({video})' in notes, name, 'project video link')
    require(f'[{title}]({video})' in readme, name, 'title link')
    images = ['cover.jpg']
    if name == 'flower-shop':
        images.append('preview.webp')
    for image in images:
        require((project / image).is_file(), name, image)
        require(f'](examples/{name}/{image})]({video})' in readme, name, image + ' link')
    for path in ('prompt.txt', 'source/README.md'):
        require(f'](examples/{name}/{path})' in readme, name, path + ' link')
    print(f'{name} passed project and link checks')


def check_render(name, count):
    media = ROOT / 'examples' / name / 'source/out/film.mp4'
    if not media.is_file():
        raise FileNotFoundError(f'Render {name} first. Expected {media}')
    data = subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', media])
    streams = json.loads(data)['streams']
    video, = [s for s in streams if s['codec_type'] == 'video']
    audio, = [s for s in streams if s['codec_type'] == 'audio']
    require((video['width'], video['height'], video['codec_name']) == (1920, 1080, 'h264'), name, 'picture')
    require(int(video['nb_frames']) == count and Fraction(video['avg_frame_rate']) == 24, name, 'timing')
    require((audio['codec_name'], audio['channels'], int(audio['sample_rate'])) == ('aac', 2, 48000), name, 'audio')
    require(abs(float(audio['duration']) - count / 24) < .06, name, 'track length')
    subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-nostdin', '-threads', '2', '-i', media,
                    '-map', '0:v:0', '-map', '0:a:0', '-f', 'null', '-'], check=True)
    print(f'{name} passed, {count} frames and stereo sound')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--renders', action='store_true',
                        help='Check all three 1080p files under examples/*/source/out/film.mp4')
    args = parser.parse_args()
    require((STUDIO / 'SKILL.md').is_file(), 'collection', 'skill folder')
    subprocess.run(['node', '--test', str(ROOT / 'tools/posture.test.cjs')], check=True)
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    require('/film.mp4)' not in readme, 'collection', 'no obsolete MP4 links')
    for name, (video_id, count) in EXAMPLES.items():
        check_project(name, video_id, readme)
        if args.renders:
            check_render(name, count)
    print('YouTube links were checked against the expected IDs. No network access was needed.')


if __name__ == '__main__':
    main()
