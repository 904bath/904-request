"""실시간 공사현황 공유 — 블로그 붙여넣기 페이지 (why-904 페이지 틀 재사용). python3 live_share_blog.py <ver>"""
import sys, re, os, sys as _s
_s.path.insert(0, os.path.dirname(__file__))
from blog_footer import footer_parts
V = sys.argv[1]; B = os.path.join(os.path.dirname(__file__), '..')
U = f'https://904bath.github.io/904-request/blog/live-share/{V}/'
P = lambda t: f'<p>{t}</p>'; H = lambda t: f'<h3><b>{t}</b></h3>'; E = '<p><br></p>'
I = lambda n, a: f'<p style="text-align:center"><img src="{U}{n:02d}.jpg" alt="{a}" style="max-width:100%"></p>'
DEMO = 'https://904bath.github.io/904-schedule/c.html?k=demo'
body = [I(1, '우리 집 공사, 폰으로 보세요 - 904 공사 현황 실시간 공유'), E,
P('안녕하세요, <b>90년대생의 요즘 공사, 90.4 BATH</b>입니다.'),
P('욕실 공사 맡기고 나면 제일 궁금한 게 뭘까요?'),
P('"오늘 작업은 했나?", "어디까지 됐지?", "물어보면 귀찮아하지 않을까?" 이런 마음이실 거예요.'), E,
P('그래서 904는 공사가 시작되면 <b>고객님 전용 링크 하나</b>를 카톡으로 보내드리기로 했어요.'),
P('누르기만 하면 우리 집 공사 현황이 바로 열립니다. 앱 설치도, 회원가입도 필요 없어요.'), E,
H('1. 숫자로 보는 걱정'),
P('한국소비자원이 용역 중개 플랫폼 피해구제 신청을 분석해 보니, 신청자 열 명 중 두 명 넘게(22.3%) 업체와 <b>연락이 끊겨서</b> 문제를 풀기 어려웠다고 해요.'),
P('공사가 어떻게 되고 있는지 모르는 것, 그게 제일 큰 불안이죠.'),
I(2, '인테리어 피해구제 신청자 22.3% 연락 두절'), I(3, '공사 시작하면 카톡 링크 하나'), E,
H('2. 공사 진행률 — 색으로 한눈에'),
P('링크를 열면 맨 위에 <b>공사 진행률</b>이 % 숫자로 보여요.'),
P('시작 단계는 주황, 본 공사 중엔 파랑, 마무리 단계는 초록으로 바뀌고, 끝나면 "공사 완료"로 표시됩니다.'),
P('철거 → 방수 → 타일 → 줄눈 → 돔·도기 → 케라폭시 → 마감, 지금 어느 단계인지도 함께 보여요.'),
I(4, '공사 진행률 색 변화'), E,
H('3. 날짜별 공정과 현장 사진'),
P('철거부터 마감까지 <b>날짜별로 어떤 작업을 했는지</b> 정리돼 있고, 다음 작업이 며칠 남았는지도 알려드려요.'),
P('현장 팀이 작업하면서 올린 사진이 점심·저녁 시간대별로 바로 붙어요. 누르면 크게 볼 수 있어서 멀리 계셔도 현장에 와 있는 것처럼 보실 수 있어요.'),
I(5, '날짜별 공정'), I(6, '시간대별 현장 사진'), E,
H('4. 사용한 자재까지'),
P('타일 몇 박스, 접착제 몇 조, 배수구 몇 개까지 <b>실제로 들어간 자재 내역</b>도 그대로 보여드려요.'),
P('궁금한 점은 화면 아래 버튼으로 대표에게 바로 전화나 문자 주시면 됩니다.'),
I(7, '사용한 자재 내역'), I(8, '904 공사 현황 링크 정리'), E,
H('5. 예시 화면 직접 열어 보기'),
P('실제 화면이 궁금하시면 예시 링크를 열어 보세요. (예시용 일정이고, 사진은 904 실제 현장 사진이에요)'),
P(f'👉 <a href="{DEMO}">{DEMO}</a>'),
I(9, '맡기고 나서 더 마음 편한 공사'), I(10, '말이 통하는 젊은 시공팀 904'), E,
'<p><span style="color:#888;font-size:13px">자료: 한국소비자원 용역 중개 플랫폼 피해구제 분석 (파이낸셜뉴스 2025.07.01 보도)</span></p>', E] + footer_parts(P, E)
T = '대구 욕실리모델링 | 공사 현장, 이제 폰으로 보세요 — 904 공사 현황 실시간 공유'
TAGS = '#대구욕실리모델링 #대구화장실리모델링 #욕실리모델링 #욕실리모델링업체 #욕실인테리어 #화장실리모델링 #대구인테리어 #대구타일시공 #인테리어공사 #공사현황 #904BATH'
s = open(f'{B}/why-904/index.html').read()
s = s.replace('12060500', V).replace('media/#why-904', 'media/#live-share').replace('media/why-904/', 'media/live-share/').replace('why-904/', 'live-share/')
s = re.sub(r'<title>[^<]*</title>', '<title>블로그 붙여넣기용 — 공사 현황 실시간 공유</title>', s)
s = re.sub(r'(<div class="ttl" id="title">)[^<]*', lambda m: m.group(1) + T, s)
a = s.index('<div id="post">') + len('<div id="post">'); e = s.index('<div id="tags"')
# post 블록 끝 = tags 앞의 마지막 </div></div>... 구조 확인 후 교체
pe = s.rindex('</div>', a, e)
s = s[:a] + ''.join(body) + P(TAGS) + s[pe:]
s = re.sub(r'(<div id="tags"[^>]*>)[^<]*', lambda m: m.group(1) + TAGS, s)
s = re.sub(r'<a href="%s/1[1-9]\.jpg".*?</a>' % V, '', s)
os.makedirs(f'{B}/live-share', exist_ok=True)
open(f'{B}/live-share/index.html', 'w').write(s)
open(f'{B}/live-share/version.json', 'w').write('{"v": "%s"}' % V)
