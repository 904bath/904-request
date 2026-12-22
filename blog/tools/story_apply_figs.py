"""904 이야기 1~6편에 설명 그림(story_figs.py 결과) 넣기 + 꼬리말 정리 (2026-12-22).
실행: python3 story_apply_figs.py <그림 폴더>   (OLD 버전 페이지에 한 번만 적용)"""
import re,sys,os,zipfile
from PIL import Image
FIG=sys.argv[1]; OLD,V='12211210','12221300'
RB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
# 편: (빼는 사진, [(그림 또는 옮길 사진 번호, 이 글자가 든 문단 뒤에)])
PLAN={1:([],[('1-A','거기서 셋이 만났어요')]),
 2:(['02'],[('2-A','도대체 몇 개일까요'),('2-B','계산이 그렇게 돼요')]),
 3:(['02','03'],[('3-A','제대로 나와요'),('@02','그렇게 일하는 구조예요'),('3-B','욕실이 그만큼 좁아져요'),('3-C','그래서 서로 미루게 돼요'),('3-D','누구한테 물어봐야 할지')]),
 4:(['02'],[('4-A','모르는 건 배워서 직접 하자'),('4-B','한 사람 하루 인건비가 그냥')]),
 5:(['03'],[('5-A','콘센트를 연결했어요'),('@03','준비를 마치면 9시예요'),('5-B','금액을 하나하나 맞춰')]),
 6:([],[('6-A','하나쯤은 생길 수 있지')])}
ALT={'1-A':'세 팀장이 904로 모이기까지','2-A':'욕실 공사 구간마다 붙는 마진','2-B':'욕실 300만 원 계약 구조 예시','3-A':'욕실 공사에 들어오는 여섯 팀','3-B':'모서리 철거가 덜 되면 욕실이 좁아지는 이유','3-C':'욕실 누수 책임이 나뉘는 방수층 구조','3-D':'공정 사이에서 도는 책임','4-A':'타일팀이 욕실 전체를 맡는 구조','4-B':'기다리는 2시간이 하루 인건비','5-A':'콘센트장은 타일 전에 정해야 하는 이유','5-B':'904 팀장들의 하루','6-A':'904가 바꾸고 싶은 말'}
def footer(s):
    s,a=re.subn(r'<p style="text-align:center">👉 <a href="https://904bath\.com/[^"]*">904bath\.com</a></p>','',s)
    s,b=re.subn(r'(href="https://www\.instagram\.com/904bath/">)@904bath<',r'\1https://www.instagram.com/904bath/<',s)
    s,c=re.subn(r' · 인스타그램 @904bath','',s)
    return s,(a,b,c)
def cell(i): return (f'<a href="{V}/{i:02d}.jpg" target="_blank" style="position:relative;display:block"><img src="{V}/{i:02d}.jpg" loading="lazy" style="width:100%;display:block;border-radius:6px"><span style="position:absolute;left:4px;top:4px;background:#111;color:#fff;font-size:12px;padding:1px 6px;border-radius:4px">{i:02d}</span></a>')
if __name__=='__main__':
    for no,(rm,ins) in PLAN.items():
        f=RB+f'story-{no}/index.html'; s=open(f,encoding='utf8').read(); k=s.index('id="post"'); head,post=s[:k],s[k:]
        U=f'https://904bath.github.io/904-request/blog/story-{no}/'
        im=lambda src,alt:f'<p style="text-align:center"><img src="{src}" alt="{alt}" style="max-width:100%"></p>'
        for r in rm:
            post,c=re.subn(r'<p style="text-align:center"><img src="'+re.escape(f'{U}{OLD}/{r}.jpg')+r'"[^>]*></p>(<p><br></p>)?','',post); assert c==1,(no,r,c)
        for x,key in ins:
            assert post.count(key)==1,(no,key,post.count(key))
            e=post.index('</p>',post.index(key))+4
            src=f'{U}{OLD}/{x[1:]}.jpg' if x[0]=='@' else 'FIG:'+x
            post=post[:e]+'<p><br></p>'+im(src,ALT.get(x,f'904 이야기 {no}편'))+('' if post[e:].startswith('<p><br></p>') else '<p><br></p>')+post[e:]
        D=RB+f'story-{no}/{V}/'; os.makedirs(D,exist_ok=True); srcs=[]
        def sub(m):
            srcs.append(m.group(1)); return f'<img src="{U}{V}/{len(srcs):02d}.jpg"'
        post=re.sub(r'<img src="((?:FIG:|'+re.escape(U+OLD)+r'/)[^"]+)"',sub,post)
        with zipfile.ZipFile(D+'blog_photos.zip','w') as z:
            for i,x in enumerate(srcs,1):
                p=f'{FIG}/{x[4:]}.png' if x[:4]=='FIG:' else RB+f'story-{no}/{OLD}/'+x[-6:]
                if x[:4]=='FIG:': Image.open(p).convert('RGB').save(f'{D}{i:02d}.jpg',quality=94,subsampling=0)
                else: open(f'{D}{i:02d}.jpg','wb').write(open(p,'rb').read())
                z.write(f'{D}{i:02d}.jpg',f'{i:02d}.jpg')
        a=head.index('gap:6px;margin-top:8px">',head.index('id="photos"'))+len('gap:6px;margin-top:8px">'); b=head.index('</div>',a)
        head=head[:a]+''.join(cell(i) for i in range(1,len(srcs)+1))+head[b:]
        s,c=footer(head+post); s=s.replace(OLD,V); open(f,'w',encoding='utf8').write(s)
        open(RB+f'story-{no}/version.json','w').write('{"v": "%s"}'%V); print(no,srcs and [x[-6:] for x in srcs],c)
    for no in range(6):
        f=RB+f'anshim-{no}/index.html'; s,c=footer(open(f,encoding='utf8').read()); open(f,'w',encoding='utf8').write(s); print('anshim',no,c)
