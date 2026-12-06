"""공사 진행 현황 공유 홍보 캐러셀 1080x1350 (why-904 다크 스타일).
순서·문구는 1차안(문제 제기 → 링크 → 기능 01~04 → 정리 → 마무리), 이미지는 상인자이 실제 현장.
캡처: /tmp/sp (상인자이 데이터로 c.html 렌더), 사진: /tmp/sg (드라이브 상인자이 폴더)
python3 live_share_slides.py <out_dir>"""
import sys, os, base64
from playwright.sync_api import sync_playwright
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
FD = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'assets', 'fonts'))
def u(path):
    ext = 'png' if path.endswith('png') else 'jpeg'
    return f'data:image/{ext};base64,' + base64.b64encode(open(path, 'rb').read()).decode()
C = lambda n: u(f'/tmp/sp/{n}.png'); G = lambda n: u(f'/tmp/sg/{n}.jpg')
CSS = """
@font-face{font-family:P;src:url(file://FDIR/Pretendard-Medium.otf);font-weight:500}
@font-face{font-family:P;src:url(file://FDIR/Pretendard-SemiBold.otf);font-weight:600}
@font-face{font-family:P;src:url(file://FDIR/Pretendard-Bold.otf);font-weight:700}
@font-face{font-family:P;src:url(file://FDIR/Pretendard-ExtraBold.otf);font-weight:800}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:#141414;color:#fff;font-family:P;overflow:hidden;position:relative;letter-spacing:-.5px}
.hd{position:absolute;top:56px;left:72px;right:72px;display:flex;justify-content:space-between;font:600 24px P;color:#9a9a9a;z-index:3}
.hd b{color:#fff;font-weight:700;letter-spacing:5px}
.wrap{position:absolute;left:72px;right:72px;top:150px;z-index:3}
.num{font:800 72px P;color:#3CFF8C;letter-spacing:-2px;margin-bottom:18px}
.chip{display:inline-block;border:3px solid #3CFF8C;color:#3CFF8C;border-radius:40px;padding:8px 22px;font:600 28px P;margin-bottom:30px;background:#0e0e0e}
h1{font:800 84px/1.18 P;letter-spacing:-4px}
h1 u{text-decoration:none;background:linear-gradient(#3CFF8C,#3CFF8C) 0 100%/100% 7px no-repeat;padding-bottom:8px}
p.s{font:500 32px/1.55 P;color:#bdbdbd;margin-top:28px;letter-spacing:-.8px}
p.s b{color:#fff;font-weight:700}
.white{background:#fff;border-radius:30px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.55)}
.white img{width:100%;display:block}
.phone{position:absolute;width:520px;left:50%;margin-left:-260px;border-radius:64px;background:#000;border:14px solid #2b2b2b;box-shadow:0 0 0 2px #3a3a3a,0 40px 90px rgba(0,0,0,.6);overflow:hidden}
.phone img{width:100%;display:block}
.fade{position:absolute;left:0;right:0;bottom:0;height:220px;background:linear-gradient(rgba(20,20,20,0),#141414)}
.src{position:absolute;left:72px;bottom:56px;font:500 22px P;color:#777}
.pic{position:relative;border-radius:28px;overflow:hidden;background:#222}
.pic img{width:100%;height:100%;object-fit:cover;display:block}
.tag{position:absolute;left:18px;bottom:18px;display:flex;align-items:center;gap:10px;background:rgba(10,10,10,.82);border-radius:16px;padding:10px 16px 10px 10px}
.tag i{font-style:normal;background:#3CFF8C;color:#0b0b0b;border-radius:10px;padding:4px 12px;font:800 26px P}
.tag small{font:600 26px P;color:#ddd}
table{width:100%;border-collapse:collapse;margin-top:50px}
td{border-top:2px solid #333;padding:30px 0;font:600 34px P}
td:first-child{color:#9a9a9a;font-weight:500;width:190px}
td:last-child{text-align:right}
"""
def page(i, n, body):
    return f'<html><head><meta charset=utf-8><style>{CSS.replace("FDIR", FD)}</style></head><body><div class=hd><span>{i:02d}/{n:02d}</span><b>90.4 BATH</b></div>{body}</body></html>'
