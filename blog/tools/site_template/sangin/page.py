import sys, re, html, json
sys.path.insert(0, '/home/claude/sangin')
from lib import V
MR = '/home/claude/904-media/'
LINKS = '''📝 시공 과정 블로그 https://blog.naver.com/904bath
🛁 우리 집 욕실 3D 견적요청서 (1분) https://904bath.github.io/904-request/customer/?from=insta
📍 네이버 플레이스 904BATH https://map.naver.com/p/entry/place/2018592692

💬 카카오톡 상담 http://pf.kakao.com/_xlxeVxmX/chat
📞 0507-1420-9904 · DM 환영'''
CLIPLINKS = '''3D 견적요청서 https://904bath.github.io/904-request/customer/?from=clip
시공 과정 블로그 https://blog.naver.com/904bath
네이버 플레이스 https://map.naver.com/p/entry/place/2018592692
카카오톡 상담 http://pf.kakao.com/_xlxeVxmX/chat
문의 0507-1420-9904'''
PLACELINKS = '''👉 3D 견적요청서 https://904bath.github.io/904-request/customer/?from=place
📝 시공 과정 블로그 https://blog.naver.com/904bath
💬 카카오톡 상담 http://pf.kakao.com/_xlxeVxmX/chat
📞 0507-1420-9904'''

S = {}
S['sangin-1'] = dict(
    h2='대구 상인자이 1편 · 내욕실 (600각 · 거울장 자리 공중 타일 · 졸리컷 니치) 🆕',
    nav='대구 상인자이 1편 · 내욕실 (공중 타일 · 졸리컷 니치) 🆕',
    cap=f'''거울장 자리, 타일을 공중에 🛁
대구 상인자이 · 내욕실 (1편)

거울장 들어가는 자리가 안쪽으로 파여 있어서
그 위 타일은 받쳐 줄 벽이 없어요.
띄워 놓고 고정해서 라인을 한 줄로 맞췄습니다.

✔ 600각 그레이 · 에폭시 시공
✔ 창 막은 자리에 2단 타일 니치 (졸리컷)
✔ 폼세라믹 파티션 · 통로 750
✔ 실리콘은 꼭 필요한 곳만 — 모서리는 타일 맞춤으로
✔ 바닥 케라폭시는 다른 공정 다 끝난 밤에

방수는 액방 → 도막 1차 → 도막 2차
사진은 입주청소 전이에요 🙏
2편(외욕실 + 현관 · 세탁실 · 발코니 · 주방)도 올라갑니다

90년대생의 요즘 공사 904
말이 통하는 젊은 시공팀 🙌

{LINKS}

#대구욕실리모델링 #상인자이 #상인동욕실리모델링 #안방화장실 #욕실리모델링 #욕실인테리어 #600각타일 #그레이욕실 #졸리컷 #타일니치 #파티션 #케라폭시 #타일시공 #904bath''',
    clip=f'''대구 상인자이 내욕실 · 거울장 자리 공중 타일 (1편)

거울장 자리가 안쪽으로 파인 구조라 그 위 타일은 받쳐 줄 벽이 없었어요. 각재로 받쳐 띄우고 굳을 때까지 고정해서 옆 줄 · 위 줄과 라인을 하나로 맞췄습니다.
창이 있던 벽은 막고 그 자리에 2단 타일 니치를 졸리컷으로 짰어요. 600각 그레이 타일, 폼세라믹 파티션(통로 750), 트렌치 유가.
집주인분 요청으로 실리콘은 꼭 필요한 곳만 쓰고, 모서리는 타일 맞춤으로 정리했어요.
바닥 줄눈은 케라폭시 — 다른 공정이 다 끝난 밤에 따로 들어가 양생 시간을 확보했습니다.
방수는 액방 → 도막 1차 → 도막 2차. 90년대생 시공팀 90.4 BATH가 직접 했어요. 사진은 입주청소 전 상태예요.

{CLIPLINKS}

#대구욕실리모델링 #상인자이 #욕실리모델링 #졸리컷 #904BATH''',
    place=f'''[시공 사례] 대구 상인자이 1편 · 내욕실
거울장 자리가 안쪽으로 파여 있어 타일을 공중에 띄워 고정하고 라인을 맞췄어요. 창 막은 자리엔 졸리컷 니치, 실리콘은 꼭 필요한 곳만.
600각 그레이 · 파티션 · 케라폭시 바닥까지 한 팀이 직접 시공했습니다.
{PLACELINKS}''')
S['sangin-2'] = dict(
    h2='대구 상인자이 2편 · 외욕실 + 현관 · 세탁실 · 안방 발코니 · 주방 (케라폭시는 다 끝난 밤에) 🆕',
    nav='대구 상인자이 2편 · 외욕실 + 현관 · 세탁실 · 발코니 · 주방 🆕',
    cap=f'''케라폭시는 다 끝난 밤에 🌙
대구 상인자이 · 외욕실 + 현관 · 세탁실 · 발코니 · 주방 (2편)

케라폭시는 굳기 전에 밟히면 발자국 · 오염이 남아요.
뒤로 다른 공정이 이어져 있어서
다 끝난 밤에 따로 들어가 늦게까지 작업하고
사람 안 다닐 때 양생 시간을 확보했어요.

✔ 외욕실 600각 베이지 · 욕조 자리 조적 + SMC 욕조 1500
✔ 거울장 자리 공중 타일 (내욕실이랑 똑같이)
✔ 케라폭시 — 욕실 2칸 바닥 + 현관 바닥
✔ 현관 600각 + 디딤석 · 세탁실 · 안방 발코니 바닥
✔ 주방 미드웨이 · 날개벽

사진은 입주청소 전이에요 🙏
1편(내욕실)도 같이 봐 주세요

90년대생의 요즘 공사 904
말이 통하는 젊은 시공팀 🙌

{LINKS}

#대구욕실리모델링 #상인자이 #상인동욕실리모델링 #공용화장실 #욕실리모델링 #욕실인테리어 #600각타일 #베이지욕실 #케라폭시 #욕조조적 #현관타일 #베란다타일 #주방타일 #904bath''',
    clip=f'''대구 상인자이 외욕실 + 현관 · 세탁실 · 발코니 · 주방 · 케라폭시는 다 끝난 밤에 (2편)

외욕실은 600각 베이지, 욕조 자리가 꺼져 있어 조적을 더 쌓고 SMC 욕조 1500을 앉혔어요. 거울장 자리는 내욕실처럼 타일을 띄워 고정해 라인을 맞췄습니다.
케라폭시(욕실 2칸 바닥 + 현관 바닥)는 굳기 전에 밟히면 발자국 · 오염이 남아서, 다른 공정이 다 끝난 밤에 따로 들어가 늦게까지 작업하고 양생 시간을 확보했어요.
현관 600각 + 디딤석, 세탁실 · 안방 발코니 바닥, 주방 미드웨이 · 날개벽까지 한 번에 정리했습니다. 사진은 입주청소 전 상태예요.

{CLIPLINKS}

#대구욕실리모델링 #상인자이 #케라폭시 #욕실리모델링 #904BATH''',
    place=f'''[시공 사례] 대구 상인자이 2편 · 외욕실 + 현관 · 세탁실 · 발코니 · 주방
케라폭시는 굳기 전에 밟히면 안 돼서, 다른 공정이 다 끝난 밤에 따로 들어가 양생 시간을 확보했어요.
외욕실 600각 · 욕조 조적, 현관 · 세탁실 · 발코니 · 주방 타일까지 한 번에.
{PLACELINKS}''')

