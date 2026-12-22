import asyncio
from playwright.async_api import async_playwright
F='file:///home/claude/904-request/blog/assets/fonts/Pretendard-'
CSS='''
@font-face{font-family:P;font-weight:500;src:url(%sMedium.otf)}@font-face{font-family:P;font-weight:600;src:url(%sSemiBold.otf)}
@font-face{font-family:P;font-weight:700;src:url(%sBold.otf)}@font-face{font-family:P;font-weight:800;src:url(%sExtraBold.otf)}
*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;background:#f4f1ea;font-family:P;font-weight:500;color:#111;letter-spacing:-.025em;word-break:keep-all}
#c{width:1080px;padding:72px 64px 56px}
h1{font-size:68px;font-weight:800;line-height:1.24;letter-spacing:-.045em;margin-bottom:56px}
h1 u{text-decoration:none;box-shadow:0 9px 0 #3CFF8C}
.f{display:flex;justify-content:space-between;align-items:flex-end;margin-top:52px;font-size:34px;color:#55514a;line-height:1.45}
.f b{font-size:28px;letter-spacing:.16em;color:#111;white-space:nowrap;margin-left:30px}
.k{background:#111;color:#fff}.g{background:#3CFF8C}.w{background:#fff;border:3px solid #111}.m{color:#6b665d}
b{font-weight:800}svg{display:block;overflow:visible}svg text{font-family:P;letter-spacing:-.025em}
'''%(F,F,F,F)
D={}
def fig(n,h,body,foot=''): D[n]=f'<h1>{h}</h1>{body}<div class="f"><span>{foot}</span><b>90.4 BATH</b></div>'
T=lambda x,y,s,z=38,w=600,a='middle',c='#111':f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{w}" text-anchor="{a}" fill="{c}">{s}</text>'
R=lambda x,y,w,h,f='#fff',s='#111',r=14,sw=3,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" {e}/>'
P=lambda d,c='#111',w=5,e='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
DEF='<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#111"/></marker><pattern id="h" width="16" height="16" patternTransform="rotate(45)" patternUnits="userSpaceOnUse"><rect width="16" height="16" fill="#e4ded1"/><rect width="5" height="16" fill="#b8b0a0"/></pattern></defs>'
svg=lambda h,b:f'<svg width="952" height="{h}" viewBox="0 0 952 {h}">{DEF}{b}</svg>'
AR='marker-end="url(#a)"'

# 1 만남
b=''
for x,n,t in[(0,'오팀장',['호주에서 타일','→ 타일팀 초월(楚越)']),(326,'김팀장',['호주에서 타일','→ 타일팀 TILO']),(652,'한팀장',['전기 일 5년','→ 타일 시작'])]:
    b+=R(x,0,300,250)+T(x+150,80,n,50,800)+T(x+150,150,t[0],34,500)+T(x+150,200,t[1],34,500)
    b+=P(f'M{x+150} 250 C{x+150} 330 476 300 476 385',e=AR)
b+=R(176,400,600,140,'#fff')+T(476,460,'같은 타일 연합팀에서 만남',42,800)+T(476,510,'푸념만 하던 날들',34,500,c='#6b665d')
b+=P('M476 540V610',e=AR)+R(176,625,600,150,'#111')+T(476,722,'904',84,800,c='#3CFF8C')
fig('1-A','각자 다른 길에서<br><u>한 팀이 되기까지</u>',svg(778,b),'로고의 WITH TILO X 楚越 = 두 팀의 이름')

# 2-A 마진 횟수
rows=[('인테리어 업체','상담 · 광고 · 일정 · 하자 책임'),('철거팀장',''),('설비팀장',''),('방수팀장',''),('타일팀장','팀원 일당 · 하자 책임'),('도기팀장','')]
h=''
for i,(a,s) in enumerate(rows):
    h+=f'<div style="display:flex;align-items:center;height:108px;border-top:3px solid #111"><div style="flex:1;font-size:46px;font-weight:700">{a}<span style="font-size:32px;font-weight:500;color:#6b665d;margin-left:22px">{s}</span></div><div class="g" style="font-size:36px;font-weight:800;padding:12px 26px;border-radius:10px">+ 마진</div></div>'
