"""Decode the delivered frames, export numbered review sheets and flag changes to inspect.
Example: python3 review.py out/proof.mp4 --range 300 380 --crop 800 80 700 730
Crop in 1600 x 900 landscape or 900 x 1600 portrait design coordinates. End frame is exclusive.
"""
import argparse, csv, json, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

def stream(path,vf,w,h):
    cmd=['ffmpeg','-v','error','-i',str(path),'-an','-vf',vf,'-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','pipe:1']
    with subprocess.Popen(cmd,stdout=subprocess.PIPE) as p:
        try:
            while True:
                buf=p.stdout.read(w*h*3)
                if not buf:break
                if len(buf)!=w*h*3:raise RuntimeError('Incomplete decoded frame')
                yield np.frombuffer(buf,dtype=np.uint8).reshape(h,w,3)
        finally:p.stdout.close()
        if p.wait():raise RuntimeError('Could not decode video')
def metadata(path):
    q=subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)])
    tracks=json.loads(q)['streams']
    return [next((x for x in tracks if x['codec_type']==k),None) for k in ('video','audio')]
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('movie',type=Path)
    ap.add_argument('--range',dest='interval',type=int,nargs=2,metavar=('START','END'))
    ap.add_argument('--crop',type=int,nargs=4,metavar=('X','Y','W','H'))
    ap.add_argument('--dest',type=Path)
    ap.add_argument('--compare',type=Path,help='Earlier cut with identical timing')
    ap.add_argument('--tile',type=int,default=232)
    ap.add_argument('--silent',action='store_true',help='Expect a silent study with no audio track or digital silence')
    args=ap.parse_args()
    v,a=metadata(args.movie)
    if not v:ap.error('Expected a video track')
    if not a and not args.silent:ap.error('Expected sound. Use --silent only for an intentionally silent study.')
    fps=float(v['avg_frame_rate'].split('/')[0])/float(v['avg_frame_rate'].split('/')[1])
    total=int(v['nb_frames'])
    start,end=args.interval or (0,total)
    if not 0<=start<end<=total:ap.error('Invalid frame range')
    if a and abs(float(a['duration'])-total/fps)>1/fps:ap.error('Sound and picture differ by more than one frame')
    if args.compare:
        b,_=metadata(args.compare)
        if (b['width']*v['height']!=b['height']*v['width'] or int(b['nb_frames'])!=total or b['avg_frame_rate']!=v['avg_frame_rate']):
            ap.error('Compare matched frames only. Align timing and format first.')
    dw,dh=(900,1600) if v['height']>v['width'] else (1600,900)
    if v['height']*dw!=v['width']*dh:ap.error('Review a 16:9 or 9:16 master.')
    x,y,w,h=args.crop or (0,0,dw,dh)
    if x<0 or y<0 or w<1 or h<1 or x+w>dw or y+h>dh or not 80<=args.tile<=1024:
        ap.error('Crop must fit the design space and tile must be 80 to 1024 pixels')
    target=args.dest or args.movie.parent/'review'/args.movie.stem
    target.mkdir(exist_ok=True,parents=True)
    tw=args.tile
    th=round(tw*h/w)
    if th<8 or th>1600:ap.error('Please use a less extreme crop aspect ratio')
    cols=max(1,min(6,1450//tw))
    rows=max(1,min(6,1080//(th+19)))
    size=cols*rows
    vf=f'trim=start_frame={start}:end_frame={end},crop=iw*{w}/{dw}:ih*{h}/{dh}:iw*{x}/{dw}:ih*{y}/{dh},scale={tw}:{th}:flags=area'
    ref=stream(args.compare,vf,tw,th) if args.compare else None
    table=[];prev=None
    for offset,img in enumerate(stream(args.movie,vf,tw,th)):
        n=start+offset
        slot=offset%size
        if not slot:
            grid=Image.new('RGB',(cols*tw,rows*(th+19)),'#1b2530')
            draw=ImageDraw.Draw(grid)
        left=slot%cols*tw;top=slot//cols*(th+19)
        grid.paste(Image.fromarray(img),(left,top))
        draw.text((left+3,top+th+2),f'{n:04d}   {n/fps:.3f}s',fill='#fff8ea')
        f=img.astype(np.float32)
        diff=float(np.abs(f-prev).mean()) if prev is not None else 0.
        delta=float(np.abs(f-next(ref)).mean()) if ref is not None else None
        table.append((n,round(diff,4),round(float(f.std()),3),round(delta,4) if ref else ''))
        prev=f
        if slot==size-1 or n+1==end:
            grid.save(target/f'{n-slot:04d}-{n:04d}.jpg',quality=92,subsampling=0)
    if len(table)!=end-start:raise SystemExit('Decoded frame count disagrees with the container')
    if ref and next(ref,None) is not None:raise SystemExit('Reference length differs')
    with (target/'frames.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['frame','change_from_previous','contrast','change_from_reference'])
        writer.writerows(table)
    peak=0.
    if a:
        samples=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(args.movie),'-vn','-ac','2',
            '-ar','48000','-f','f32le','pipe:1']),dtype='<f4')
        if not samples.size:raise SystemExit('Empty audio stream')
        peak=float(np.max(np.abs(samples)))
        if not np.isfinite(peak):raise SystemExit('Invalid audio')
        if args.silent and peak>=.0001:raise SystemExit('Expected silent rehearsal, found audible sound')
        if not args.silent and peak<.0001:raise SystemExit('Invalid or silent audio')
    report={'inspected':[start,end-1],'frames':len(table),'total':total,'fps':fps,
       'screen':[v['width'],v['height']],'peak_dBFS':round(20*np.log10(peak),2) if peak else None,
       'audio':'none' if not a else 'silent' if args.silent else 'present',
       'near_blank':[k for k,d,c,r in table if c<2],
       'largest_changes':sorted([(k,d) for k,d,c,r in table],key=lambda q:-q[1])[:9]}
    if ref:report['largest_revision_differences']=sorted([(k,r) for k,d,c,r in table],key=lambda q:-q[1])[:9]
    print(json.dumps(report))
    (target/'report.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()
