import sys; sys.path.insert(0,'/home/claude/904-request/blog/tools'); sys.path.insert(0,'/home/claude/sangin')
import reel_minimal as RM
from lib import *
RM.V=VID
M=MR+f'sangin-clips/{V}/'; os.makedirs(M,exist_ok=True)
def lab(en,ko): return f'<div style="font-family:Lora,serif;font-size:110px">{en}</div><div style="font-family:\'Noto Sans CJK KR\';font-weight:500;font-size:46px;margin-top:18px">{ko}</div>'
ph=lambda f,d,l='',z=0.04:{'t':'photo','src':W+f+'.jpg','d':d,'label':l,'zoom':z}
vd=lambda f,d,l='',sp=1,ss=0:{'t':'video','src':f+'.mp4','d':d,'label':l,'speed':sp,'ss':ss}
logo={'t':'logo','d':1.0,'logo':'file://'+R+'blog/assets/90.4BATH_로고_투명_검정선(밝은배경용).png'}
C={'float':[ph('float_out',1.8,lab('process ..','받칠 데 없는 타일, 띄워서 고정')),ph('float_in',1.2,lab('process ..','내욕실도 똑같이')),ph('float_out3',1.0,lab('process ..','받침 빼면')),
            vd('out_float',2.6,lab('after ..','거울장 위 라인 한 줄로')),vd('in_cab',2.2),logo],
   'jolly':[vd('in_niche',3.4,lab('detail ..','니치 모서리, 졸리컷'),1,1),vd('in_corner',2.6,lab('detail ..','실리콘 최소화 모서리'),1),vd('out_corner',2.4,lab('detail ..','젠다이 모서리'),1,0.5),ph('a_in_niche',1.2),logo],
   'night':[ph('out_day_c',1.6,lab('12.17 낮','줄눈 비어 있을 때')),ph('sani_in',1.3,lab('process ..','다른 공정이 계속 이어지는 중')),ph('out_night_c',1.7,lab('같은 날 밤','다 끝난 뒤 케라폭시')),
            ph('in_night_c',1.5,lab('process ..','아무도 안 다닐 때 양생')),ph('out_hero',1.2),ph('in_hero',1.2),logo]}
for k in sys.argv[1:]:
    RM.build(C[k],M+f'clip_{k}.mp4',R+'blog/assets/endcard_light.png',f'/home/claude/sangin/ct_{k}')
    print(k,sum(s['d'] for s in C[k])+3.2)