fig('2-A','욕실 하나에<br><u>마진은 몇 번</u> 붙을까요?',f'<div style="border-bottom:3px solid #111">{h}</div>','한 곳 한 곳은 당연한 마진이에요.<br>문제는 붙는 횟수예요.')

# 2-B 300만원
def bar(y,parts,lab):
    o=T(0,y-22,lab,38,700,'start');x=0
    for w,f,t,c in parts:
        o+=R(x,y,w,130,f,'#111',0)
        if t:o+=T(x+w/2,y+79,t,38 if w>200 else 34,800,c=c)
        x+=w
    return o
A=2;H='url(#h)'
b=bar(50,[(948,'#fff','300만 원','#111')],'고객님이 낸 금액')
b+=bar(280,[(230,H,'업체 몫','#111'),(718,'#fff','남은 금액','#111')],'업체를 거치면')
b+=bar(510,[(230,H,'업체 몫','#111'),(230,H,'팀장 몫','#111'),(488,'#3CFF8C','실제 시공에 쓰이는 돈','#111')],'팀장을 한 번 더 거치면')
b+=P('M460 660V720M948 660V720M460 690H948',w=4)+T(948,770,'자재도 사람도 이 안에서 맞춰야 해요',36,700,'end')
fig('2-B','300만 원에 계약하면<br><u>시공에는 얼마가</u> 남을까요?',svg(790,b),'칸 크기는 이해를 돕기 위한 예시예요.<br>실제 비율은 현장마다 달라요.')

# 3-A 여섯 팀
g=[('철거팀','뜯고 나가요'),('설비팀','배관 잡고 나가요'),('방수팀','방수하고 나가요'),('타일팀','붙이고 나가요'),('도기팀','달고 나가요'),('전기팀','연결하고 나가요')]
h=''.join(f'<div class="w" style="border-radius:14px;padding:34px 20px;text-align:center"><div style="font-size:50px;font-weight:800">{a}</div><div class="m" style="font-size:35px;margin-top:10px">{s}</div></div>' for a,s in g)
h=f'<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px">{h}</div><div class="k" style="border-radius:14px;margin-top:34px;padding:34px;text-align:center;font-size:44px;font-weight:700">팀과 팀 <span style="color:#3CFF8C">사이</span>는 누가 챙길까요?</div>'
fig('3-A','작은 욕실 하나에<br><u>여섯 팀</u>이 들어와요',h,'각자 자기 일만 하고 나가는 구조')

