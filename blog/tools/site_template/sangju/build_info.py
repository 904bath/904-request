import sys, re, os, html, zipfile, shutil
sys.path.insert(0,'/home/claude/904-request/blog/tools')
from blog_footer import footer_parts, add_paste_kit
R='/home/claude/904-request/'; SL='tip-dutbang'; V=sys.argv[1]
SRC=R+'blog/sangju/12112215/'
D=R+f'blog/{SL}/{V}/'; os.makedirs(D,exist_ok=True)
pick=[(4,'덧방 전 베란다'),(12,'베란다 덧방 시공'),(13,'덧방 마친 베란다'),(2,'철거 후 욕실'),(7,'철거 후 도막 방수'),(8,'방수 마친 욕실 바닥'),(26,'철거 후 새로 한 욕실')]
for i,(n,a) in enumerate(pick,1): shutil.copy(f'{SRC}{n:02d}.jpg',f'{D}{i:02d}.jpg')
with zipfile.ZipFile(D+'blog_photos.zip','w') as z:
    for i in range(1,len(pick)+1): z.write(f'{D}{i:02d}.jpg',f'{i:02d}.jpg')
U=lambda i:f'<p style="text-align:center"><img src="https://904bath.github.io/904-request/blog/{SL}/{V}/{i:02d}.jpg" alt="{pick[i-1][1]}" style="max-width:100%"></p>'
I=lambda *ns:''.join(U(n) for n in ns)
E='<p><br></p>'; P=lambda t:f'<p>{t}</p>'
C=lambda t:f'<p style="text-align:center">{t}</p>'
Q=lambda t:f'<blockquote style="border-left:4px solid #1f1d1a;margin:18px 0;padding:10px 18px;background:#f6f5f2"><p style="text-align:center"><b>“ {t} ”</b></p></blockquote>'
HR='<hr style="border:0;border-top:1px solid #ccc;margin:26px 0">'
T=lambda n,t:f'<h3 style="text-align:center"><b>{n} {t}</b></h3>'
body=[C('대구 욕실리모델링 상담하다 보면 제일 많이 듣는 질문이 있어요.'),E,
Q('덧방으로 해도 돼요?<br>아니면 다 뜯어야 돼요?'),E,
C('안녕하세요.'),C('90년대생 시공팀, <b>90.4 BATH</b>입니다.'),E,
C('오늘은 정보 글이에요.'),C('덧방이랑 철거, 뭐가 다르고'),C('우리 집은 어느 쪽이 맞는지'),C('현장에서 직접 하는 사람 입장에서 정리해 볼게요.'),HR,
C('<b>📌 한 줄 요약</b>'),E,
C('<b>덧방</b> · 기존 타일 위에 새 타일을 붙이는 것'),C('<b>철거</b> · 기존 타일을 다 걷어내고 처음부터 하는 것'),E,
C('바닥 상태가 멀쩡하면 덧방,'),C('문제가 있으면 철거.'),C('기준은 생각보다 단순해요.'),HR,
T('01','덧방이 뭔가요?'),E,
C('기존 타일을 그대로 두고'),C('그 위에 새 타일을 한 겹 더 붙이는 방법이에요.'),E,
C('철거를 안 하니까'),C('<b>소음 · 먼지 · 폐기물</b>이 확 줄고'),C('그만큼 <b>비용 · 기간</b>도 줄어요.'),E,
C('욕실 기준으로 보통 <b>3~5일</b>.'),C('도기(변기 · 세면대)는 떼었다가 다시 붙여요.'),
I(1,2,3),C('▲ 상주 현장 베란다. 바닥 상태가 괜찮아서 철거 없이 덧방했어요.'),HR,
T('02','덧방, 이럴 때 괜찮아요'),E,
C('✔ 기존 타일이 <b>들뜨지 않고</b> 단단하게 붙어 있을 때'),C('✔ 물이 새거나 고이는 문제가 <b>없을 때</b>'),C('✔ 구조는 그대로 두고 <b>분위기만</b> 바꾸고 싶을 때'),E,
Q('덧방은 기존 바닥을 믿고 올리는 공사예요'),
C('그래서 밑에 있는 타일 상태가 제일 중요해요.'),C('들뜬 타일 위에 덧방하면'),C('새 타일도 같이 들떠요.'),HR,
T('03','철거는 뭐가 다른가요?'),E,
C('기존 타일을 전부 걷어내고'),C('바탕부터 다시 잡는 방법이에요.'),E,
C('바닥까지 철거하면 <b>방수를 새로</b> 해요.'),C('저희는 액방 → 도막 1차 → 도막 2차,'),C('세 번에 나눠서 올립니다.'),
I(4,5,6),C('▲ 철거 후 방수부터 다시 잡은 욕실'),E,
C('<b>철거 후 시공 기간</b>'),C('철거 1일 + 방수 2일'),C('+ 타일 1~2일 (파티션 있으면 3일)'),C('+ 천장 · 도기 1~2일'),E,
C('사람이 살고 있는 집이면 보양(먼지 막는 작업) 하루,'),C('줄눈을 케라폭시로 하면 하루가 더 붙어요.'),
I(7),HR,
T('04','철거, 이럴 땐 하는 게 맞아요'),E,
C('✔ 타일이 <b>들떠 있거나</b> 두드리면 속이 빈 소리가 날 때'),C('✔ 아래층으로 <b>물이 샌 적</b>이 있을 때'),C('✔ 욕조를 빼거나 배관 위치를 바꾸는 등 <b>구조를 바꿀 때</b>'),E,
Q('물 문제는 덧방으로 덮으면 안 됩니다'),
C('겉은 새것인데 속은 그대로라'),C('나중에 다시 뜯으면 비용이 두 번 들어요.'),HR,
T('05','이런 경우도 있어요'),E,
C('<b>욕조 자리만 철거</b>하는 경우'),C('방수층까지 뜯지 않아서'),C('액방은 빼고 <b>도막 방수만</b> 해요.'),E,
C('현장마다 상황이 달라서'),C('덧방 · 철거를 섞어서 하는 집도 많아요.'),C('상주 현장도 욕실은 새로, 베란다 · 다용도실은 덧방으로 했어요.'),HR,
C('<b>💬 자주 물어보세요</b>'),E,
C('<b>Q. 우리 집이 덧방 되는지 어떻게 알아요?</b>'),C('사진만으로는 정확히 말씀드리기 어려워요.'),C('현장에서 타일 들뜸 · 물 흔적을 직접 봐야 해요.'),C('방문 상담은 무료고, 대표가 직접 갑니다.'),E,
C('<b>Q. 욕실리모델링 비용은 얼마나 드나요?</b>'),C('덧방이냐 철거냐에 따라서도 달라지지만'),C('제일 크게 갈리는 건 고르시는 제품(타일 · 세면대 등)이에요.'),C('현장 보고 2차 견적을 드리고,'),C('특별한 경우 아니면 그 금액 그대로 진행합니다.'),E,
C('<b>Q. 덧방하면 방수는요?</b>'),C('덧방은 방수를 새로 하지 않아요.'),C('그래서 기존 방수가 멀쩡한지 먼저 봐야 하고,'),C('의심되면 철거를 권해 드려요.'),HR]
body+=[x.replace('<p>','<p style="text-align:center">').replace('<h3>','<h3 style="text-align:center">') for x in footer_parts(P,E)]
tags='#덧방 #욕실덧방 #욕실철거 #욕실리모델링 #욕실인테리어 #대구욕실리모델링 #욕실방수 #타일시공 #욕실리모델링비용 #구공사 #904BATH'
body+=[E,C('인스타그램에서 시공 영상도 보실 수 있어요 👉 <a href="https://www.instagram.com/904bath/">https://www.instagram.com/904bath/</a>'),E,P(tags)]
title='대구 욕실리모델링 | 덧방 vs 철거, 우리 집은 뭐가 맞을까? (현장 시공팀이 정리)'
tpl=open(R+'blog/sangju/index.html').read()
head=tpl[:tpl.index('<div class="paper">')]
head=re.sub(r'<a href="12112215/blog_photos.zip".*?</button>','',head,flags=re.S)
head=re.sub(r'<div class="how" style="background:#fff3a8.*?</div>','',head,count=1,flags=re.S)
head=re.sub(r'<div class="how" id="photos">.*$','',head,flags=re.S)
head=head.replace('상주 현장','덧방 vs 철거 (정보 글)').replace('"12112215"',f'"{V}"').replace('#sangju','')
head=re.sub(r'<a [^>]*904-media[^>]*>.*?</a>','',head,flags=re.S)
tail=tpl[tpl.index('<script>\nasync function cp'):]
tail=tail[:tail.index('</script>')+9]+'</body></html>'
page=head+f'<div class="paper"><div class="ttl" id="title">{html.escape(title)}</div><div id="post">{"".join(body)}</div>\n<div id="tags" style="display:none">{html.escape(tags)}</div></div>\n'+tail
page=add_paste_kit(page,V,len(pick),video_url=None) if 'video_url' in add_paste_kit.__code__.co_varnames else add_paste_kit(page,V,len(pick))
open(R+f'blog/{SL}/index.html','w').write(page); open(R+f'blog/{SL}/version.json','w').write('{"v": "%s"}'%V)
print('ok', 'sangju' in head, head.count('12112215'))
