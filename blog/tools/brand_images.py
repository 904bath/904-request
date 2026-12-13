"""2026-12-13 블로그 개편 이미지 (타이틀·모바일 커버·배너 위젯·꼬리말 배너).

색: 블랙 #111111 · 레이저 초록 #C6FF3A · 베이지 #F4EFE6 / 글꼴: 프리텐다드
결과: blog/assets/brand/
실행: python3 blog/tools/brand_images.py <배경이미지폴더>
  폴더에 about-hero.jpg(홈페이지 소개 이미지), sangju-29.jpg(완성 확대 컷)가 있어야 함
"""
import sys, base64, os
from playwright.sync_api import sync_playwright

R = '/home/claude/904-request/blog/assets/'
OUT = R + 'brand/'
SRC = sys.argv[1].rstrip('/') + '/'
os.makedirs(OUT, exist_ok=True)
A = 'file://' + R
F = ''.join(f"@font-face{{font-family:P;src:url({A}fonts/Pretendard-{n}.otf);font-weight:{w}}}"
            for n, w in [('Medium', 500), ('SemiBold', 600), ('Bold', 700), ('ExtraBold', 800)])
G = '#C6FF3A'


def img64(p):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()


def page(w, h, body, bg='transparent'):
    return (f'<html><head><meta charset="utf-8"><style>{F}body{{margin:0;background:{bg}}}'
            f'*{{box-sizing:border-box}}.r{{width:{w}px;height:{h}px;position:relative;overflow:hidden;'
            f'font-family:P;letter-spacing:-0.03em}}</style></head><body><div class="r">{body}</div></body></html>')


HERO = img64(SRC + 'about-hero.jpg')
SJ = img64(SRC + 'sangju-29.jpg')
pill = lambda t, bg, fg, extra='': (f'<span style="background:{bg};color:{fg};font-weight:700;font-size:15px;'
                                     f'padding:12px 22px;border-radius:999px;{extra}">{t}</span>')