# 3-B 아래쪽 모서리 (입체 단면, 2026-12-22 한팀장 지적으로 다시 그림: 잔재는 벽 아래쪽이 두껍고 위로 갈수록 얇음)
def room3(ox,oy,off,left):
    W,HH,th=452,520,34
    def p(x,y,z):
        k=1-.40*z; return (ox+W/2+(x-W/2)*k, oy+HH*.42+(y-HH*.42)*k)
    def pg(pts,f,s='#111',sw=3,e=''): return '<polygon points="'+' '.join('%.1f,%.1f'%p(*q) for q in pts)+f'" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linejoin="round" {e}/>'
    ln=lambda a,b,c='#9bcfae',w=2:'<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"/>'%(*p(*a),*p(*b),c,w)
    L,Rr,B=th,W-th,HH-th; zc=.34
    o=pg([(L,0,1),(Rr,0,1),(Rr,B,1),(L,B,1)],'#eee9de')
    o+=pg([(L,B,0),(Rr,B,0),(Rr,B,1),(L,B,1)],'#d9d3c6')
    for side in(0,1):
        m=(lambda x:x) if side==0 else (lambda x:W-x)
        o+=pg([(m(L),0,0),(m(L),0,1),(m(L),B,1),(m(L),B,0)],'#cfc7b6')
        t=off
        if left:
            top=B-300; tip=L+off-4
        # 새 타일: 앞쪽을 잘라 속이 보이게
        if left:
            o+=pg([(m(L),0,zc),(m(L+t),0,zc),(m(L+t),B,zc),(m(L),B,zc)],'#fff','#111',2)
            o+=pg([(m(L),top,zc),(m(tip),B,zc),(m(L),B,zc)],'#111')
        x=L+t+10
        o+=pg([(m(x),0,zc),(m(x),0,1),(m(x),B,1),(m(x),B,zc)],'#dffbea','#19b45c',3)
        for q in(1,2,3): o+=ln((m(x),B*q/4,zc),(m(x),B*q/4,1),'#19b45c')
        for z in(.56,.78): o+=ln((m(x),0,z),(m(x),B,z),'#19b45c')
        o+=pg([(m(L+t),0,zc),(m(x),0,zc),(m(x),B,zc),(m(L+t),B,zc)],'#19b45c','#19b45c',2)
        if left:  # 앞쪽 덜 뜯긴 부분 (비스듬한 면 + 잘린 면)
            o+=pg([(m(L),top,0),(m(L),top,zc),(m(tip),B,zc),(m(tip),B,0)],'#8d8474')
            o+=pg([(m(L),top,0),(m(tip),B,0),(m(L),B,0)],'#111')
        o+=pg([(m(0),0,0),(m(L),0,0),(m(L),B,0),(m(0),B,0)],'url(#h)')
    o+=pg([(0,B,0),(W,B,0),(W,HH,0),(0,HH,0)],'url(#h)')
    x=L+off+14; (x1,y1),(x2,_)=p(x,B*.52,zc),p(W-x,B*.52,zc)
    o+=f'<path d="M{x1+6} {y1}H{x2-6}" stroke="#111" stroke-width="5" marker-start="url(#a)" marker-end="url(#a)"/>'
    lab='좁아져요' if left else '원래 넓이'
    o+=R((x1+x2)/2-82,y1-76,164,56,'#111','none',10,0)+T((x1+x2)/2,y1-37,lab,36,800,c='#fff')
    return o
b=T(226,34,'아래까지 철거하면',38,800)+T(726,34,'아래쪽이 남으면',38,800)+room3(0,64,0,0)+room3(500,64,52,1)
LG=lambda x,y,f,t:f'<rect x="{x}" y="{y}" width="44" height="30" fill="{f}" stroke="#111" stroke-width="2"/>'+T(x+58,y+27,t,34,500,'start')
b+=LG(0,616,'url(#h)','기존 벽 · 바닥')+LG(500,616,'#111','덜 뜯긴 부분')+LG(0,668,'#19b45c','새로 붙인 타일')+LG(500,668,'#fff','수직 맞추려고 띄운 공간')
fig('3-B','벽 아래쪽이 덜 뜯기면<br><u>욕실이 좁아져요</u>',svg(704,b),'튀어나온 아래에 맞춰 벽 전체를 띄워야 수직이 맞아요.<br>이해하기 쉽게 크게 그렸어요.')

# 3-C 방수층
b=''
L=[('타일','타일팀','#fff',114),('도막 방수','또 다른 곳','#8fc9ee',114),('액방','철거팀','#cfd6da',114),('바닥 콘크리트','','url(#h)',120)]
y=90
for n,w,f,hh in L:
    b+=R(0,y,560,hh,f,'#111',0)
    b+=(T(280,y+hh/2+14,n,42,800) if w else R(130,y+30,300,60,'#f4f1ea','none',8,0)+T(280,y+74,n,40,800))
    if w:
        b+=P(f'M572 {y+hh/2}H620',w=4)+T(640,y+hh/2-2,w,40,800,'start')+T(640,y+hh/2+36,'“저희는 아닌데요”',32,500,'start','#6b665d')
    y+=hh
