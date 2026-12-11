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
C=lambda t:f'<p style="text-align:center">{t}</p>'
Q=lambda t:f'<blockquote style="border-left:4px solid #1f1d1a;margin:18px 0;padding:10px 18px;background:#f6f5f2"><p style="text-align:center"><b>“ {t} ”</b></p></blockquote>'
HR='<hr style="border:0;border-top:1px solid #ccc;margin:26px 0">'
T=lambda n,t:f'<h3 style="text-align:center"><b>{n} {t}</b></h3>'
body=[C('상주 욕실리모델링 현장 후기입니다.'),E,
C('안녕하세요.'),C('90년대생 시공팀, <b>90.4 BATH</b>입니다.'),E,
Q('재건축 들어가기 전까지 세 놓을 집이에요.<br>깔끔하게, 대신 돈은 최대한 아껴서요.'),E,
C('이번 상주 현장 집주인분 요청, 한 줄로 줄이면 이거였어요.'),
C('재건축이 예정된 집이라'),C('비싸게 고칠 이유는 없고,'),C('그렇다고 세입자분이 보기에 허름하면 안 되고.'),E,
C('그래서 이번 현장 목표는 딱 하나였습니다.'),E,
Q('합리적인 가격으로, 새 집처럼 보이게'),
I('r_wide'),HR,
C('<b>📍 현장 정보</b>'),
C('지역 · 경북 상주'),C('공간 · 욕실 1칸 + 주방 벽 · 베란다 · 다용도실 · 현관'),C('포인트 · 세입자용 가성비 리모델링'),HR,
C('<b>💡 비용은 이렇게 아꼈어요</b>'),E,
C('<b>① 공정은 그대로, 자재로 조절</b>'),C('방수 순서는 손대지 않았어요.'),C('방수재만 아덱스 → 고마스로 바꿨습니다.'),E,
C('<b>② 도기 · 수전은 가성비 제품</b>'),C('비싼 브랜드 대신'),C('저렴하지만 깔끔한 걸로 하나하나 맞췄어요.'),E,
C('<b>③ 상태 좋은 바닥은 덧방</b>'),C('베란다 · 다용도실은 철거 없이 위에 바로.'),C('철거비 · 폐기물 · 기간이 줄어요.'),E,
C('<b>④ 집 안 타일을 한 번에</b>'),C('욕실 · 주방 · 베란다 · 현관을 한 팀이 같이 하니'),C('따로 부르는 것보다 일정도 비용도 덜 들어요.'),HR,
T('01','시공 전'),E,
C('욕실은 기존 마감을 다 걷어낸 상태.'),C('주방 벽, 베란다, 다용도실, 현관은'),C('오래된 타일과 장판이 그대로였어요.'),
I('b_bath','b_kitchen','b_veranda','b_util','b_entry'),HR,
T('02','욕실 방수'),E,
Q('가성비 공사라도 방수는 안 아낍니다'),
C('세 놓는 집에서 누수 나면'),C('그게 제일 큰 돈이거든요.'),E,
C('액방 → 도막 1차 → 도막 2차.'),C('순서는 평소랑 똑같이 갔고,'),C('방수재만 <b>고마스</b>로 바꿔서 비용을 낮췄어요.'),
I('p_bath_wp2','p_bath_wp3'),HR,
T('03','주방 벽 타일'),E,
C('레이저로 수평 · 수직부터 잡고 시작.'),C('첫 줄이 반듯해야 끝까지 줄눈이 맞아요.'),C('이음새마다 평탄클립 끼워서 단차도 잡았습니다.'),
I('p_kitchen_laser','p_kitchen','a_kitchen2'),HR,
T('04','베란다 · 다용도실'),E,
C('바닥 상태가 괜찮아서 <b>덧방</b>으로 갔어요.'),C('철거를 안 하니 소음 · 먼지도 없고'),C('비용이랑 기간이 확 줄어듭니다.'),E,
C('다용도실은 배수구 쪽으로 사선 커팅.'),C('물이 고이지 않게요.'),
I('p_veranda_team','a_veranda','p_util','p_util_done'),HR,
T('05','현관'),E,
C('낡은 장판 걷어내고 큰 타일로.'),C('줄눈이 적어서 좁은 현관이 넓어 보여요.'),
I('p_entry','p_entry_laser','a_entry'),HR,
T('06','욕실 타일'),E,
C('밝은 그레이 타일을 세로로 길게.'),C('천장이 높아 보이고, 좁은 욕실이 덜 답답해요.'),E,
C('바닥은 배수구 방향으로 사선 커팅해서'),C('물 빠짐까지 잡았습니다.'),
I('p_bath_laser','p_bath_team','p_bath_team2','p_bath_clips2','p_bath_tiled'),HR,
T('07','도기 · 마감'),E,
C('도기 · 수전 · 악세사리는'),C('<b>저렴하지만 깔끔한 제품</b>으로 골랐어요.'),C('세입자분이 쓰기 편하고, 관리 쉬운 걸로요.'),E,
C('수평 맞춰 도기 앉히고, 천장 · 매립등까지 마무리.'),
I('p_toilet','p_ceiling'),HR,
T('08','완성'),E,
Q('이게 가성비 공사라고요?'),
C('완성 사진 보시면 아실 거예요.'),C('슬라이드바 샤워기, 코너 선반,'),C('거울장 아래 간접조명까지.'),E,
C('비싼 자재 없이도'),C('<b>새 집 욕실처럼</b> 나옵니다.'),
I('r_wide2','r_close1','r_sink','r_light','r_close3'),HR,
C('<b>💬 자주 물어보세요</b>'),E,
C('<b>Q. 세 놓을 집인데 저렴하게도 되나요?</b>'),
C('네, 이번 현장이 딱 그 경우예요.'),C('방수처럼 빼면 안 되는 건 지키고,'),C('자재를 가성비 제품으로 맞추면 꽤 줄어요.'),C('예산 말씀해 주시면 거기에 맞춰 골라 드려요.'),E,
C('<b>Q. 욕실리모델링 비용은 얼마나 드나요?</b>'),
C('제일 크게 갈리는 건 고르시는 제품(타일 · 세면대 등)이에요.'),C('현장 변수는 미팅 때 미리 보고 2차 견적에 넣고,'),C('특별한 경우 아니면 그 금액 그대로 진행합니다.'),E,
C('<b>Q. 상주도 와요?</b>'),
C('네, 대구 팀이지만 상주 · 구미 · 김천도 갑니다.'),C('먼 곳은 상담 때 미리 말씀드려요.'),E,
C('<b>Q. 덧방해도 괜찮나요?</b>'),
C('기존 바닥이 들뜨지 않고 멀쩡하면 괜찮아요.'),C('현장 보고 판단해 드립니다.'),HR]
body+=[x.replace('<p>','<p style="text-align:center">').replace('<h3>','<h3 style="text-align:center">') for x in footer_parts(P,E)]
body+=[E,C('인스타그램에서 영상으로도 보실 수 있어요 👉 <a href="https://www.instagram.com/904bath/">@904bath</a>'),E,P(tags)]
title='상주 욕실리모델링 | 합리적인 가격으로 새 집처럼, 세입자용 가성비 욕실 · 주방 · 현관 타일'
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
page=add_paste_kit(page,V,len(seq),video_url=f'https://904bath.github.io/904-media/{SL}/{V}/reel.mp4')
open(R+f'blog/{SL}/index.html','w').write(page); open(R+f'blog/{SL}/version.json','w').write('{"v": "%s"}'%V)
print('ok',len(seq))
