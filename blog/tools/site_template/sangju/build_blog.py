import sys, re, os, html, zipfile
sys.path.insert(0,'/home/claude/904-request/blog/tools')
from blog_footer import footer_parts, add_paste_kit
from PIL import Image
R='/home/claude/904-request/'; SL='sangju'; V=sys.argv[1]; W='/home/claude/sj/w/'
D=R+f'blog/{SL}/{V}/'; os.makedirs(D,exist_ok=True)
seq=[('r_wide','상주 욕실 완성'),
('b_bath','시공 전 욕실'),('b_kitchen','시공 전 주방 벽'),('b_veranda','시공 전 베란다'),('b_util','시공 전 다용도실'),('b_entry','시공 전 현관'),
('p_bath_wp2','욕실 도막 방수'),('p_bath_wp3','방수 마친 욕실 바닥'),
('p_kitchen_laser','주방 벽 레이저 기준선'),('p_kitchen','주방 벽 타일 평탄클립'),('a_kitchen2','주방 벽 타일 완성'),
('p_veranda_team','베란다 덧방 시공'),('a_veranda','베란다 바닥 완성'),('p_util','다용도실 바닥 시공'),('p_util_done','다용도실 바닥'),
('p_entry','현관 바닥 시공'),('p_entry_laser','현관 레이저 기준선'),('a_entry','현관 바닥 완성'),
('p_bath_laser','욕실 벽 레이저 기준선'),('p_bath_team','욕실 벽 타일 시공'),('p_bath_team2','욕실 바닥 타일 시공'),('p_bath_clips2','욕실 평탄클립'),('p_bath_tiled','욕실 타일 마감'),
('p_toilet','도기 설치'),('p_ceiling','천장 마감'),
('r_wide2','욕실 완성'),('r_close1','샤워 공간 · 세면대'),('r_sink','세면대 · 슬라이드바 샤워기'),('r_light','거울장 간접조명'),('r_close3','욕실 완성')]
for i,(f,a) in enumerate(seq,1):
    im=Image.open(W+f+'.jpg'); im.thumbnail((1600,1600),Image.LANCZOS); im.save(f'{D}{i:02d}.jpg',quality=88)
with zipfile.ZipFile(D+'blog_photos.zip','w') as z:
    for i in range(1,len(seq)+1): z.write(f'{D}{i:02d}.jpg',f'{i:02d}.jpg')