b+=P('M500 20 C480 120 520 190 500 290 C480 380 515 420 500 580','#1677c8',9,'stroke-dasharray="4 22"')
b+=f'<path d="M500 600c-26 34-34 48-34 64a34 34 0 0 0 68 0c0-16-8-30-34-64z" fill="#1677c8"/>'+T(440,672,'아랫집',38,800,'end')
fig('3-C','물이 새면<br><u>누구 잘못</u>일까요?',svg(715,b),'층마다 시공한 팀이 다르면<br>어디서 샜는지 아무도 몰라요.')

# 3-D 떠넘기기
b=R(296,250,360,170,'#111')+T(476,326,'고객님',56,800,c='#fff')+T(476,382,'누구한테 물어보죠?',34,500,c='#fff')
for x,y,w,n,l in[(236,0,480,'도기팀','“수전이 흔들리네요”'),(500,520,452,'타일팀','“설비팀한테 말씀하셔야죠”'),(0,520,452,'설비팀','“타일 붙이기 전에 말했어야죠”')]:
    b+=R(x,y,w,150)+T(x+w/2,y+62,n,46,800)+T(x+w/2,y+115,l,33,500)
b+=P('M716 80C850 110 850 350 780 505',e=AR)+P('M726 676C690 756 262 756 228 686',e=AR)+P('M170 505C100 350 100 110 224 80',e=AR)
fig('3-D','수전이 흔들려요.<br><u>책임은 돌고 돌아요</u>',svg(745,b),'공정이 나뉘면 책임도 나뉘어요.')

# 4-A 구조
def row(y,cells):
    o=''
    for i,(n,f,c) in enumerate(cells):
        x=i*244;o+=R(x,y,220,130,f,'#111',12)+T(x+110,y+80,n,44,800,c=c)
        if i<3:o+=P(f'M{x+223} {y+65}H{x+241}',w=5)
    return o
W='#111'
b=T(0,40,'예전에는 타일만 맡았을 때',40,700,'start')+row(70,[('철거','#fff',W),('방수','#fff',W),('타일','#3CFF8C',W),('도기','#fff',W)])
b+=T(110,245,'다른 팀',34,500,c='#6b665d')+T(354,245,'다른 팀',34,500,c='#6b665d')+T(598,245,'우리',34,800)+T(842,245,'다른 팀',34,500,c='#6b665d')
b+=T(0,370,'지금은 욕실 하나를 통째로',40,700,'start')+row(400,[(n,'#3CFF8C',W) for n in('철거','방수','타일','도기')])
for i,(p,q) in enumerate([('범위를','직접 정하고'),('범위를','직접 정하고'),('직접','붙이고'),('직접','달아요')]):b+=T(i*244+110,575,p,34,500)+T(i*244+110,617,q,34,500)
b+=P('M4 650V675H948V650',w=4)+T(476,730,'904가 처음부터 끝까지 책임',42,800)
fig('4-A','타일만 하던 팀이<br><u>욕실 전체를</u> 맡기로 했어요',svg(745,b),'타일은 중간 공정이자 마감 공정이니까요.')

# 4-B 2시간
h=''.join('<div style="display:flex;align-items:center;gap:20px;margin-bottom:18px"><div style="width:150px;font-size:38px;font-weight:700">%d번째</div>%s</div>'%(i+1,'<div class="w" style="flex:1;height:78px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:600">1시간</div>'*2) for i in range(5))
h+='<div class="k" style="border-radius:14px;margin-top:40px;padding:36px;text-align:center"><div style="font-size:42px;font-weight:600">5명 × 2시간 = <b style="color:#3CFF8C">10시간</b></div><div style="font-size:50px;font-weight:800;margin-top:12px">한 사람 하루 인건비가 사라져요</div></div>'
fig('4-B','5명이 아침에<br><u>2시간씩 기다리면</u>',h,'이런 시간이 줄어야<br>고객님 금액도 줄어들 수 있어요.')

