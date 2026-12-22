import sys, re, os, html
sys.path.insert(0,'/home/claude/904-request/blog/tools')
from blog_footer import footer_parts
R='/home/claude/904-request/'
E='<p><br></p>'; P=lambda t:f'<p>{t}</p>'
C=lambda *ts:''.join(f'<p style="text-align:center">{t}</p>' for t in ts)
Q=lambda t:f'<blockquote style="border-left:4px solid #1f1d1a;margin:18px 0;padding:10px 18px;background:#f6f5f2"><p style="text-align:center"><b>“ {t} ”</b></p></blockquote>'
HR='<hr style="border:0;border-top:1px solid #ccc;margin:26px 0">'
T=lambda n,t:f'<h3 style="text-align:center"><b>{n} {t}</b></h3>'
PH=lambda t:f'<p style="text-align:center;background:#fff3a8">[사진 넣기: {t} — 이 줄은 지우세요]</p>'
INTRO=[C('안녕하세요.','90년대생 시공팀, <b>90.4 BATH</b>입니다.')]
def make(slug,title,tags,body):
    body=body+[x.replace('<p>','<p style="text-align:center">').replace('<h3>','<h3 style="text-align:center">') for x in footer_parts(P,E)]
    body+=[E,C('인스타그램에서 시공 영상도 보실 수 있어요 👉 <a href="https://www.instagram.com/904bath/">https://www.instagram.com/904bath/</a>'),E,P(tags)]
    t=open(R+'blog/sangju/index.html').read()
    t=re.sub(r'<a href="\d{8}/blog_photos.zip"[^>]*>.*?</a>','',t,flags=re.S)
    i=t.index('<div class="how" id="photos">'); j=t.index('<div class="how" id="banners">'); t=t[:i]+t[j:]
    t=re.sub(r'<div class="how" style="background:#fff3a8.*?</div>',
      '<div class="how" style="background:#fff3a8;border-radius:8px;padding:12px 16px;color:#222"><b>정보 글 올리는 법</b><br>①제목 → <b>②-B 글만 복사</b>로 붙이기 → 노란 <b>[사진 넣기: …]</b> 줄마다 맞는 현장 사진 올리고 그 줄 지우기 → 따옴표 문장은 66 인용구 버튼 → 노란 줄(한팀장 한마디 · 장소 904BATH) 처리 → ③태그 → 발행</div>',t,count=1,flags=re.S)
    t=re.sub(r'<div class="how">네이버 블로그 글쓰기.*?</div>','',t,count=1,flags=re.S)
    t=re.sub(r'<title>.*?</title>',f'<title>{html.escape(title)}</title>',t,flags=re.S)
    t=re.sub(r'<div class="ttl" id="title">.*?</div>',lambda m:f'<div class="ttl" id="title">{html.escape(title)}</div>',t,count=1,flags=re.S)
    a=t.index('<div id="post">'); b=t.index('<div id="tags"',a)
    t=t[:a]+'<div id="post">'+''.join(body)+'</div>\n'+t[b:]
    t=re.sub(r'<div id="tags" style="display:none">.*?</div>',lambda m:f'<div id="tags" style="display:none">{html.escape(tags)}</div>',t,count=1,flags=re.S)
    t=re.sub(r'var PV="\d+"','var PV="info"',t)
    t=re.sub(r'<a href="https://904bath.github.io/904-media/[^"]*"[^>]*>.*?</a>','',t,count=1,flags=re.S)
    page=t.replace('상주 현장','정보 글')
    os.makedirs(R+f'blog/{slug}',exist_ok=True)
    open(R+f'blog/{slug}/index.html','w').write(page); open(R+f'blog/{slug}/version.json','w').write('{"v": "info"}')
    return slug
