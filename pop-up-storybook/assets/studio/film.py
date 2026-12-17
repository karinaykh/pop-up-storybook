"""Build from a private copy of the studio. All indices are zero based."""
from pathlib import Path
import argparse, hashlib, json, os, shutil, subprocess, sys

ROOT=Path(__file__).resolve().parent
NODE='node'
ENV=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
cache=Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules'
if cache.exists() and not ENV.get('NODE_PATH'):
    ENV['NODE_PATH']=str(cache)
camera=['node','movie/camera.cjs']
scales={'paper':1.5,'jacket':1.5,'curl':1.5,'art':1.8,'gestures':2.4}

def run(*args,**kw):
    return subprocess.run([str(a) for a in args],env=ENV,check=True,**kw)
def doctor():
    for tool in ['node',os.environ.get('CXX','c++'),'ffmpeg','ffprobe']:
        if not shutil.which(tool):raise SystemExit('Missing '+tool)
    import numpy,scipy,PIL
    print('Python',sys.version.split()[0], 'NumPy',numpy.__version__,'SciPy',scipy.__version__,'Pillow',PIL.__version__)
    run(NODE,'-e',"console.log('Node',process.version,'Canvas',require('@napi-rs/canvas/package.json').version)")
    enc=run('ffmpeg','-hide_banner','-encoders',capture_output=True,text=True).stdout
    if 'libx264' not in enc or ' aac ' not in enc:raise SystemExit('FFmpeg needs libx264 and AAC')
    if ENV.get('STORY_FONT') and not Path(ENV['STORY_FONT']).is_file():
        raise SystemExit('STORY_FONT should point to an installed font file.')
    run(NODE,'-e',"require('./movie/lettering.cjs');console.log('Lettering ready')")
def pace(p):
    fps=p['fps']
    def section(label,n):
        print(f'{label:28} {n:5} frames   {n/fps:5.2f} s')
    pages=p['spreads']
    section('Cover through first rise',pages[0]['ready'])
    for i,q in enumerate(pages):
        if i:section('Fold, turn, next rise',q['ready']-pages[i-1]['settle'])
        section(q['name'],q['settle']-q['ready'])
    section('Last fold through cover',p['count']-pages[-1]['settle'])
    section('Total',p['count'])
    hold=sum(q['settle']-q['ready'] for q in pages)
    print(f"Open action {100*hold/p['count']:.1f}% / covers and transitions {100*(1-hold/p['count']):.1f}%")
def plan():
    return json.loads(run(*camera,'plan',capture_output=True,text=True).stdout)
def signature():
    h=hashlib.sha256()
    for folder in ['studies/sources','movie']:
        for f in sorted(Path(folder).iterdir()):
            if f.suffix in ['.py','.cpp','.json'] and f.name!='foley.py':
                h.update(f.name.encode());h.update(f.read_bytes())
    h.update(json.dumps(scales,sort_keys=True).encode())
    if ENV.get('STORY_FONT'):h.update(ENV['STORY_FONT'].encode())
    return h.hexdigest()
def paint(groups,force=False):
    key=signature()
    for name in groups:
        if not name.isidentifier():raise ValueError('Use a Python module name for each paint group')
        d=Path('build',name)
        mark=d/'.source'
        if not force and mark.exists() and mark.read_text()==key and (d/'index.json').exists():
            data=json.loads((d/'index.json').read_text())
            if all((d/(k+'.png')).is_file() for k in data):continue
        run(sys.executable,'movie/studio.py',name,str(scales.get(name,1.6)))
        mark.write_text(key)
def height_for(p,width):
    return width*p['height']//p['width']

def verify(path,p,width,silent=False):
    streams=json.loads(run('ffprobe','-v','error','-show_streams','-of','json',path,capture_output=True).stdout)['streams']
    video=next(s for s in streams if s['codec_type']=='video')
    audio=next((s for s in streams if s['codec_type']=='audio'),None)
    assert (int(video['nb_frames']),video['width'],video['height'])==(p['count'],width,height_for(p,width))
    assert video['avg_frame_rate']=='24/1' and video['pix_fmt']=='yuv420p'
    if silent:
        assert audio is None
        return
    assert audio and audio['channels']==2 and int(audio['sample_rate'])==48000
    assert abs(float(audio['duration'])-p['count']/p['fps'])<=1/p['fps']
