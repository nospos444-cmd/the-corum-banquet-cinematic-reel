#!/usr/bin/env python3
"""Render a 9:16 Corum Banquet reel from supplied venue photos/videos using FFmpeg.
Place licensed venue media in assets/ and run: python render.py"""
from pathlib import Path
import subprocess, sys
ROOT=Path(__file__).parent
ASSETS=ROOT/'assets'; OUT=ROOT/'output'/'the-corum-banquet-reel.mp4'
files=[p for p in sorted(ASSETS.iterdir()) if p.suffix.lower() in {'.jpg','.jpeg','.png','.webp','.mp4','.mov','.m4v'}]
if not files:
    sys.exit('No venue media found. Add photos/videos to assets/ and rerun.')
OUT.parent.mkdir(exist_ok=True)
clips=[]
for i,p in enumerate(files):
    tmp=OUT.parent/f'clip_{i:02d}.mp4'
    if p.suffix.lower() in {'.mp4','.mov','.m4v'}:
        vf="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,eq=contrast=1.08:saturation=0.82:brightness=-0.025,format=yuv420p"
        cmd=['ffmpeg','-y','-i',str(p),'-t','4.5','-vf',vf,'-an','-r','30','-c:v','libx264','-preset','veryfast','-crf','19',str(tmp)]
    else:
        vf="scale=1188:2112:force_original_aspect_ratio=increase,crop=1080:1920,zoompan=z='min(zoom+0.0007,1.055)':d=135:s=1080x1920:fps=30,eq=contrast=1.08:saturation=0.82:brightness=-0.025,format=yuv420p"
        cmd=['ffmpeg','-y','-loop','1','-i',str(p),'-vf',vf,'-t','4.5','-an','-r','30','-c:v','libx264','-preset','veryfast','-crf','19',str(tmp)]
    subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    clips.append(tmp)
concat=OUT.parent/'concat.txt'
concat.write_text(''.join(f"file '{p.name}'\n" for p in clips))
subprocess.run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(concat),'-c','copy',str(OUT)],check=True)
final=OUT.parent/'final.mp4'
font='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
if not Path(font).exists(): font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
vf=f"drawbox=x=0:y=0:w=iw:h=ih:color=black@0.18:t=fill,drawtext=fontfile={font}:text='THE CORUM BANQUET':fontcolor=0xE8D6B0:fontsize=58:x=(w-text_w)/2:y=h*0.78:shadowcolor=black@0.8:shadowx=2:shadowy=2,drawtext=fontfile={font}:text='WHERE MOMENTS BECOME MEMORIES':fontcolor=white:fontsize=27:x=(w-text_w)/2:y=h*0.825"
subprocess.run(['ffmpeg','-y','-i',str(OUT),'-vf',vf,'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-an',str(final)],check=True)
final.replace(OUT)
print(f'Rendered: {OUT}')
