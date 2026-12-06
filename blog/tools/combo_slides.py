"""904 강점(why-904) + 공사 진행 현황 공유(live-share)를 하나로 묶은 캐러셀 20장.
why-904 장은 기존 이미지를 쓰고 쪽번호만 다시 씀, 공사현황 장은 live_share_slides.py로 다시 렌더.
python3 combo_slides.py <out_dir>"""
import sys, os, re, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
T = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(T, '..')
WHY = f'{B}/why-904/12060500'
TOTAL = 20
# live_share_slides.py에서 S·CSS·page 정의만 가져옴 (렌더 부분 전까지)
src = open(f'{T}/live_share_slides.py').read()
src = src[:src.index('with sync_playwright()')].replace('OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)', 'OUT = None')
ns = {'__file__': f'{T}/live_share_slides.py'}; exec(src, ns)
S, page = ns['S'], ns['page']
def nonum(b): return re.sub(r'<div class=num>\d+</div>', '', b)
PROB = """<div class=wrap><div class=chip>인테리어 맡기기 전 걱정</div>
<div style="font:600 32px P;color:#bdbdbd;margin-bottom:10px">한국소비자원 인테리어 피해구제 신청 중</div>
<div style="display:flex;align-items:baseline;gap:28px"><div style="font:800 190px/1 P;color:#3CFF8C;letter-spacing:-8px">56.9%</div><div style="font:800 56px P">하자보수 불만</div></div>
<div style="font:600 32px P;color:#bdbdbd;margin:56px 0 10px">용역 중개 플랫폼 피해구제 신청자 중</div>
<div style="display:flex;align-items:baseline;gap:28px"><div style="font:800 190px/1 P;color:#3CFF8C;letter-spacing:-8px">22.3%</div><div style="font:800 56px P">업체 연락 두절</div></div>
<p class=s>끝나고 연락 안 될까 봐, 추가금 나올까 봐,<br>공사 중에 어떻게 되고 있는지 몰라서.</p>
<h1 style="margin-top:60px;font-size:64px"><u>그래서 904는 이렇게 합니다 →</u></h1></div>
<div class=src>출처: 한국소비자원 (SBS Biz 2025.10.07 · 파이낸셜뉴스 2025.07.01 보도)</div>"""
LIVE = [(3, lambda b: b.replace('<div class=wrap><div class=chip>카톡 링크 하나로 끝</div>', '<div class=wrap><div class=num>10</div><div class=chip>공사 중엔 폰으로 실시간</div>')),
        (5, nonum), (6, nonum), (7, nonum), (9, nonum)]
# 순서: (종류, 값)
PLAN = [('why', 1), ('html', PROB)] + [('why', n) for n in range(3, 14)] + [('html', f(S[i - 1])) for i, f in LIVE] + [('why', 14), ('why', 15)]
assert len(PLAN) == TOTAL, len(PLAN)
F = ImageFont.truetype(f'{B}/assets/fonts/Pretendard-SemiBold.otf', 24)
def why(n, idx, out):
    im = cv2.imread(f'{WHY}/{n:02d}.jpg')
    x, y = (149, 144) if n == 1 else (64, 62)   # 커버는 머리글이 아래쪽에 있음
    if n != 15:   # 끝장(밝은 카드)은 쪽번호 없음
        m = np.zeros(im.shape[:2], np.uint8); m[y:y + 32, x - 4:x + 86] = 255
        im = cv2.inpaint(im, m, 6, cv2.INPAINT_TELEA)
    p = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
    if n != 15: ImageDraw.Draw(p).text((x, y), f'{idx:02d}/{TOTAL:02d}', font=F, fill=(206, 206, 206))
    p.save(out, quality=93)
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for idx, (k, v) in enumerate(PLAN, 1):
        out = f'{OUT}/{idx:02d}.jpg'
        if k == 'why': why(v, idx, out); continue
        f = f'/tmp/combo/s{idx}.html'; open(f, 'w').write(page(idx, TOTAL, v)); pg.goto('file://' + f); pg.wait_for_timeout(500)
        pg.screenshot(path=out.replace('.jpg', '.png')); Image.open(out.replace('.jpg', '.png')).convert('RGB').save(out, quality=92); os.remove(out.replace('.jpg', '.png'))
    b.close()
