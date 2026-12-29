# Cuts the 3.6 s loops for the cards from the gameplay films, without the English captions: python3 _more/clips.py [game ...]
import subprocess,io,os
from PIL import Image,ImageDraw
V='assets/video/'; M='_more/src/'; O='more/'
# game: (film, start second, crop x,y,w,h)
C={'arrowpop':(4,0,290,540),'dreamcart':(7.2,30,215,480),'trickypranks':(9,0,500,540),'frontlinedefense':(8,0,340,540),'forgebots':(6,0,340,540),'sleighsweep':(4,90,240,360),'koidrift':(3,0,370,540),'oddcouple':(2,0,320,540),'ghostline':(14.6,0,330,540),'traplane':(14,0,480,540),'nightmarketrush':(12.5,40,430,460),'orbitdrop':(2,0,250,540),'twinkletangle':(9,0,340,540),'mahjongdoctor':(9,57,632,426),
'lioncityhustle':(6,0,300,540),'mysterygarage':(5,60,310,420),'vaultspin':(.6,60,290,420),'stitchhoop':(5,0,300,540),'colorcity':(5,0,300,540),'colorsofsingapore':(5,0,300,540),'reefcensus':(1.5,0,300,540),'clamdive':(5,0,135,540),'raingarden':(5,80,290,380),'goingviral':(5,60,290,420),'singaporebus':(8,150,0,493),
'digsweethome':(6,0,0,1440),'metroroll':(9,0,500,886)}
import sys
only=sys.argv[1:]
for g,(t,x,y,w) in C.items():
    if only and g not in only: continue
    f=(M if g in('digsweethome','metroroll') else V)+g+'.mp4'; h=round(w*3/4/2)*2
    subprocess.check_call(['ffmpeg','-v','error','-y','-ss',str(t),'-t','3.6','-i',f,'-vf',f'crop={w}:{h}:{x}:{y},scale=320:240:flags=lanczos,fps=8','-c:v','libwebp_anim','-loop','0','-q:v','52','-compression_level','6','-an',O+g+'-play.webp'])
fs=sorted(C); S=Image.new('RGB',(1600,250*((len(fs)+3)//4)),'black'); d=ImageDraw.Draw(S)
for i,g in enumerate(fs):
    im=Image.open(O+g+'-play.webp')
    for k,n in enumerate((2,im.n_frames-3)):
        im.seek(n); S.paste(im.convert('RGB').resize((196,147)),((i%4)*400+k*198,(i//4)*250+16))
    d.text(((i%4)*400,(i//4)*250),f"{g} {os.path.getsize(O+g+'-play.webp')//1024}KB",fill='yellow')
S.crop((0,0,1600,250*((len(fs)+3)//4))).save('/tmp/clips.png')
