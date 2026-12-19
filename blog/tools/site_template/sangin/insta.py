import sys; sys.path.insert(0,'/home/claude/904-request/blog/tools'); sys.path.insert(0,'/home/claude/sangin')
import insta_minimal as IM
from lib import *
from PIL import Image
SL=sys.argv[1]; M=MR+f'{SL}/{V}/'; F='file://'+W
N=15
if SL=='sangin-1':
    sl=[IM.cover(F+'a_in_shower.jpg','상인자이 내욕실','거울장 자리, 타일을 공중에','center 40%'),
        IM.ba(F+'b_in.jpg',F+'a_in_shower2.jpg',2,N,'내욕실','center 50%','center 35%')]
    L=[('wp_in1','process ..','액방 → 도막 1차 → 도막 2차'),('laser_in','process ..','레이저로 첫 줄부터'),('tile_in2','process ..','파티션 · 샴푸선반 자리'),
       ('float_in','process ..','받칠 데 없는 타일, 띄워서 고정'),('niche_in','process ..','창 막은 자리에 샴푸선반'),('floor_in','process ..','바닥 600각 · 트렌치 유가'),
       ('in_night_c','process ..','케라폭시는 다 끝난 밤에'),('in_hero','after ..','파티션 · 샴푸선반 · 거울장','center 40%'),('a_in_niche','after ..','졸리컷 샴푸선반'),('in_hero2','after ..','샴푸선반 · 거울장'),
       ('a_in_shower2','after ..','샤워 공간','center 40%'),('in_light_c','after ..','거울장 아래 간접조명')]
else:
    sl=[IM.cover(F+'out_cov2.jpg','상인자이 외욕실','케라폭시는 다 끝난 밤에','center 50%'),
        IM.ba(F+'b_out.jpg',F+'a_out_shower.jpg',2,N,'외욕실','center 50%','center 40%')]
    L=[('float_out','process ..','거울장 자리, 타일을 공중에','center 40%'),('float_out3','process ..','받침 빼고 한 줄로'),('floor_out2','process ..','욕조 조적 · 치마 한 장'),
       ('out_day_c','process ..','낮 — 줄눈 비어 있을 때'),('out_night_c','process ..','밤 — 케라폭시까지 끝'),
       ('out_cov2','after ..','외욕실','center 50%'),('p_util','process ..','세탁실 바닥 작업'),('a_util','after ..','세탁실 바닥'),
       ('a_bal','after ..','안방 발코니'),('out_hero','after ..','거울장 · 간접조명'),('p_kit','process ..','주방 미드웨이'),('a_kit','after ..','주방 벽','center 45%')]
for i,t in enumerate(L,3): sl.append(IM.photo(F+t[0]+'.jpg',i,N,t[1],t[2],*(t[3:] or ['center'])))
sl.append('END')
assert len(sl)==N,len(sl)
tmp=f'/home/claude/sangin/insta_{SL}'; shutil.rmtree(tmp,ignore_errors=True)
IM.render(sl,tmp,R+'blog/assets/endcard_insta_light.jpg')
for f in sorted(os.listdir(tmp)): shutil.copy(f'{tmp}/{f}',f'{M}insta_{f}')
with zipfile.ZipFile(M+'insta_all.zip','w') as z:
    for f in sorted(os.listdir(tmp)): z.write(f'{tmp}/{f}',f'904_{SL}_{f}')
ims=[Image.open(f'{tmp}/{f}') for f in sorted(os.listdir(tmp))]
s=Image.new('RGB',(5*216,3*270),'white')
for i,im in enumerate(ims): s.paste(im.resize((216,270)),((i%5)*216,(i//5)*270))
s.save(f'/home/claude/sangin/sheet_{SL}.jpg',quality=85); print('ok',len(ims))
