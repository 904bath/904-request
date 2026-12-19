import sys; sys.path.insert(0,'/home/claude/904-request/blog/tools'); sys.path.insert(0,'/home/claude/sangin')
import cover_unified as CU, reel_minimal as RM
from lib import *
RM.V=VID
SL=sys.argv[1]; M=MR+f'{SL}/{V}/'; os.makedirs(M,exist_ok=True)
def lab(en,ko): return f'<div style="font-family:Lora,serif;font-size:118px">{en}</div><div style="font-family:\'Noto Sans CJK KR\';font-weight:500;font-size:46px;margin-top:18px">{ko}</div>'
ph=lambda f,d,l='',z=0.04:{'t':'photo','src':W+f+'.jpg','d':d,'label':l,'zoom':z}
vd=lambda f,d,l='',sp=2,ss=0:{'t':'video','src':f+'.mp4','d':d,'label':l,'speed':sp,'ss':ss}
logo={'t':'logo','d':1.2,'logo':'file://'+R+'blog/assets/90.4BATH_로고_투명_검정선(밝은배경용).png'}
if SL=='sangin-1':
    CU.render([(W+'a_in_shower.jpg','상인자이 내욕실','거울장 자리, 타일을 공중에','/home/claude/sangin/reel_cover1.jpg','center 40%')])
    segs=[{'t':'photo','src':'/home/claude/sangin/reel_cover1.jpg','d':1.8,'label':'','zoom':0.03},
      ph('b_in',0.6,'before ..'),ph('wp_in1',0.6,'before ..'),ph('wp_in2',0.6,'before ..'),
      ph('laser_in',0.8,'process ..'),ph('tile_in1',0.8,'process ..'),ph('tile_in2',0.8,'process ..'),
      ph('float_in',1.3,lab('process ..','받칠 데 없는 타일, 띄워서 고정')),vd('in_cab',1.4,lab('process ..','거울장 위 라인 한 줄로'),1),
      ph('niche_in',0.8,'process ..'),ph('floor_in',0.8,'process ..'),ph('sill_in',0.8,'process ..'),ph('sani_in',0.8,'process ..'),
      ph('a_in_night',1.0,lab('process ..','케라폭시는 다 끝난 밤에')),
      ph('a_in_shower2',1.6,lab('after ..','600각 · 파티션 · 니치 · 공중 타일')),ph('a_in_niche',1.1),vd('in_niche',1.6,'',2,2),
      ph('in_hero',1.1),vd('in_corner',1.4,lab('','실리콘 최소화 · 졸리컷 모서리'),2),ph('a_in_night3',1.1),vd('in_shower',1.2,'',2),logo]
    out='reel.mp4'
else:
    CU.render([(W+'out_cov2.jpg','상인자이 외욕실','케라폭시는 다 끝난 밤에','/home/claude/sangin/reel_cover2.jpg','center 50%')])
    segs=[{'t':'photo','src':'/home/claude/sangin/reel_cover2.jpg','d':1.8,'label':'','zoom':0.03},
      ph('b_out',0.6,'before ..'),ph('b_entry',0.6,'before ..'),ph('b_kit',0.6,'before ..'),
      ph('wp_out',0.8,'process ..'),ph('tile_out1',0.8,'process ..'),
      ph('float_out',1.3,lab('process ..','거울장 자리, 타일을 공중에')),ph('float_out3',0.9,'process ..'),vd('out_float',1.4,lab('process ..','받침 빼고 라인 한 줄로'),1),
      ph('floor_out2',0.8,'process ..'),ph('meji_out',0.8,'process ..'),ph('p_entry',0.8,'process ..'),ph('p_bal',0.8,'process ..'),ph('p_kit',0.8,'process ..'),
      ph('a_out_day',1.0,lab('process ..','낮 — 줄눈 비어 있을 때')),ph('a_out3',1.3,lab('process ..','밤 — 케라폭시까지 끝')),
      ph('a_out_shower',1.6,lab('after ..','600각 · 욕조 조적 · 케라폭시')),vd('out_tub',1.6,'',2,0),ph('out_hero',1.1),vd('out_corner',1.2,'',2),
      ph('a_bal',1.0),ph('a_util',1.0),ph('a_kit',1.1),logo]
    out='reel.mp4'
RM.build(segs,M+out,R+'blog/assets/endcard_light.png',f'/home/claude/sangin/rt_{SL}')
print('done',sum(s['d'] for s in segs)+3.2)
