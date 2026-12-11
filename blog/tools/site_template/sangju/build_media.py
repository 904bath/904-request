import sys, os
sys.path.insert(0,'/home/claude/904-request/blog/tools')
from PIL import Image
from playwright.sync_api import sync_playwright
import cover_unified as CU, reel_minimal as RM
R='/home/claude/904-request/'; SL='sangju'; V=sys.argv[1]; W='/home/claude/sj/w/'; M=f'/home/claude/904-media/{SL}/{V}/'; os.makedirs(M,exist_ok=True)
C='/home/claude/sj/crop/'; os.makedirs(C,exist_ok=True)
def crop(f,box,out):
    im=Image.open(W+f); w,h=im.size; im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h))).save(out,quality=95)
crop('r_sink.jpg',(0.0,0.06,1.0,0.81),C+'A.jpg'); crop('r_sink.jpg',(0.0,0.0,1.0,1.0),C+'R.jpg'); crop('r_light.jpg',(0.0,0.05,1.0,0.80),C+'B.jpg')
LOGO='file://'+R+'blog/assets/logo-line-white.png'
def cover_html(src,name):
    return f'''<html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body><div style="width:1080px;height:1080px;position:relative;overflow:hidden">
<img src="file://{src}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
<div style="position:absolute;left:0;right:0;bottom:0;height:230px;background:linear-gradient(transparent,rgba(0,0,0,.6))"></div>
<div style="position:absolute;left:56px;bottom:52px;color:#fff"><div style="font-family:Lora,serif;font-size:28px;letter-spacing:1px">after ..</div><div style="font-family:'Noto Sans CJK KR';font-weight:700;font-size:44px;margin-top:4px">{name}</div></div>
<img src="{LOGO}" style="position:absolute;right:48px;bottom:46px;width:130px"></div></body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1080})
    for k in 'AB':
        open('/tmp/c.html','w').write(cover_html(C+k+'.jpg','상주 욕실 리모델링')); pg.goto('file:///tmp/c.html'); pg.wait_for_timeout(300)
        pg.screenshot(path=f'{M}blog_cover_{k}.jpg',type='jpeg',quality=92)
    b.close()
CU.render([(C+'R.jpg','상주 욕실 리모델링','재건축 앞둔 집 · 가성비로 깔끔하게',C+'reel_cover.jpg','center 45%')])
if len(sys.argv)>2 and sys.argv[2]=='covers': sys.exit()
aft='<div style="font-family:Lora,serif;font-size:118px">after ..</div><div style="font-family:\'Noto Sans CJK KR\';font-weight:500;font-size:44px;margin-top:18px">세입자용 가성비 욕실 · 주방 · 베란다 · 현관</div>'
ph=lambda f,d,l='',z=0.04:{'t':'photo','src':W+f+'.jpg','d':d,'label':l,'zoom':z}
segs=[{'t':'photo','src':C+'reel_cover.jpg','d':1.8,'label':'','zoom':0.03}]
segs+=[ph(f,0.6,'before ..') for f in ['b_bath','b_kitchen','b_veranda','b_entry']]
segs+=[ph(f,0.8,'process ..') for f in ['p_bath_wp2','p_kitchen_laser','p_veranda_team','p_entry','p_util','p_kitchen_team','p_bath_laser','p_bath_team2','p_bath_clips2','p_bath_tiled','p_toilet','p_ceiling']]
segs+=[ph('r_wide',1.6,aft),ph('r_light',1.0),ph('r_sink',1.0),ph('r_close3',1.0),ph('a_kitchen2',1.0),ph('a_veranda',1.0),ph('a_entry',1.0),
{'t':'logo','d':1.2,'logo':'file://'+R+'blog/assets/90.4BATH_로고_투명_검정선(밝은배경용).png'}]
RM.build(segs,M+'reel.mp4',R+'blog/assets/endcard_light.png','/home/claude/sj/rt')
print('done')
