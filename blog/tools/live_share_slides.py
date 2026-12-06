"""상인자이 실제 현장 기준 '공사 진행 현황' 홍보 캐러셀 1080x1350 (why-904 다크 스타일).
캡처: /tmp/sp (상인자이 데이터로 c.html 렌더, 날짜별 상태), 사진: /tmp/sg (드라이브 상인자이 폴더)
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
.wrap{position:absolute;left:72px;right:72px;top:140px;z-index:3}
.day{font:800 30px P;color:#3CFF8C;letter-spacing:2px;margin-bottom:16px}
.chip{display:inline-block;border:3px solid #3CFF8C;color:#3CFF8C;border-radius:40px;padding:8px 22px;font:600 28px P;margin-bottom:26px;background:#0e0e0e}
h1{font:800 80px/1.18 P;letter-spacing:-4px}
h1 u{text-decoration:none;background:linear-gradient(#3CFF8C,#3CFF8C) 0 100%/100% 7px no-repeat;padding-bottom:8px}
p.s{font:500 31px/1.55 P;color:#bdbdbd;margin-top:24px;letter-spacing:-.8px}
p.s b{color:#fff;font-weight:700}
.white{background:#fff;border-radius:30px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.55)}
.white img{width:100%;display:block}
.phone{position:absolute;width:540px;left:50%;margin-left:-270px;border-radius:64px;background:#000;border:14px solid #2b2b2b;box-shadow:0 0 0 2px #3a3a3a,0 40px 90px rgba(0,0,0,.6);overflow:hidden}
.phone img{width:100%;display:block}
.fade{position:absolute;left:0;right:0;bottom:0;height:240px;background:linear-gradient(rgba(20,20,20,0),#141414);z-index:2}
.pics{position:absolute;left:72px;right:72px;top:600px;bottom:110px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.pic{position:relative;border-radius:28px;overflow:hidden;background:#222}
.pic img{width:100%;height:100%;object-fit:cover;display:block}
.tag{position:absolute;left:18px;bottom:18px;display:flex;align-items:center;gap:10px;background:rgba(10,10,10,.82);border-radius:16px;padding:10px 16px 10px 10px;font:700 28px P}
.tag i{font-style:normal;background:#3CFF8C;color:#0b0b0b;border-radius:10px;padding:4px 12px;font:800 26px P}
.tag small{font:600 26px P;color:#ddd}
.foot{position:absolute;left:72px;right:72px;bottom:52px;font:500 24px P;color:#8a8a8a;display:flex;justify-content:space-between}
.foot b{color:#3CFF8C;font-weight:700}
"""
def page(i, n, body):
    return f'<html><head><meta charset=utf-8><style>{CSS.replace("FDIR", FD)}</style></head><body><div class=hd><span>{i:02d}/{n:02d}</span><b>90.4 BATH</b></div>{body}</body></html>'
def tag(slot, time): return f'<div class=tag><i>{slot}</i><small>{time}</small></div>'
def dayslide(day, chip, l1, l2, sub, a, b, foot='실제 현장 · 대구 상인자이'):
    return (f'<div class=wrap><div class=day>{day}</div><div class=chip>{chip}</div><h1>{l1}<br><u>{l2}</u></h1><p class=s>{sub}</p></div>'
            f'<div class=pics><div class=pic><img src="{G(a[0])}">{tag(a[1], a[2])}</div><div class=pic><img src="{G(b[0])}">{tag(b[1], b[2])}</div></div>'
            f'<div class=foot><span>{foot}</span><b>고객님 폰에 바로 올라가요</b></div>')