def tag(slot, time): return f'<div class=tag><i>{slot}</i><small>{time}</small></div>'
N = 12; S = []
# 01 커버 — 1차안 그대로 (휴대폰 속 상인자이 화면)
S.append(f"""<div class=wrap style="top:130px"><div style="font:600 30px P;color:#ddd;margin-bottom:22px">90년대생의 요즘 공사 904</div>
<div class=chip>공사 현황 실시간 공유</div><h1>우리 집 공사,<br><u>폰으로 보세요</u></h1></div>
<div class=phone style="top:640px"><img src="{C('c_top')}"></div><div class=fade></div>""")
# 02 문제 제기
S.append("""<div class=wrap><div class=chip>인테리어 맡기고 나면 생기는 걱정</div>
<div style="font:600 34px P;color:#bdbdbd;margin-bottom:14px">인테리어 피해구제 신청자 중</div>
<div style="font:800 260px/1 P;color:#3CFF8C;letter-spacing:-10px">22.3%</div>
<h1 style="margin-top:34px">업체와 연락이<br>끊겼어요</h1>
<p class=s>공사가 어디까지 됐는지, 오늘 누가 왔는지<br>매번 현장에 가 볼 수도, 계속 물어보기도 어렵죠.</p>
<h1 style="margin-top:80px;font-size:64px"><u>그래서 904는 이렇게 합니다 →</u></h1></div>
<div class=src>출처: 한국소비자원 용역 중개 플랫폼 피해구제 분석 (2025.07)</div>""")
# 03 링크 하나 — 상인자이 화면
S.append(f"""<div class=wrap><div class=chip>카톡 링크 하나로 끝</div><h1>공사 시작하면<br><u>링크 하나</u> 보내드려요</h1>
<p class=s>앱 설치도, 회원가입도 없어요.<br>누르면 바로 <b>우리 집 공사 현황</b>이 열립니다.</p></div>
<div style="position:absolute;left:72px;right:72px;top:720px;background:#9bbbd4;border-radius:34px;padding:44px 40px 50px">
<div style="display:flex;gap:18px;align-items:flex-start">
<div style="width:76px;height:76px;border-radius:26px;background:#141414;color:#3CFF8C;font:800 26px/76px P;text-align:center;flex:none">904</div>
<div><div style="font:600 24px P;color:#333;margin-bottom:10px">90.4 BATH</div>
<div style="background:#fff;color:#111;border-radius:6px 26px 26px 26px;padding:26px 30px;font:500 30px/1.5 P;width:720px">안녕하세요, 904입니다 :)<br>공사 진행 상황은 아래 링크에서<br>언제든 확인하실 수 있어요.
<div style="margin-top:20px;border:2px solid #e5e5e5;border-radius:18px;overflow:hidden"><img src="{C('c_top')}" style="width:100%;height:210px;object-fit:cover;object-position:0 31%;display:block">
<div style="padding:16px 20px;font:700 26px P">상인자이 고객님 댁 · 공사 진행 현황</div></div></div></div></div></div>""")
# 04 01 진행률
rings = ''.join(f'<div style="border-radius:26px;overflow:hidden;background:#fff"><img src="{C(f"ring{p}")}" style="width:100%;display:block"></div>' for p in (15, 47, 78, 100))
S.append(f"""<div class=wrap><div class=num>01</div><div class=chip>공사 진행률</div><h1>지금 몇 % 왔는지<br><u>색으로 한눈에</u></h1>
<p class=s>시작 단계는 주황, 본 공사는 파랑,<br>마무리는 초록. 끝나면 <b>공사 완료</b>로 바뀌어요.</p></div>
<div style="position:absolute;left:72px;right:72px;top:770px;display:grid;grid-template-columns:1fr 1fr;gap:22px">{rings}</div>""")
# 05 02 공사 전 전체 일정
S.append(f"""<div class=wrap style="right:auto;width:430px;top:250px"><div class=num>02</div><div class=chip>날짜별 공정</div>
<h1 style="font-size:72px">공사 전에<br>일정부터<br><u>다 잡아요</u></h1>
<p class=s style="font-size:29px">철거 11.22부터<br>케라폭시 12.18까지,<br>작업 9일을 <b>날짜별 예정</b>으로<br>먼저 보내드려요.</p></div>
<div style="position:absolute;right:64px;top:190px;width:540px"><div style="font:700 25px P;color:#9a9a9a;margin:0 0 12px 6px">상인자이 · 공사 시작 전 화면</div>
<div class=white style="padding:14px 8px 4px"><img src="{C('c_pre_rows')}"></div></div>""")
# 06 03 예정 → 완료
S.append(f"""<div class=wrap><div class=num>03</div><div class=chip>예정 → 완료</div><h1>작업이 끝나면<br><u>완료로 바뀌어요</u></h1>
<p class=s>작업하는 날엔 <b>오늘 작업 중</b>, 끝나면 <b>완료</b>.<br>그날 현장 사진이 날짜 밑에 바로 붙어요.</p></div>
<div style="position:absolute;left:240px;right:240px;top:690px">
<div style="font:700 25px P;color:#9a9a9a;margin:0 0 10px 6px">공사 전에 받은 화면</div>
<div class=white style="padding:6px 10px"><img src="{C('c_pre23')}"></div>
<div style="text-align:center;font:800 50px/1 P;color:#3CFF8C;margin:14px 0 8px">↓</div>
<div style="font:700 25px P;color:#9a9a9a;margin:0 0 10px 6px">11.23 저녁, 방수 끝난 뒤</div>
<div class=white style="padding:6px 10px"><img src="{C('c_done23')}"></div></div>""")
# 07 04 현장 사진 — 점심·저녁
S.append(f"""<div class=wrap><div class=num>04</div><div class=chip>현장 사진</div><h1>작업하는 날마다<br><u>점심 · 저녁 사진</u></h1>
<p class=s>작업 시간대별로 정리돼서, 누르면 크게 보여요.<br>멀리 계셔도 <b>현장에 와 있는 것처럼.</b></p></div>
<div style="position:absolute;left:72px;right:72px;top:690px;bottom:96px;display:grid;grid-template-columns:1fr 1fr;gap:20px">
<div class=pic><img src="{G('t25_l1')}">{tag('점심', '11.25 12:29')}</div><div class=pic><img src="{G('t25_e2')}">{tag('저녁', '11.25 18:28')}</div></div>""")
# 08 05 자재
S.append(f"""<div class=wrap><div class=num>05</div><div class=chip>사용한 자재</div><h1>무슨 자재가 몇 개<br><u>들어갔는지까지</u></h1>
<p class=s>타일 박스 수, 접착제, 배수구까지<br>실제로 쓴 내역을 그대로 보여드려요.</p></div>
<div style="position:absolute;left:72px;right:72px;top:700px" class=white><img src="{C('c_mat')}"></div>""")
# 09 지금 상인자이 실제 진행 상황 (화면 전체를 세 줄로)
cols = ''.join(f'<div class=white style="border-radius:18px"><img src="{C(f"c_now{k}")}"></div>' for k in range(4))
S.append(f"""<div class=wrap style="top:130px"><div class=chip>12.6 기준 · 상인자이 실제 진행 상황</div><h1 style="font-size:70px">지금 고객님 폰에는<br><u>이렇게 보여요</u></h1></div>
<div style="position:absolute;left:72px;right:72px;top:455px;display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:18px;align-items:start">{cols}</div>
<div style="position:absolute;left:72px;right:72px;top:412px;display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:18px;font:700 22px P;color:#3CFF8C"><span>① 진행률 78%</span><span>② 11.22 ~ 11.25</span><span>③ 11.25 ~ 11.28</span><span>④ 12.1 · 남은 일정</span></div>""")
# 08 정리 표
S.append("""<div class=wrap><div class=chip>904 공사 현황 링크</div><h1>공사 중에도<br><u>말이 통하게</u></h1>
<table><tr><td>진행률</td><td>% 숫자 + 단계별 색</td></tr><tr><td>일정</td><td>날짜별 예정 → 완료 · D-day</td></tr>
<tr><td>사진</td><td>작업하는 날 점심 · 저녁</td></tr><tr><td>자재</td><td>사용한 자재 · 수량</td></tr>
<tr><td>문의</td><td>대표 직통 전화 · 문자</td></tr><tr><td>보는 법</td><td>카톡 링크 한 번 (설치·가입 X)</td></tr></table></div>
<div class=src>* 사진은 현장 팀이 작업하면서 바로 올려요</div>""")
# 09 마무리 — 상인자이 지금 화면
S.append(f"""<div class=wrap><div class=chip>90년대생 시공팀</div><h1>맡기고 나서<br>더 <u>마음 편한 공사</u></h1>
<p class=s>견적 상담 때 <b>실제 화면</b>부터 보여드릴게요.<br>공사 기간 동안 링크 하나로 함께 지켜봐요.</p></div>
<div class=phone style="top:700px;transform:rotate(-4deg)"><img src="{C('c_top')}"></div><div class=fade></div>""")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, body in enumerate(S, 1):
        f = f'/tmp/sp/slide{i}.html'; open(f, 'w').write(page(i, N, body)); pg.goto('file://' + f); pg.wait_for_timeout(500)
        pg.screenshot(path=f'{OUT}/{i:02d}.png')
    b.close()
from PIL import Image
for i in range(1, len(S) + 1):
    Image.open(f'{OUT}/{i:02d}.png').convert('RGB').save(f'{OUT}/{i:02d}.jpg', quality=92); os.remove(f'{OUT}/{i:02d}.png')
Image.open(os.path.join(os.path.dirname(__file__), '..', 'why-904', '12060500', '15.jpg')).save(f'{OUT}/{N:02d}.jpg', quality=95)
