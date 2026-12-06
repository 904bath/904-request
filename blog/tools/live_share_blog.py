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
P('욕실 공사 맡기고 나면 제일 궁금한 게 뭘까요? "오늘 작업은 했나?", "어디까지 됐지?" 이런 마음이실 거예요.'), E,
H('1. 숫자로 보는 걱정'),
P('한국소비자원이 용역 중개 플랫폼 피해구제 신청을 분석해 보니, 신청자 열 명 중 두 명 넘게(22.3%) 업체와 <b>연락이 끊겨서</b> 문제를 풀기 어려웠다고 해요.'),
I(2, '피해구제 신청자 22.3% 연락 두절'), E,
H('2. 공사 시작하면 링크 하나'),
P('그래서 904는 공사가 시작되면 <b>고객님 전용 링크</b>를 카톡으로 보내드려요. 앱 설치도, 회원가입도 없이 누르면 바로 열려요.'),
I(3, '카톡 링크 하나'), E,
H('3. 공사 진행률 — 색으로 한눈에'),
P('맨 위에 공사 진행률이 % 숫자로 보이고, 시작 단계는 주황, 본 공사 중엔 파랑, 마무리 단계는 초록, 끝나면 "공사 완료"로 바뀌어요.'),
I(4, '공사 진행률 색 변화'), E,
H('4. 공사 전에 일정부터 다 잡아요'),
P('지금 진행 중인 <b>대구 상인자이</b> 현장은 11.22 철거부터 12.18 케라폭시까지 작업 9일이에요. 공사 시작 전에 이 일정을 <b>날짜별 예정</b>으로 먼저 보내드렸어요.'),
I(5, '공사 전 날짜별 예정'), E,
P('작업하는 날엔 "오늘 작업 중", 끝나면 "완료"로 바뀌고, 그날 현장 사진이 날짜 밑에 바로 붙어요.'),
I(6, '예정에서 완료로'), E,
H('5. 작업하는 날마다 점심 · 저녁 사진'),
P('현장 팀이 작업하면서 찍은 사진이 점심·저녁 시간대별로 정리돼요. 누르면 크게 볼 수 있어서 멀리 계셔도 현장에 와 있는 것처럼 보실 수 있어요.'),
I(7, '점심 저녁 현장 사진'), E,
H('6. 사용한 자재까지'),
P('타일 몇 박스, 접착제 몇 조, 배수구 몇 개까지 <b>실제로 들어간 자재 내역</b>도 그대로 보여드려요.'),
I(8, '사용한 자재 내역'), E,
H('7. 지금 상인자이 고객님 폰에는'),
P('11.22 철거 → 11.23 방수 → 11.25~26 타일 → 11.28 줄눈 → 12.1 돔·도기까지 끝나서 지금 진행률 78%, 다음은 12.17 케라폭시예요. 고객님 화면을 그대로 보여드릴게요.'),
I(9, '상인자이 실제 진행 상황'), I(10, '904 공사 현황 링크 정리'), I(11, '맡기고 나서 더 마음 편한 공사'), E,
P('궁금한 건 화면 아래 버튼으로 대표에게 바로 전화나 문자 주시면 됩니다.'),
I(12, '말이 통하는 젊은 시공팀 904'), E,
'<p><span style="color:#888;font-size:13px">자료: 한국소비자원 용역 중개 플랫폼 피해구제 분석 (파이낸셜뉴스 2025.07.01 보도)</span></p>', E] + footer_parts(P, E)
T = '대구 욕실리모델링 | 우리 집 공사, 폰으로 보세요 — 상인자이 공사 현황 실시간 공유'
TAGS = '#대구욕실리모델링 #대구화장실리모델링 #욕실리모델링 #욕실리모델링업체 #욕실인테리어 #화장실리모델링 #대구인테리어 #대구타일시공 #상인자이 #욕실방수 #904BATH'
s = open(f'{B}/why-904/index.html').read()
s = s.replace('12060500', V).replace('media/#why-904', 'media/#live-share').replace('media/why-904/', 'media/live-share/').replace('why-904/', 'live-share/')
s = re.sub(r'<title>[^<]*</title>', '<title>블로그 붙여넣기용 — 공사 현황 실시간 공유</title>', s)
s = re.sub(r'(<div class="ttl" id="title">)[^<]*', lambda m: m.group(1) + T, s)
a = s.index('<div id="post">') + len('<div id="post">'); e = s.index('<div id="tags"')
# post 블록 끝 = tags 앞의 마지막 </div></div>... 구조 확인 후 교체
pe = s.rindex('</div>', a, e)
s = s[:a] + ''.join(body) + P(TAGS) + s[pe:]
s = re.sub(r'(<div id="tags"[^>]*>)[^<]*', lambda m: m.group(1) + TAGS, s)
s = re.sub(r'<a href="%s/1[3-9]\.jpg".*?</a>' % V, '', s)
os.makedirs(f'{B}/live-share', exist_ok=True)
open(f'{B}/live-share/index.html', 'w').write(s)
open(f'{B}/live-share/version.json', 'w').write('{"v": "%s"}' % V)
