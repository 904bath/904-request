"""2026-12-19 블로그 꼬리말 배너를 3D 견적 → 홈페이지(904bath.com)로.
예전 배너(banner_footer.png, banner_3d.png)는 발행된 글이 쓰고 있으니 지우지 않는다.
결과: blog/assets/brand/banner_footer_home.png (900x470), blog/assets/banner_home.png (900x260)"""
from playwright.sync_api import sync_playwright
A = 'file:///home/claude/904-request/blog/assets/'
F = ''.join(f"@font-face{{font-family:P;src:url({A}fonts/Pretendard-{n}.otf);font-weight:{w}}}" for n, w in [('Medium', 500), ('Bold', 700), ('ExtraBold', 800)])
G = '#C6FF3A'
foot = f'''<div style="position:absolute;inset:0;background:#111;border-radius:28px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;color:#fff;text-align:center">
 <span style="color:{G};font-weight:700;font-size:24px">90년대생의 요즘 공사 904</span>
 <span style="font-weight:800;font-size:54px;line-height:1.3;letter-spacing:-0.04em">상담은 편하게,<br>시공은 <span style="border-bottom:6px solid {G}">확실하게</span></span>
 <span style="font-weight:500;font-size:22px;color:#ddd">2차 견적 확정 후 추가금 없음 · 대표 직접 시공 · 무상 A/S 1년</span>
 <span style="background:{G};color:#111;font-weight:800;font-size:28px;padding:18px 40px;border-radius:999px;margin-top:6px">904BATH 홈페이지 보기 →</span></div>'''
small = f'''<div style="position:absolute;inset:0;background:#1f1d1a;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 56px;border-radius:24px">
<div><div style="font-weight:500;font-size:30px;opacity:.8">고객 안심 서비스 한눈에</div><div style="font-weight:800;font-size:56px;letter-spacing:-1px;margin-top:8px">904bath.com</div></div>
<div style="background:{G};color:#111;font-weight:700;font-size:32px;padding:22px 30px;border-radius:999px;white-space:nowrap">홈페이지 →</div></div>'''
with sync_playwright() as p:
    br = p.chromium.launch()
    for name, w, h, body in [('brand/banner_footer_home.png', 900, 470, foot), ('banner_home.png', 900, 260, small)]:
        pg = br.new_page(viewport={'width': w, 'height': h})
        open('/tmp/hb.html', 'w').write(f'<html><head><meta charset="utf-8"><style>{F}body{{margin:0}}*{{box-sizing:border-box}}.r{{width:{w}px;height:{h}px;position:relative;font-family:P;letter-spacing:-0.03em}}</style></head><body><div class="r">{body}</div></body></html>')
        pg.goto('file:///tmp/hb.html'); pg.wait_for_timeout(400)
        pg.screenshot(path='/home/claude/904-request/blog/assets/' + name, omit_background=True, clip={'x': 0, 'y': 0, 'width': w, 'height': h}); pg.close(); print('ok', name)
    br.close()
