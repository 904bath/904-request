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
    segs=[{'t':'photo','src':'/home/claude/sangin/reel_cover1.jpg','d':2.4,'label':'','zoom':0.03},
      ph('b_in',1.3,'before ..'),ph('wp_in1',1.3,'before ..'),ph('wp_in2',1.2,'before ..'),
      ph('laser_in',1.6,lab('process ..','레이저로 첫 줄부터')),ph('tile_in1',1.5,'process ..'),ph('tile_in2',1.5,'process ..'),
      ph('float_in',2.4,lab('process ..','받칠 데 없는 타일, 띄워서 고정')),vd('in_cab',3.0,lab('process ..','거울장 위 라인 한 줄로'),1),
      ph('niche_in',1.8,lab('process ..','창 막은 자리에 샴푸선반')),ph('floor_in',1.6,'process ..'),ph('sill_in',1.4,'process ..'),ph('sani_in',1.6,'process ..'),
      ph('in_night_c',2.2,lab('process ..','케라폭시는 다 끝난 밤에')),
      ph('a_in_shower2',2.6,lab('after ..','600각 · 파티션 · 샴푸선반 · 공중 타일')),vd('in_shower',5.0,'',1,0),ph('a_in_niche',2.0),vd('in_niche',6.0,lab('','샴푸선반 모서리 졸리컷'),1,1),
      ph('in_hero',2.0),vd('in_corner',5.0,lab('','실리콘 최소화 · 졸리컷 모서리'),1),ph('in_hero2',2.0),vd('in_nicheA',4.0,'',1,0),ph('in_light_c',2.2),logo]
    out='reel.mp4'
else:
    CU.render([(W+'out_cov2.jpg','상인자이 외욕실','케라폭시는 다 끝난 밤에','/home/claude/sangin/reel_cover2.jpg','center 50%')])
    segs=[{'t':'photo','src':'/home/claude/sangin/reel_cover2.jpg','d':2.4,'label':'','zoom':0.03},
      ph('b_out',1.3,'before ..'),ph('wp_out',1.3,'before ..'),ph('b_kit',1.2,'before ..'),
      ph('tile_out1',1.6,lab('process ..','레이저 맞춰 벽부터')),
      ph('float_out',2.6,lab('process ..','거울장 자리, 타일을 공중에')),ph('float_out2',1.6,'process ..'),ph('float_out3',1.8,lab('process ..','받침 빼면')),vd('out_float',3.9,lab('after ..','라인 한 줄로'),1),
      ph('floor_out2',1.8,lab('process ..','욕조 조적 · 치마 한 장')),ph('meji_out',1.6,'process ..'),ph('p_util',1.4,'process ..'),ph('p_bal',1.4,'process ..'),ph('p_kit',1.6,'process ..'),
      ph('out_day_c',2.2,lab('12.17 낮','줄눈 비어 있을 때')),ph('out_night_c',2.6,lab('같은 날 밤','다 끝난 뒤 케라폭시')),
      ph('a_out_shower',2.6,lab('after ..','600각 · 욕조 조적 · 케라폭시')),vd('out_tub',7.0,'',1,0),ph('out_hero',2.0),vd('out_corner',4.2,lab('','젠다이 모서리 졸리컷'),1),
      vd('out_shower',5.0,'',1,0),ph('out_cov2',2.0),ph('a_util',1.8,lab('after ..','세탁실')),ph('a_bal',1.8,lab('after ..','안방 발코니')),vd('kitchen',5.0,lab('after ..','주방 벽'),1),logo]
    out='reel.mp4'
RM.build(segs,M+out,R+'blog/assets/endcard_light.png',f'/home/claude/sangin/rt_{SL}')
print('done',sum(s['d'] for s in segs)+3.2)