items = [
    # 타이틀 이미지 (블로그 꾸미기 > 타이틀 > 직접 등록, 가로 966)
    ('title_966x500.png', 966, 500, f'''
<img src="{HERO}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
<div style="position:absolute;inset:0;background:rgba(17,17,17,.18)"></div>
<div style="position:absolute;top:28px;left:36px;color:#fff;font-weight:800;font-size:14px;letter-spacing:.08em">90.4 BATH INTERIOR DESIGN</div>
<div style="position:absolute;left:0;right:0;top:118px;display:flex;flex-direction:column;align-items:center;gap:16px;color:#fff;text-align:center">
 <span style="background:{G};color:#111;font-weight:700;font-size:15px;padding:5px 16px;border-radius:999px">90년대생의 요즘 공사 904</span>
 <span style="font-weight:800;font-size:60px;line-height:1.15;letter-spacing:-0.05em"><span style="border-bottom:5px solid {G}">말이 통하는</span> 젊은 시공팀</span>
 <span style="font-weight:500;font-size:17px;color:#eee">대구 욕실리모델링 · 베란다 · 현관 · 주방 타일</span>
</div>
<div style="position:absolute;left:0;right:0;bottom:44px;display:flex;justify-content:center;align-items:center;gap:14px;color:#fff;font-weight:700;font-size:17px">
 <span>상담 · 견적 · 현장 방문 무료</span><span style="width:1px;height:16px;background:#888"></span><span>대표 직접 방문</span><span style="width:1px;height:16px;background:#888"></span><span style="color:{G}">☎ 0507-1420-9904</span>
</div>'''),
    # (예전 버튼 모양 타이틀은 클릭이 안 돼서 2026-12-13 위처럼 글자로 바꿈)
    # 모바일 커버 (정사각형, 아래쪽에 글씨 — 앱에서 위아래가 잘려도 안전)
    ('mobile_cover_1200.jpg', 1200, 1200, f'''
<img src="{SJ}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 30%">
<div style="position:absolute;inset:0;background:rgba(17,17,17,.38)"></div>
<div style="position:absolute;left:80px;right:80px;bottom:150px;color:#fff;display:flex;flex-direction:column;gap:22px">
 <span style="font-weight:800;font-size:30px;letter-spacing:.08em">90.4 BATH</span>
 <span style="align-self:flex-start;background:{G};color:#111;font-weight:700;font-size:32px;padding:8px 26px;border-radius:999px">90년대생의 요즘 공사 904</span>
 <span style="font-weight:800;font-size:96px;line-height:1.15;letter-spacing:-0.05em"><span style="border-bottom:8px solid {G}">말이 통하는</span><br>젊은 시공팀</span>
</div>'''),
    # 모바일 커버 (PC 타이틀과 같은 검은 90.4 배경, 2026-12-13 사용자 요청)
    ('mobile_cover_dark_1200.jpg', 1200, 1200, f'''
<img src="{HERO}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:37% center">
<div style="position:absolute;inset:0;background:rgba(17,17,17,.15)"></div>
<div style="position:absolute;left:0;right:0;top:300px;display:flex;flex-direction:column;align-items:center;gap:30px;color:#fff;text-align:center">
 <span style="font-weight:800;font-size:30px;letter-spacing:.08em">90.4 BATH</span>
 <span style="background:{G};color:#111;font-weight:700;font-size:34px;padding:8px 28px;border-radius:999px">90년대생의 요즘 공사 904</span>
 <span style="font-weight:800;font-size:110px;line-height:1.15;letter-spacing:-0.05em"><span style="border-bottom:8px solid {G}">말이 통하는</span><br>젊은 시공팀</span>
 <span style="font-weight:500;font-size:34px;color:#e6e6e6">대구 욕실리모델링 · 타일 시공</span>
</div>'''),
    # 블로그 스킨 배경 (타이틀 바탕과 같은 어두운 타일 격자, 바둑판 반복용)
    ('skin_bg_tile.png', 640, 320, f'''<img src="{HERO}" style="position:absolute;left:0;top:0;width:1920px;height:1080px">'''),
    # 배너 위젯 3종 (화면 가로 170, 선명하게 2배 340×240)
    ('widget_3d.png', 340, 240, f'''<div style="position:absolute;inset:0;background:#111;border-radius:20px;padding:30px;display:flex;flex-direction:column;justify-content:space-between">
 <span style="color:{G};font-weight:700;font-size:24px">우리집 욕실 사진으로</span>
 <span style="color:#fff;font-weight:800;font-size:40px;line-height:1.25">3D 무료<br>견적받기 →</span></div>'''),
    ('widget_kakao.png', 340, 240, '''<div style="position:absolute;inset:0;background:#FEE500;border-radius:20px;padding:30px;display:flex;flex-direction:column;justify-content:space-between">
 <span style="color:#3a3500;font-weight:700;font-size:24px">1시간 안에 답장</span>
 <span style="color:#111;font-weight:800;font-size:40px;line-height:1.25">카톡으로<br>편하게 상담</span></div>'''),
    ('widget_call.png', 340, 240, '''<div style="position:absolute;inset:0;background:#fff;border:3px solid #111;border-radius:20px;padding:30px;display:flex;flex-direction:column;justify-content:space-between">
 <span style="color:#3d3d3a;font-weight:700;font-size:24px">대표 직접 방문 · 무료</span>
 <span style="color:#111;font-weight:800;font-size:38px;line-height:1.25">0507-1420<br>-9904</span></div>'''),
    # 글 맨 아래 꼬리말 배너 (3D 견적 링크)
    ('banner_footer.png', 900, 470, f'''<div style="position:absolute;inset:0;background:#111;border-radius:28px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;color:#fff;text-align:center">
 <span style="color:{G};font-weight:700;font-size:24px">90년대생의 요즘 공사 904</span>
 <span style="font-weight:800;font-size:54px;line-height:1.3;letter-spacing:-0.04em">상담은 편하게,<br>시공은 <span style="border-bottom:6px solid {G}">확실하게</span></span>
 <span style="font-weight:500;font-size:22px;color:#ddd">2차 견적 확정 후 추가금 없음 · 계약금 10% · 1년 A/S</span>
 <span style="background:{G};color:#111;font-weight:800;font-size:28px;padding:18px 40px;border-radius:999px;margin-top:6px">우리 집 욕실 3D 견적받기 →</span></div>'''),
]

with sync_playwright() as p:
    br = p.chromium.launch()
    for name, w, h, body in items:
        pg = br.new_page(viewport={'width': w, 'height': h})
        open('/tmp/brand.html', 'w').write(page(w, h, body))
        pg.goto('file:///tmp/brand.html'); pg.wait_for_timeout(400)
        kw = {'type': 'jpeg', 'quality': 90} if name.endswith('.jpg') else {'omit_background': True}
        pg.screenshot(path=OUT + name, clip={'x': 0, 'y': 0, 'width': w, 'height': h}, **kw)
        pg.close(); print('ok', name)
    br.close()