N={f:i for i,(f,a) in enumerate(seq,1)}
U=lambda f:f'<p style="text-align:center"><img src="https://904bath.github.io/904-request/blog/{SL}/{V}/{N[f]:02d}.jpg" alt="{seq[N[f]-1][1]}" style="max-width:100%"></p>'
P=lambda t:f'<p>{t}</p>'; H=lambda t:f'<h3><b>{t}</b></h3>'; E='<p><br></p>'
I=lambda *fs:''.join(U(f) for f in fs)
tags='#상주욕실리모델링 #상주화장실리모델링 #상주인테리어 #욕실리모델링 #욕실인테리어 #그레이욕실 #욕실타일 #주방타일 #베란다타일 #현관타일 #덧방 #가성비욕실 #세입자욕실 #월세집수리 #타일시공 #대구욕실리모델링 #구공사 #904BATH'
body=[P('상주 욕실리모델링 알아보고 계신다면, 실제 시공 과정부터 보시는 게 제일 정확해요.'),E,
P('안녕하세요, <b>90년대생의 요즘 공사, 90.4 BATH</b>입니다.'),
P('말이 통하는 젊은 시공팀이 방수부터 타일, 마감까지 직접 해요.'),E,
P('오늘은 <b>상주</b> 현장이에요. <b>욕실 1칸</b>을 새로 하면서 <b>주방 벽 · 베란다 · 다용도실 · 현관</b>까지 집 안 타일을 한 번에 정리했습니다.'),E,
P('이번 현장은 조금 특별했어요. <b>재건축을 앞둔 집</b>인데, 그 전까지 <b>세입자를 받기 위해</b> 고치는 공사였거든요.'),
P('그래서 집주인분 요청은 딱 두 가지였어요. <b>최대한 깔끔하게, 그리고 가성비 있게.</b>'),
P('비싼 자재로 도배하는 대신, 돈을 써야 할 곳과 아낄 곳을 나눠서 맞췄습니다.'),
P('대구 팀이지만 상주까지 직접 다녀왔어요.'),I('r_wide'),E,
P('✔ 이런 분들께 도움이 될 거예요'),
P('· 세를 놓거나 매매 전에 욕실을 깔끔하게 정리하고 싶은 분'),
P('· 큰돈 들이지 않고 가성비 있게 욕실리모델링 하고 싶은 분'),
P('· 욕실 공사하면서 주방 · 베란다 · 현관 타일도 같이 정리하고 싶은 분'),
P('· 상주 · 구미 · 김천 등 대구 근교에서 욕실 인테리어 업체를 찾는 분'),E,
H('1. 시공 전'),
P('욕실은 기존 마감을 걷어낸 상태였고, 주방 벽 · 베란다 · 다용도실 · 현관은 오래된 타일과 장판이 그대로였어요.'),
I('b_bath','b_kitchen','b_veranda','b_util','b_entry'),E,
H('2. 욕실 방수'),
P('욕실은 타일보다 방수가 먼저예요. 가성비 공사라도 여기는 아끼지 않았어요. 액방 → 도막 1차 → 도막 2차, 순서는 그대로 지켰습니다.'),
P('대신 방수재는 아덱스 대신 <b>고마스</b>를 써서 비용 부담을 줄였어요. 공정을 빼는 게 아니라 자재로 조절한 거예요.'),
P('바닥은 물론 벽 아래쪽까지 올려 발라서 물이 새어 나갈 틈을 막아요.'),I('p_bath_wp2','p_bath_wp3'),E,
H('3. 주방 벽 타일'),
P('주방 벽은 레이저로 수평 · 수직 기준선을 먼저 잡고 시작했어요. 첫 줄이 반듯해야 나머지 줄눈이 전부 맞아떨어집니다.'),
P('이음새마다 평탄클립을 끼워 높이 차이(단차) 없이 붙였어요.'),I('p_kitchen_laser','p_kitchen','a_kitchen2'),E,
H('4. 베란다 · 다용도실 바닥'),
P('베란다와 다용도실은 기존 바닥 상태가 괜찮아서 철거 없이 그 위로 덧방했어요. 철거가 없으니 소음 · 먼지 · 기간이 확 줄어듭니다.'),
P('다용도실은 배수구 쪽으로 사선 커팅을 넣어 물이 잘 빠지게 했어요.'),I('p_veranda_team','a_veranda','p_util','p_util_done'),E,
H('5. 현관 바닥'),
P('현관은 낡은 장판을 걷어내고 큰 타일로 줄눈을 최소화했어요. 여기도 레이저로 기준을 잡고 평탄클립으로 단차를 맞췄습니다.'),
I('p_entry','p_entry_laser','a_entry'),E,
H('6. 욕실 벽 · 바닥 타일'),
P('욕실 벽은 밝은 그레이 타일을 세로로 길게 붙여 천장이 높아 보이게 했어요.'),
P('바닥은 배수구 쪽으로 사선 커팅해서 물이 한쪽으로 잘 모이게 잡았습니다.'),
I('p_bath_laser','p_bath_team','p_bath_team2','p_bath_clips2','p_bath_tiled'),E,
H('7. 도기 · 천장 마감'),
P('도기 · 수전 · 악세사리도 가성비에 맞춰, 저렴하지만 깔끔한 제품으로 골랐어요. 세입자분이 쓰기 편하고 관리 쉬운 것 위주로요.'),
P('수평계로 도기 수평을 맞춰 설치하고, 천장과 매립등까지 마감했어요.'),I('p_toilet','p_ceiling'),E,
H('8. 완성'),
P('벽 · 바닥 모두 차분한 그레이 톤으로 정리됐어요. 슬라이드바 샤워기와 코너 선반, 거울장 아래 간접조명까지 — 가성비 공사라도 보기엔 새 집 욕실 같죠.'),
I('r_wide2','r_close1','r_sink','r_light','r_close3'),E,
H('자주 물어보시는 것'),
P('<b>Q. 세놓을 집인데, 저렴하게도 할 수 있나요?</b>'),
P('A. 네, 이번 현장이 딱 그 경우예요. 방수처럼 빼면 안 되는 공정은 지키고, 방수재 · 도기 · 수전 같은 자재를 가성비 제품으로 맞추면 비용을 꽤 줄일 수 있어요. 상담 때 예산 말씀해 주시면 거기에 맞춰 골라 드려요.'),E,
P('<b>Q. 상주도 시공 되나요?</b>'),
P('A. 네, 대구 팀이지만 상주 · 구미 · 김천 등 근교도 직접 갑니다. 거리가 먼 곳은 상담 때 미리 안내드려요.'),E,
P('<b>Q. 욕실 하면서 주방 · 베란다 · 현관도 같이 되나요?</b>'),
P('A. 네, 한 팀이 같이 들어가면 일정이 한 번에 끝나서 훨씬 편해요. 이번 현장도 욕실과 다른 공간 타일을 같이 진행했습니다.'),E,
P('<b>Q. 기존 타일 위에 덧방해도 괜찮나요?</b>'),
P('A. 기존 바닥이 들뜨지 않고 상태가 괜찮으면 가능해요. 상태는 현장을 보고 판단합니다.'),E,
P('<b>Q. 욕실리모델링 비용은 얼마나 드나요?</b>'),
P('A. 고르시는 타일 · 세면대 같은 제품에 따라 가장 크게 달라져요. 현장 변수는 미팅 때 미리 확인해서 2차 견적에 담고, 특별한 경우가 아니면 그 금액 그대로 진행합니다.'),E]
body+=footer_parts(P,E)
body+=[E,P('인스타그램에서 영상으로도 보실 수 있어요 👉 <a href="https://www.instagram.com/904bath/">@904bath</a>'),E,P(tags)]
title='상주 욕실리모델링 | 재건축 앞둔 집, 세입자용 가성비 욕실 · 주방 · 베란다 · 현관 타일 시공'
tpl=open(R+'blog/gyeongju-villa/index.html').read()
head=tpl[:tpl.index('<div class="paper">')]
head=re.sub(r'<a href="12052230/blog_photos.zip".*?</button>','',head,flags=re.S)
head=re.sub(r'<div class="how" style="background:#fff3a8.*?</div>','',head,count=1,flags=re.S)
head=re.sub(r'<div class="how" id="photos">.*$','',head,flags=re.S)
head=head.replace('경주 빌라','상주 현장').replace('"12052230"',f'"{V}"').replace('#gyeongju-villa',f'#{SL}')
assert 'gyeongju' not in head, head[-500:]
tail=tpl[tpl.index('<script>\nasync function cp'):]
tail=tail[:tail.index('</script>')+9]+'</body></html>'
page=head+f'<div class="paper"><div class="ttl" id="title">{html.escape(title)}</div><div id="post">{"".join(body)}</div>\n<div id="tags" style="display:none">{html.escape(tags)}</div></div>\n'+tail
page=add_paste_kit(page,V,len(seq),video_url=f'../../media/{SL}/{V}/reel.mp4')
open(R+f'blog/{SL}/index.html','w').write(page); open(R+f'blog/{SL}/version.json','w').write('{"v": "%s"}'%V)
print('ok',len(seq))