def soundtrack(p,dest=Path('work/mix.wav')):
    from music import sound
    sound(p,dest)

def audition(p):
    """Summarise the existing score without running the picture renderer."""
    from src import score
    folder=Path('work/audition')
    folder.mkdir(exist_ok=True)
    soundtrack(p,folder/'mix.wav')
    events=[]
    for note in sorted(score.EVENTS,key=lambda e:(e.time,e.midi)):
        n=round(note.midi)
        pitch=('C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B')[n%12]+str(n//12-1)
        events.append(dict(start_seconds=round(float(note.time),4),instrument=note.instr,
                           pitch=pitch,duration_seconds=round(float(note.dur),4)))
    (folder/'notes.json').write_text(json.dumps(events,indent=2)+'\n')
    print('work/audition/mix.wav and work/audition/notes.json',len(events),'scheduled studio notes')

def video(p,width,label,silent=False):
    if not silent:soundtrack(p)
    audio_in=[] if silent else ['-i','work/mix.wav']
    audio_out=['-an'] if silent else ['-c:a','aac','-ar','48000','-b:a','192k']
    if silent:label+='-silent'
    target=Path('out',label+'.mp4')
    tmp=Path('work',label+'.partial.mp4')
    proc=subprocess.Popen([*camera,'video',str(width)],stdout=subprocess.PIPE,env=ENV)
    try:
        run('ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{width}x{height_for(p,width)}',
            '-framerate',p['fps'],'-i','pipe:0',*audio_in,'-filter_threads','2',
            '-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1',
            '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
            '-c:v','libx264','-crf','15' if label=='film' else '17','-preset','fast','-threads','4',
            *audio_out,'-movflags','+faststart',tmp,stdin=proc.stdout)
    finally:
        proc.stdout.close()
        code=proc.wait()
    if code:raise SystemExit('Drawing interrupted. Existing film preserved.')
    verify(tmp,p,width,silent)
    tmp.replace(target)
    print(target,p['count'],'frames at',p['fps'],'fps')
def main():
    os.chdir(ROOT)
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('action',choices=['doctor','plan','pace','sound','paint','still','look','check','proof','film'])
    ap.add_argument('items',nargs='*')
    ap.add_argument('--width',type=int)
    ap.add_argument('--silent',action='store_true',help='Render a silent gesture rehearsal to out/proof-silent.mp4')
    args=ap.parse_args()
    a=args.action
    if args.silent and a!='proof':ap.error('--silent is for proof only')
    if a=='doctor':return doctor()
    p=plan()
    if p["format"]=="portrait":scales["curl"]=1.2
    if a=='pace':return pace(p)
    if a in ('look','film','proof'):
        pace(p)
        if json.loads(Path('movie/design.json').read_text())['name']=='Binding study':
            print('Design study. Choose a world, a palette and a cover for the story before delivery.',file=sys.stderr)
    if a=='plan':return print(json.dumps(p,indent=2))
    for d in ['work','out']:Path(d).mkdir(exist_ok=True)
    Path('work/plan.json').write_text(json.dumps(p,indent=2))
    if a=='sound':return audition(p)
    if a=='paint':return paint(args.items or p['groups'],True)
    paint(p['groups'])
    tall=p['format']=='portrait'
    defaults=({'look':270,'check':216,'still':900,'proof':540,'film':1080} if tall else
              {'look':480,'check':384,'still':1600,'proof':960,'film':1920})
    w=defaults[a] if args.width is None else args.width
    unit=18 if tall else 16
    if w<160 or w%unit:ap.error(f'Width must be at least 160 and divisible by {unit} for this format')
    if a=='still':
        ids=[int(i) for i in args.items] or [0,*[k['ready'] for k in p['spreads']],*p['turns'],p['count']-1]
        run(*camera,a,w,*ids)
    elif a=='look':run(*camera,a,w)
    elif a=='check':run(*camera,a,w)
    else:video(p,w,a,args.silent)
if __name__=='__main__':main()
