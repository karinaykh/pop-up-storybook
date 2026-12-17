"""Show the lettering at phone size and list the time each passage gets on paper.
Run from a rendered project. Explicit --frames are zero-based and supplement automatic choices.
"""
import argparse
import json
from pathlib import Path
import subprocess
from PIL import Image, ImageDraw

def passages(rows,design_width=1600):
    spans={}
    for n,text,l,r,y,cap,opacity in rows:
        if opacity<.85:continue
        key=(text,l,r,y,cap)
        group=spans.setdefault(key,[])
        if group and group[-1][1]+1==n:group[-1][1]=n
        else:group.append([n,n])
    items=[]
    for (text,l,r,y,cap),windows in spans.items():
        for a,b in windows:
            items.append(dict(text=text,start=a,end=b,seconds=round((b-a+1)/24,2),
                              cap_at_384=round(cap*384/design_width,2),left=l,right=r,baseline=y))
    return sorted(items,key=lambda i:(i['start'],i['left']))
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('movie',type=Path)
    ap.add_argument('--dest',type=Path)
    ap.add_argument('--frames',type=int,nargs='+',default=[])
    ap.add_argument('--work',type=Path,help='Matching folder with plan.json and lettering.json')
    args=ap.parse_args()
    src=args.movie.resolve()
    out=args.dest or src.parent/'reading'/src.stem
    work=args.work or src.parent.parent/'work'
    def data(name):return json.loads((work/(name+'.json')).read_text())
    plan=data('plan');lines=data('lettering')
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries',
                'stream=nb_frames,avg_frame_rate,width,height','-of','json',str(src)]))['streams'][0]
    count=plan['count']
    if lines['count']!=count or int(info['nb_frames'])!=count or info['avg_frame_rate']!='24/1':
        ap.error('Use a 24 fps film and the matching work folder from the same render.')
    tall=info['height']>info['width']
    dw,dh=(900,1600) if tall else (1600,900)
    if info['height']*dw!=info['width']*dh or plan.get('width',dw)!=dw:
        ap.error('Video and design must have the same format.')
    h=round(384*dh/dw)
    phrases=passages(lines['type'],dw)
    ids={0,count-1,*args.frames}
    for p in plan['spreads']:
        if not any(p['ready']<=v['start']<p['settle'] for v in phrases):
            ids.add((p['ready']+p['settle'])//2)
    # Prefer the middle of a short reply when a longer title is visible alongside it.
    # Avoid sampling one caption during another caption's fade.
    for a in sorted(phrases,key=lambda r:r['end']-r['start']):
        if not any(a['start']<=n<=a['end'] for n in ids):
            ids.add((a['start']+a['end'])//2)
    ids=sorted(ids)
    if min(ids)<0 or max(ids)>=count:ap.error('Frame outside the film.')
    filt="select='"+'+'.join('eq(n,%d)'%n for n in ids)+"',scale=384:"+str(h)+":flags=lanczos"
    cmd=['ffmpeg','-v','error','-i',str(src),'-an','-vf',filt,'-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','pipe:1']
    out.mkdir(parents=True,exist_ok=True)
    with subprocess.Popen(cmd,stdout=subprocess.PIPE) as reader:
        for i,n in enumerate(ids):
            if i%8==0:
                sheet=Image.new('RGB',(780,(h+28)*((min(8,len(ids)-i)+1)//2)),'#f7f2e7')
                draw=ImageDraw.Draw(sheet)
            x,y=(i%2)*396,(i%8//2)*(h+28)
            tile=Image.frombytes('RGB',(384,h),reader.stdout.read(384*h*3))
            sheet.paste(tile,(x,y))
            draw.text((x+6,y+h+4),f'Frame {n}     {n/24:.2f} s',fill='#23394a')
            if i%8==7 or i==len(ids)-1:
                sheet.save(out/f'read-{i//8+1:02d}.png')
        if reader.stdout.read() or reader.wait():raise RuntimeError('Unexpected decode result')
    (out/'reading.json').write_text(json.dumps(dict(frames=ids,lines=phrases),ensure_ascii=False,indent=2)+'\n')
    print('Inspect',len(ids),'frames at 384 pixels wide in',out)
    print('Recorded',len(phrases),'caption fragments at 85% opacity or higher. Check signs and free lettering separately.')
if __name__=='__main__':main()
