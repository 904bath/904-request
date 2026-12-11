from playwright.sync_api import sync_playwright
A='file:///home/claude/904-request/blog/assets/'
F=f'''@font-face{{font-family:P;src:url({A}fonts/Pretendard-Bold.otf);font-weight:700}}@font-face{{font-family:P;src:url({A}fonts/Pretendard-ExtraBold.otf);font-weight:800}}@font-face{{font-family:P;src:url({A}fonts/Pretendard-Medium.otf);font-weight:500}}'''
def b(bg,fg,sub,big,btn,btnbg,btnfg):
    return f'''<html><head><meta charset="utf-8"><style>{F}body{{margin:0}}</style></head><body><div style="width:900px;height:260px;background:{bg};color:{fg};font-family:P;display:flex;align-items:center;justify-content:space-between;padding:0 56px;box-sizing:border-box;border-radius:24px">
<div><div style="font-weight:500;font-size:30px;opacity:.8">{sub}</div><div style="font-weight:800;font-size:56px;letter-spacing:-1px;margin-top:8px">{big}</div></div>
<div style="background:{btnbg};color:{btnfg};font-weight:700;font-size:32px;padding:22px 30px;border-radius:999px;white-space:nowrap">{btn} →</div></div></body></html>'''
items=[('banner_kakao.png',b('#fee500','#191919','사진 몇 장이면 충분해요','카카오톡으로 상담하기','채팅 시작','#191919','#fee500')),
('banner_3d.png',b('#1f1d1a','#fff','휴대폰으로 1분','우리 집 욕실 3D 견적','바로 해보기','#1db954','#fff')),
('banner_call.png',b('#dcd6cd','#1f1d1a','상담 · 현장 방문 무료','☎ 0507-1420-9904','전화하기','#1f1d1a','#fff'))]
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':900,'height':260})
    for f,h in items:
        open('/tmp/bn.html','w').write(h); pg.goto('file:///tmp/bn.html'); pg.wait_for_timeout(300)
        pg.screenshot(path='/home/claude/904-request/blog/assets/'+f,omit_background=True,clip={'x':0,'y':0,'width':900,'height':260})
    br.close()
