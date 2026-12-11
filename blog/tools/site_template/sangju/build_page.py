import re, json
R='/home/claude/904-request/'; SL='sangju'; V='12111500'
t=open(R+'media/index.html').read()
i=t.index('<section id="gyeongju-villa">'); j=t.index('</section>',i)+10; sec=t[i:j]
sec=sec.replace('gyeongju-villa/12052230',f'{SL}/{V}').replace('gyeongju-villa',SL)
sec=re.sub(r'<h2>.*?</h2>','<h2>상주 현장 · 욕실 + 주방 · 베란다 · 현관 · 다용도실</h2>',sec,count=1)
cap='''상주 욕실 + 주방 · 베란다 · 현관 · 다용도실 🛁

욕실 하나 하면서 집 안 타일까지 한 번에 정리했어요.
방수부터 타일, 마감까지 저희 팀이 직접 했습니다.

✔ 욕실은 액체방수 → 도막 방수 먼저
✔ 벽 타일 세로 시공으로 천장은 더 높게
✔ 배수구 쪽 사선 커팅으로 물빠짐까지
✔ 주방 벽 · 베란다 · 다용도실 · 현관 바닥도 같이

대구 팀이지만 상주도 다녀옵니다 🚗

90년대생의 요즘 공사 904
말이 통하는 젊은 시공팀 🙌

📝 시공 과정 블로그 https://blog.naver.com/904bath
🛁 우리 집 욕실 3D 견적요청서 (1분) https://904bath.github.io/904-request/customer/?from=insta
📍 네이버 플레이스 904BATH https://map.naver.com/p/entry/place/2018592692

상담은 편하게, 시공은 확실하게
📞 010-9459-9904 · DM 환영

#상주욕실리모델링 #상주화장실리모델링 #상주인테리어 #욕실리모델링 #욕실인테리어 #그레이욕실 #욕실타일 #주방타일 #현관타일 #타일시공 #904bath'''
clip='''상주 욕실 + 주방 · 베란다 · 현관 · 다용도실 타일 시공

욕실 1칸을 새로 하면서 주방 벽, 베란다 · 다용도실 · 현관 바닥까지 한 번에 정리했어요.
방수 → 타일 → 도기 · 천장 마감까지 90년대생 시공팀 90.4 BATH가 직접 했습니다.
욕실 벽 타일은 세로로 붙여 천장이 높아 보이게, 바닥은 배수구 쪽으로 사선 커팅해 물빠짐을 잡았어요.
베란다 · 다용도실은 기존 바닥 위로 덧방해서 철거 없이 깔끔하게 마무리했습니다.

대구 팀이지만 상주 등 근교도 시공해요.
3D 견적요청서 https://904bath.github.io/904-request/customer/?from=clip
시공 과정 블로그 https://blog.naver.com/904bath
네이버 플레이스 https://map.naver.com/p/entry/place/2018592692
문의 010-9459-9904

#상주욕실리모델링 #욕실리모델링 #그레이욕실 #타일시공 #904BATH'''
place='''[시공 사례] 상주 욕실 + 주방 · 베란다 · 현관 · 다용도실
욕실 하나 하면서 집 안 타일까지 한 번에 정리했어요. 방수부터 마감까지 저희 팀이 직접 합니다.
대구 근교(상주 등)도 상담 가능해요.
👉 3D 견적요청서 https://904bath.github.io/904-request/customer/?from=place
📝 시공 과정 블로그 https://blog.naver.com/904bath
📞 010-9459-9904'''
for k,v in [('cap',cap),('clip',clip),('place',place)]:
    sec=re.sub(rf'(<textarea id="{k}-{SL}"[^>]*>).*?(</textarea>)',lambda m:m.group(1)+v+m.group(2),sec,count=1,flags=re.S)
assert 'gyeongju' not in sec and '경주' not in sec, re.findall('.{40}경주.{40}',sec)
if f'<section id="{SL}">' in t:
    a=t.index(f'<section id="{SL}">'); b=t.index('</section>',a)+10; t=t[:a]+sec+t[b:]
else:
    k=t.index('<section id="daegu-600-gray">'); t=t[:k]+sec+t[k:]
    li=f'<li><a href="#{SL}">상주 현장 · 욕실 + 주방 · 베란다 · 현관 · 다용도실 🆕</a> · <a href="../blog/{SL}/">블로그 글</a></li>'
    k=t.index('<li><a href="#daegu-600-gray">'); t=t[:k]+li+t[k:]
open(R+'media/index.html','w').write(t)
json.dump({'v':V},open(R+'media/version.json','w'))
print('ok')
