"""904 이야기 사진을 가로로 잘라 높이 줄이기 (2026-12-22). 그림·카드 이미지는 그대로."""
import os,re,zipfile,glob
from PIL import Image
OLD,V='12221300','12221310'
RB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
CROP={(1,1):(.18,.825),(1,3):(.17,.79),(2,1):(.18,.7425),(3,1):(.3,.8625),(3,3):(.25,.8125),(4,1):(.15,.7125),(5,1):(.42,.9825),(5,3):(.42,.9825),(5,4):(.37,.985),(6,1):(.18,.80)}
for n in range(1,7):
    a=RB+f'story-{n}/{OLD}/'; b=RB+f'story-{n}/{V}/'; os.makedirs(b,exist_ok=True)
    with zipfile.ZipFile(b+'blog_photos.zip','w') as z:
        for p in sorted(glob.glob(a+'*.jpg')):
            k=os.path.basename(p); c=CROP.get((n,int(k[:2])))
            if c:
                im=Image.open(p); im.crop((0,round(im.height*c[0]),im.width,round(im.height*c[1]))).save(b+k,quality=92)
            else: open(b+k,'wb').write(open(p,'rb').read())
            z.write(b+k,k)
    f=RB+f'story-{n}/index.html'; s=open(f,encoding='utf8').read().replace(OLD,V)
    s=re.sub(r'(<img src="[^"]*/'+V+r'/\d\d\.jpg" alt="[^"]*" style=")max-width:100%"',r'\1width:520px;max-width:100%"',s)
    open(f,'w',encoding='utf8').write(s); open(RB+f'story-{n}/version.json','w').write('{"v": "%s"}'%V)