CLIPS = [('float', '거울장 자리, 타일을 공중에', f'''거울장 자리, 타일을 공중에 ✋
대구 상인자이 · 욕실 2칸

거울장 들어가는 자리가 안쪽으로 파여 있으면
그 위 타일은 받쳐 줄 벽이 없어요.
각재로 받쳐 띄우고 → 굳을 때까지 고정 → 받침 빼면 라인 한 줄.

{CLIPLINKS}

#대구욕실리모델링 #상인자이 #욕실타일 #타일시공 #904BATH'''),
         ('jolly', '졸리컷 · 실리콘 최소화 모서리', f'''모서리에 마감재 없이, 타일끼리 딱 📐
대구 상인자이 · 졸리컷 디테일

니치 · 파티션 · 젠다이 모서리는 타일 단면을 45도로 갈아 맞추는 졸리컷.
집주인분 요청으로 실리콘은 꼭 필요한 곳만 썼어요.

{CLIPLINKS}

#대구욕실리모델링 #졸리컷 #타일니치 #욕실인테리어 #904BATH'''),
         ('night', '케라폭시는 다 끝난 밤에', f'''같은 날, 낮이랑 밤 🌙
대구 상인자이 · 케라폭시

케라폭시는 굳기 전에 밟히면 발자국 · 오염이 남아요.
다른 공정이 다 끝난 밤에 따로 들어가 늦게까지 작업하고
사람 안 다닐 때 양생 시간을 확보했어요.

{CLIPLINKS}

#대구욕실리모델링 #케라폭시 #욕실줄눈 #상인자이 #904BATH''')]


def ta(id_, txt, h):
    return (f'<textarea id="{id_}" readonly style="width:100%;height:{h}px;font-size:15px;line-height:1.6;padding:12px;border-radius:10px;border:1px solid #ccc;box-sizing:border-box">{html.escape(txt)}</textarea>'
            f'<p><button class="btn big" onclick="var t=document.getElementById(\'{id_}\');t.select();navigator.clipboard?navigator.clipboard.writeText(t.value).then(()=>{{this.textContent=\'✅ 복사됨\'}}):document.execCommand(\'copy\')">📋 글 전체 복사</button></p>')


