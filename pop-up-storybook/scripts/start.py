"""Copy the self-contained studio to an unused project path. Never render inside a skill."""
import argparse
from pathlib import Path
import shutil, json

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('destination', type=Path)
    cli.add_argument('--bird-study', action='store_true', help='Include the optional pose study for reference')
    cli.add_argument('--format', choices=('landscape','portrait'), default='landscape',
                     help='16:9 cross-page spread or native 9:16 facing-page book')
    args=cli.parse_args()
    path=args.destination.expanduser().resolve()
    home=Path(__file__).resolve().parents[1]
    if path.exists() or path.is_relative_to(home):
        cli.error("Choose an unused path outside the skill. Existing projects are never merged.")
    shutil.copytree(home/'assets'/'studio',path,ignore=shutil.ignore_patterns(
        '__pycache__','*.pyc','.DS_Store','*.so','node_modules','build','work','out'))
    shutil.copyfile(home/'LICENSE',path/'STUDIO-LICENSE.txt')
    if args.bird_study:
        shutil.copytree(home/'assets'/'bird-study', path, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns('__pycache__','*.pyc','.DS_Store'))
    design=path/'movie/design.json'
    cfg=json.loads(design.read_text())
    cfg['format']=args.format
    design.write_text(json.dumps(cfg,indent=2)+'\n')
    print('Studio copied to',path, 'for',args.format)
    print('Run python3 film.py doctor. The neutral binding is a motion test. Start your own book in movie/design.json, design.py, art.py, story.cjs and music.py. Run python3 film.py look.')

if __name__=='__main__':
    main()
