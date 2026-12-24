from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os, subprocess, random
W,H=720,1280
os.makedirs("build",exist_ok=True)
serif="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
sans="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
slides=[
("A PLACE FOR YOUR MOMENTS","MAKE IT","UNFORGETTABLE"),
("ELEGANCE IN EVERY DETAIL","A GRAND","ENTRANCE"),
("WHERE EVERY DETAIL SHINES","A SETTING","TO REMEMBER"),
("CELEBRATE THE BEAUTIFUL","YOUR DAY","YOUR STORY"),
("THE CORUM BANQUET","BOOK YOUR","DATE TODAY")]
for i,(k,a,b) in enumerate(slides):
    im=Image.new("RGB",(W,H)); p=im.load()
    for y in range(H):
        for x in range(W):
            glow=max(0,1-math.sqrt(((x-360)/400)**2+((y-470)/500)**2))
            p[x,y]=(int(7+27*glow),int(10+20*glow),int(17+11*glow))
    d=ImageDraw.Draw(im,"RGBA")
    d.rectangle((32,32,W-32,H-32),outline=(197,157,91,110),width=2)
    d.arc((105,140,615,820),180,360,fill=(215,177,112,90),width=3)
    d.arc((145,180,575,780),180,360,fill=(215,177,112,45),width=2)
    cx=360
    d.line((cx,90,cx,260),fill=(224,190,130,130),width=2)
    for j in range(7):
        xx=cx+(j-3)*48; yy=300+abs(j-3)*14
        d.line((cx,250,xx,yy),fill=(224,190,130,110),width=2)
        d.ellipse((xx-10,yy,xx+10,yy+24),outline=(248,213,155,190),width=2)
    def center(txt,y,font,fill):
        box=d.textbbox((0,0),txt,font=font); d.text(((W-(box[2]-box[0]))/2,y),txt,font=font,fill=fill)
    center(k.upper(),650,ImageFont.truetype(sans,18),(211,174,108,255))
    d.line((305,692,415,692),fill=(211,174,108,220),width=2)
    center(a,745,ImageFont.truetype(serif,68 if len(a)<13 else 58),(245,233,211,255))
    center(b,835,ImageFont.truetype(sans,23),(205,192,171,255))
    center("THE CORUM BANQUET",1135,ImageFont.truetype(sans,17),(225,204,169,230))
    im.save(f"build/scene{i}.png")
clips=[]
for i in range(5):
    clip=f"build/clip{i}.mp4"
    subprocess.run(["ffmpeg","-y","-loop","1","-i",f"build/scene{i}.png","-t","4.2","-vf","zoompan=z='min(zoom+0.00045,1.045)':d=1:s=720x1280:fps=24,format=yuv420p","-an","-c:v","libx264","-preset","ultrafast","-crf","22",clip],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    clips.append(clip)
with open("build/list.txt","w") as f:
    for c in clips:f.write(f"file '{c}'\n")
subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i","build/list.txt","-c","copy","build/silent.mp4"],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
subprocess.run(["ffmpeg","-y","-f","lavfi","-i","sine=frequency=110:duration=21","-f","lavfi","-i","sine=frequency=164.81:duration=21","-filter_complex","[0:a]volume=0.045,afade=t=in:st=0:d=2,afade=t=out:st=18:d=2[a0];[1:a]volume=0.025,afade=t=in:st=0:d=3,afade=t=out:st=18:d=2[a1];[a0][a1]amix=inputs=2:duration=longest,lowpass=f=700[a]","-map","[a]","-c:a","pcm_s16le","build/score.wav"],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
os.makedirs("dist",exist_ok=True)
subprocess.run(["ffmpeg","-y","-i","build/silent.mp4","-i","build/score.wav","-shortest","-c:v","libx264","-preset","medium","-crf","21","-c:a","aac","-b:a","128k","-movflags","+faststart","dist/The-Corum-Banquet-Cinematic-Reel.mp4"],check=True)
