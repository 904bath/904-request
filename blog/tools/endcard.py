from playwright.sync_api import sync_playwright
A='file:///home/claude/904-request/blog/assets/'
F=f'''@font-face{{font-family:P;src:url({A}fonts/Pretendard-Bold.otf);font-weight:700}}
@font-face{{font-family:P;src:url({A}fonts/Pretendard-ExtraBold.otf);font-weight:800}}
@font-face{{font-family:P;src:url({A}fonts/Pretendard-Medium.otf);font-weight:500}}'''
def card(w,h,s):
    k=lambda v:int(v*s)
    return f'''<html><head><meta charset="utf-8"><style>{F}body{{margin:0}}*{{box-sizing:border-box}}</style></head><body>
<div style="width:{w}px;height:{h}px;background:#dcd6cd;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:P;color:#1f1d1a;text-align:center">
<img src="{A}90.4BATH_로고_투명_검정선(밝은배경용).png" style="width:{k(640)}px">
<div style="width:{k(820)}px;height:2px;background:#a9a197;margin:{k(46)}px 0 {k(44)}px"></div>
<div style="border:2.5px solid #1f1d1a;border-radius:999px;padding:{k(12)}px {k(34)}px;font-weight:500;font-size:{k(34)}px">90년대생의 요즘 공사 904</div>
<div style="font-weight:800;font-size:{k(96)}px;line-height:1.28;letter-spacing:-2px;margin-top:{k(40)}px"><span style="border-bottom:{k(8)}px solid #1db954;padding-bottom:2px">말이 통하는</span><br>젊은 시공팀</div>
<div style="font-weight:500;font-size:{k(36)}px;color:#4a453f;margin-top:{k(36)}px">욕실 · 베란다 · 현관 · 주방 타일</div>
<div style="margin-top:{k(46)}px;width:{k(700)}px;background:#1f1d1a;color:#fff;border-radius:{k(10)}px;padding:{k(24)}px 0;font-weight:700;font-size:{k(52)}px;letter-spacing:1px">☎ 0507-1420-9904</div>
<div style="margin-top:{k(18)}px;width:{k(700)}px;background:#fee500;color:#191919;border-radius:{k(10)}px;padding:{k(22)}px 0;font-weight:700;font-size:{k(44)}px">카카오톡 채널 · 904BATH</div>
<div style="font-weight:500;font-size:{k(26)}px;letter-spacing:{k(8)}px;color:#7a7268;margin-top:{k(56)}px">90.4 BATH · DAEGU</div>
</div></body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h,s,out in [(1080,1920,1.0,'/home/claude/904-request/blog/assets/endcard_light.png'),(1080,1350,0.78,'/home/claude/904-request/blog/assets/endcard_insta_light.jpg')]:
        pg=b.new_page(viewport={'width':w,'height':h}); open('/tmp/e.html','w').write(card(w,h,s)); pg.goto('file:///tmp/e.html'); pg.wait_for_timeout(500)
        pg.screenshot(path=out,**({'type':'jpeg','quality':92} if out.endswith('jpg') else {}))
    b.close()