# 5-A 콘센트장
def flow(items,red):
    return ''.join(f'<div class="{"k" if red else "g"}" style="border-radius:12px;padding:24px 10px;text-align:center;font-size:36px;font-weight:700;line-height:1.3;flex:1;display:flex;align-items:center;justify-content:center">{t}</div>'+('<div style="font-size:36px;font-weight:800;align-self:center">→</div>' if i<len(items)-1 else '') for i,t in enumerate(items))
S='<div style="font-size:42px;font-weight:800;margin-bottom:20px">%s</div><div style="display:flex;gap:12px;margin-bottom:56px">%s</div>'
h=S%('타일 붙이기 전에 정하면',flow(['전기선<br>빼 두기','타일<br>붙이기','장 달기'],0))+S%('타일 다 붙인 뒤에 바꾸면',flow(['타일<br>뜯기','천장에서<br>선 내리기','장 다시<br>달기','콘센트<br>연결'],1))
h+='<div class="w" style="border-radius:14px;padding:34px 38px"><div style="font-size:36px" class="m">그래서 첫 공정 전에 확정해요</div><div style="font-size:50px;font-weight:800;margin-top:10px">장 · 콘센트 · 조명 위치</div></div>'
fig('5-A','콘센트 달린 장은<br><u>타일보다 먼저</u> 정해야 해요',h,'저희도 겪고 나서 배웠어요.')

# 5-B 하루
h=''
for t,s,k in[('오전 6:30','일어나요',0),('7:30','현장 도착, 연장 올리고 준비',0),('9:00','작업 시작',1),('점심','밥도 현장에서',0),('저녁 8~9시','집에 와요',0),('밤','블로그 · 인스타 만들기',0),('주말','3D 견적 금액 맞추기',0)]:
    h+=f'<div style="display:flex;align-items:center;height:104px;border-top:3px solid #111"><div style="width:310px;font-size:46px;font-weight:800">{t}</div><div style="font-size:42px;font-weight:600"><span style="{"background:#3CFF8C;padding:8px 18px;border-radius:8px" if k else ""}">{s}</span></div></div>'
fig('5-B','904 팀장들의<br><u>솔직한 하루</u>',f'<div style="border-bottom:3px solid #111">{h}</div>','그래도 즐겁게 하고 있어요.')

# 6-A
h=''
for a,c in[('“노가다잖아”','젊은 사람들이<br>들어오고 싶은 일'),('“다 사기꾼이야”','“여기는<br>믿을 만하다”는 곳'),('“부르는 게 값이야”','기준이<br>있는 곳')]:
    h+=f'<div style="display:flex;align-items:stretch;margin-bottom:26px"><div class="w" style="width:410px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:42px;font-weight:600;color:#6b665d">{a}</div><div style="width:92px;display:flex;align-items:center;justify-content:center;font-size:48px;font-weight:800">→</div><div class="g" style="flex:1;border-radius:14px;padding:42px 20px;text-align:center;font-size:46px;font-weight:800;line-height:1.3">{c}</div></div>'
fig('6-A','지금 듣는 말을<br><u>이렇게 바꾸고</u> 싶어요',h,'정식으로 이름을 건 욕실 시공 브랜드')

async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await br.new_page(viewport={'width':1080,'height':1400})
        for n,x in D.items():
            open('t.html','w').write(f'<meta charset=utf8><style>{CSS}</style><div id=c>{x}</div>')
            await pg.goto('file:///home/claude/fig/t.html');await pg.evaluate('document.fonts.ready')
            await pg.locator('#c').screenshot(path=f'{n}.png')
        await br.close()
asyncio.run(main())
from PIL import Image,ImageOps
ns=list(D)
for k in range(2):
    s=Image.new('RGB',(3*620,2*760),'#888')
    for i,n in enumerate(ns[k*6:k*6+6]): s.paste(ImageOps.contain(Image.open(n+'.png').convert('RGB'),(610,750)),((i%3)*620,(i//3)*760))
    s.save(f'sheet{k}.png')
print([(n,Image.open(n+'.png').size) for n in ns])