def section(sl, d):
    p = f'{sl}/{V}'
    s = f'<section id="{sl}"><h2>{d["h2"]}</h2>'
    s += f'<div class="vids"><div class="card"><video src="{p}/reel.mp4" controls playsinline preload="metadata"></video><div class="row"><b>릴스 (블로그 맨 끝 영상도 이것)</b><a class="btn" href="{p}/reel.mp4" download>저장</a></div></div></div>'
    s += '<h3>영상 아래 글 <span>복사해서 릴스 · 게시물 본문에 붙여넣기</span></h3>' + ta(f'cap-{sl}', d['cap'], 360)
    s += f'<h3>인스타 게시물 15장</h3><p class="saveall"><button class="btn big" onclick="saveAll(\'{p}\',this)">📥 사진 15장 한 번에 저장</button><a class="small" href="{p}/insta_all.zip" download>압축파일로 받기</a></p><div class="grid">'
    s += ''.join(f'<a href="{p}/insta_{i:02d}.jpg" download><img src="{p}/insta_{i:02d}.jpg" loading="lazy"></a>' for i in range(1, 16)) + '</div>'
    s += '<h3>블로그 본문 영상 <span>블로그 노란 줄 [영상 A~D] 자리에 올리기</span></h3><div class="vids">'
    s += ''.join(f'<div class="card"><video src="{p}/blogvid_{k}.mp4" controls playsinline preload="metadata"></video><div class="row"><b>영상 {k}</b><a class="btn" href="{p}/blogvid_{k}.mp4" download>저장</a></div></div>' for k in 'ABCD') + '</div>'
    s += '<h3>네이버 클립 본문 <span>올릴 때 위치 추가 → 904BATH · 태그 5개</span></h3>' + ta(f'clip-{sl}', d['clip'], 230)
    s += '<h3>플레이스 소식 문구</h3>' + ta(f'place-{sl}', d['place'], 150)
    s += f'<h3>블로그 대표이미지 <span>A·B 중 하나를 맨 위에 올리고 대표로 지정</span></h3><div class="grid" style="grid-template-columns:1fr 1fr"><a href="{p}/blog_cover_A.jpg" download><img src="{p}/blog_cover_A.jpg" style="aspect-ratio:1"></a><a href="{p}/blog_cover_B.jpg" download><img src="{p}/blog_cover_B.jpg" style="aspect-ratio:1"></a></div>'
    s += f'<p><a class="btn ghost" href="https://904bath.github.io/904-request/blog/{sl}/">📝 블로그 붙여넣기 페이지 열기 →</a></p></section>'
    return s


def clip_section():
    p = f'sangin-clips/{V}'
    s = '<section id="sangin-clips"><h2>대구 상인자이 · 디테일 클립 3개 (공중 타일 · 졸리컷 · 밤 케라폭시) 🆕</h2><p>릴스 사이사이 · 네이버 클립으로 따로 올리는 짧은 영상이에요. 클립은 위치 추가 → 904BATH.</p>'
    for k, t, cap in CLIPS:
        s += f'<h3>{t}</h3><div class="vids"><div class="card"><video src="{p}/clip_{k}.mp4" controls playsinline preload="metadata"></video><div class="row"><b>{t}</b><a class="btn" href="{p}/clip_{k}.mp4" download>저장</a></div></div></div>' + ta(f'clipcap-{k}', cap, 200)
    return s + '</section>'


t = open(MR + 'index.html').read()
for sl in ['sangin-1', 'sangin-2', 'sangin-clips']:
    t = re.sub(rf'<section id="{sl}">.*?</section>', '', t, flags=re.S)
    t = re.sub(rf'<li><a href="#{sl}">.*?</li>', '', t)
new = section('sangin-1', S['sangin-1']) + section('sangin-2', S['sangin-2']) + clip_section()
i = t.index('<section id="why-blog">')
t = t[:i] + new + t[i:]
nav = (f'<li><a href="#sangin-1">{S["sangin-1"]["nav"]}</a> · <a href="https://904bath.github.io/904-request/blog/sangin-1/">블로그 글</a></li>'
       f'<li><a href="#sangin-2">{S["sangin-2"]["nav"]}</a> · <a href="https://904bath.github.io/904-request/blog/sangin-2/">블로그 글</a></li>'
       '<li><a href="#sangin-clips">대구 상인자이 · 디테일 클립 3개 (공중 타일 · 졸리컷 · 밤 케라폭시) 🆕</a></li>')
t = t.replace('<ul><li><a href="#why-blog">', '<ul>' + nav + '<li><a href="#why-blog">', 1)
open(MR + 'index.html', 'w').write(t)
open(MR + 'version.json', 'w').write(json.dumps({'v': V}))
print('ok', len(t))
