import re, json
R='/home/claude/904-request/'; SL='sangju'; V='12112215'
t=open('/home/claude/904-media/index.html').read()
i=t.index('<section id="gyeongju-villa">'); j=t.index('</section>',i)+10; sec=t[i:j]
sec=sec.replace('gyeongju-villa/12052230',f'{SL}/{V}').replace('gyeongju-villa',SL)
sec=re.sub(r'<h2>.*?</h2>','<h2>상주 · 재건축 앞둔 집 세입자용 가성비 욕실 + 주방 · 베란다 · 현관</h2>',sec,count=1)
cap='''이게 가성비 공사라고요? 🛁
상주 · 재건축 예정인 집, 세입자용 욕실

"깔끔하게, 대신 돈은 최대한 아껴서"
합리적인 가격으로 새 집처럼 — 돈 쓸 곳과 아낄 곳을 나눴어요.

✔ 방수는 액방 → 도막 1차 → 도막 2차 그대로, 방수재만 고마스로
✔ 도기 · 수전은 저렴하지만 깔끔한 제품으로
✔ 벽 타일 세로 시공으로 천장은 더 높게
✔ 배수구 쪽 사선 커팅으로 물빠짐까지
✔ 주방 벽 · 베란다 · 다용도실 · 현관 바닥도 같이

대구 팀이지만 상주도 다녀옵니다 🚗

90년대생의 요즘 공사 904
말이 통하는 젊은 시공팀 🙌

📝 시공 과정 블로그 https://blog.naver.com/904bath
🛁 우리 집 욕실 3D 견적요청서 (1분) https://904bath.github.io/904-request/customer/?from=insta
📍 네이버 플레이스 904BATH https://map.naver.com/p/entry/place/2018592692

💬 카카오톡 상담 http://pf.kakao.com/_xlxeVxmX/chat
📞 0507-1420-9904 · DM 환영

#상주욕실리모델링 #상주화장실리모델링 #상주인테리어 #가성비욕실 #세입자욕실 #욕실리모델링 #욕실인테리어 #그레이욕실 #욕실타일 #주방타일 #현관타일 #타일시공 #904bath'''
clip='''상주 재건축 앞둔 집, 세입자용 가성비 욕실 + 주방 · 베란다 · 현관 타일

재건축 전까지 세입자를 받을 집이라 "깔끔하게, 가성비 있게"가 목표였어요.
방수 공정(액방 → 도막 1차 → 도막 2차)은 그대로 지키고, 방수재는 아덱스 대신 고마스로, 도기 · 수전은 저렴하지만 깔끔한 제품으로 맞췄습니다.
욕실 1칸을 새로 하면서 주방 벽, 베란다 · 다용도실 · 현관 바닥까지 한 번에 정리했어요.
방수 → 타일 → 도기 · 천장 마감까지 90년대생 시공팀 90.4 BATH가 직접 했습니다.
욕실 벽 타일은 세로로 붙여 천장이 높아 보이게, 바닥은 배수구 쪽으로 사선 커팅해 물빠짐을 잡았어요.
베란다 · 다용도실은 기존 바닥 위로 덧방해서 철거 없이 깔끔하게 마무리했습니다.

대구 팀이지만 상주 등 근교도 시공해요.
3D 견적요청서 https://904bath.github.io/904-request/customer/?from=clip
시공 과정 블로그 https://blog.naver.com/904bath
네이버 플레이스 https://map.naver.com/p/entry/place/2018592692
카카오톡 상담 http://pf.kakao.com/_xlxeVxmX/chat
문의 0507-1420-9904

#상주욕실리모델링 #욕실리모델링 #그레이욕실 #타일시공 #904BATH'''
place='''[시공 사례] 상주 · 재건축 앞둔 집, 세입자용 가성비 욕실
"깔끔하게, 가성비 있게" — 방수 공정은 지키고 자재로 비용을 맞췄어요. 주방 · 베란다 · 현관 타일까지 한 번에 정리했습니다.
대구 근교(상주 등)도 상담 가능해요.
👉 3D 견적요청서 https://904bath.github.io/904-request/customer/?from=place
📝 시공 과정 블로그 https://blog.naver.com/904bath
💬 카카오톡 상담 http://pf.kakao.com/_xlxeVxmX/chat
📞 0507-1420-9904'''
for k,v in [('cap',cap),('clip',clip),('place',place)]:
    sec=re.sub(rf'(<textarea id="{k}-{SL}"[^>]*>).*?(</textarea>)',lambda m:m.group(1)+v+m.group(2),sec,count=1,flags=re.S)
assert 'gyeongju' not in sec and '경주' not in sec, re.findall('.{40}경주.{40}',sec)
if f'<section id="{SL}">' in t:
    a=t.index(f'<section id="{SL}">'); b=t.index('</section>',a)+10; t=t[:a]+sec+t[b:]
else:
    k=t.index('<section id="daegu-600-gray">'); t=t[:k]+sec+t[k:]
    li=f'<li><a href="#{SL}">상주 현장 · 욕실 + 주방 · 베란다 · 현관 · 다용도실 🆕</a> · <a href="../blog/{SL}/">블로그 글</a></li>'
    k=t.index('<li><a href="#daegu-600-gray">'); t=t[:k]+li+t[k:]
open('/home/claude/904-media/index.html','w').write(t)
json.dump({'v':V},open('/home/claude/904-media/version.json','w'))
print('ok')