N = 10; S = []
# 01 커버 — 실제 현장 팀 사진
S.append(f"""<img src="{G('d01_e2')}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 30%">
<div style="position:absolute;inset:0;background:linear-gradient(rgba(10,10,10,.15) 30%,rgba(10,10,10,.92) 72%)"></div>
<div class=wrap style="top:auto;bottom:120px"><div style="font:600 30px P;color:#ddd;margin-bottom:20px">90년대생의 요즘 공사 904</div>
<div class=chip>실제 현장 · 대구 상인자이</div><h1 style="font-size:88px">공사 일정은 미리,<br><u>사진은 점심 · 저녁마다</u></h1>
<p class=s style="color:#ddd">고객님 폰으로 보는 우리 집 공사 현황</p></div>""")
# 02 공사 전: 예정으로 다 잡아둠
S.append(f"""<div class=wrap><div class=day>공사 시작 전</div><div class=chip>11.22 ~ 12.18 · 작업 9일</div><h1>공사 날짜부터<br><u>먼저 다 잡아 드려요</u></h1>
<p class=s>철거 · 방수 · 타일 · 줄눈 · 돔 · 도기 · 케라폭시까지<br>공사 전에 <b>날짜별 예정</b>으로 보여드려요.</p></div>
<div class=phone style="top:690px"><img src="{C('c_pre_full')}"></div><div class=fade></div>""")
# 03 예정 -> 완료
S.append(f"""<div class=wrap><div class=day>이렇게 바뀌어요</div><div class=chip>예정 → 완료</div><h1>작업이 끝나면<br><u>그날 사진이 붙어요</u></h1>
<p class=s>작업하는 날엔 <b>'오늘 작업 중'</b>, 끝나면 <b>'완료'</b>로.<br>현장에서 찍은 사진이 그 날짜 밑에 바로 들어가요.</p></div>
<div style="position:absolute;left:200px;right:200px;top:600px">
<div style="font:700 26px P;color:#9a9a9a;margin:0 0 12px 6px">공사 전에 받은 화면</div>
<div class=white style="padding:6px 10px"><img src="{C('c_pre23')}"></div>
<div style="text-align:center;font:800 54px/1 P;color:#3CFF8C;margin:16px 0 10px">↓</div>
<div style="font:700 26px P;color:#9a9a9a;margin:0 0 12px 6px">11.23 저녁, 방수 끝난 뒤</div>
<div class=white style="padding:6px 10px"><img src="{C('c_done23')}"></div></div>""")
S.append(dayslide('DAY 1 · 11.22 (일)', '철거 · 액체방수', '철거하고 액방까지,', '그날 바로 확인', '점심엔 철거 끝난 모습, 저녁엔 액체방수까지.<br>현장에 안 오셔도 다 보여요.',
                  ('w0_before_in', '점심', '12:00'), ('d22_a', '저녁', '17:40')))
S.append(dayslide('DAY 2 · 11.23 (월)', '방수 · 도막(고마스) 1·2차', '타일로 덮기 전,', '방수층부터 보여드려요', '타일 붙이면 다시는 못 보는 곳이라<br>도막 1·2차 끝난 모습을 꼭 남겨요.',
                  ('d23_a', '저녁', '17:48'), ('d23_c', '저녁', '17:49')))
S.append(dayslide('DAY 3 · 11.25 (수)', '타일 시공 첫날', '점심엔 진행 중,', '저녁엔 오늘 결과', '레이저로 기준 잡고 붙이는 과정부터<br>그날 끝난 벽까지 시간대별로.',
                  ('t25_l1', '점심', '12:29'), ('t25_e2', '저녁', '18:28')))
S.append(dayslide('DAY 4 · 11.26 (목)', '타일 시공', '젠다이 · 욕조까지', '하루가 한눈에', '점심엔 작업하는 팀, 저녁엔 마무리된 공간.<br>누르면 크게 볼 수 있어요.',
                  ('t26_l', '점심', '12:12'), ('t26_e1', '저녁', '18:16')))
S.append(dayslide('DAY 5 · 6', '줄눈(메지) → 돔 · 도기', '공정이 끝날 때마다', '완료로 바뀌어요', '11.28 줄눈 마감, 12.1 돔천장 · 도기 설치.<br>공정마다 그날 사진으로 확인하세요.',
                  ('m28_1', '11.28 저녁', '17:00'), ('d01_l', '12.1 점심', '14:14')))
# 09 진행률 + 다음 공정 + 자재
S.append(f"""<div class=wrap><div class=day>지금 상인자이는</div><div class=chip>공사 진행률 78%</div><h1>다음 공정은<br><u>12.17 케라폭시</u></h1>
<p class=s>남은 일정과 D-day, <b>실제로 쓴 자재와 수량</b>까지<br>한 링크에서 다 보여드려요.</p></div>
<div style="position:absolute;left:72px;right:72px;top:690px"><div class=white><img src="{C('c_pg')}"></div>
<div class=white style="margin-top:20px;height:330px"><img src="{C('c_mat')}" style="object-fit:cover;object-position:top"></div></div><div class=fade></div>""")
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
