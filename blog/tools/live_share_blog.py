"""실시간 공사현황 공유 — 블로그 붙여넣기 페이지 (why-904 페이지 틀 재사용). python3 live_share_blog.py <ver>"""
import sys, re, os, sys as _s
_s.path.insert(0, os.path.dirname(__file__))
from blog_footer import footer_parts
V = sys.argv[1]; B = os.path.join(os.path.dirname(__file__), '..')
U = f'https://904bath.github.io/904-request/blog/live-share/{V}/'
P = lambda t: f'<p>{t}</p>'; H = lambda t: f'<h3><b>{t}</b></h3>'; E = '<p><br></p>'
I = lambda n, a: f'<p style="text-align:center"><img src="{U}{n:02d}.jpg" alt="{a}" style="max-width:100%"></p>'
DEMO = 'https://904bath.github.io/904-schedule/c.html?k=demo'
body = [I(1, '공사 일정은 미리, 사진은 점심 저녁마다 - 대구 상인자이 욕실 공사'), E,
P('안녕하세요, <b>90년대생의 요즘 공사, 90.4 BATH</b>입니다.'),
P('오늘은 지금 진행 중인 <b>대구 상인자이 욕실 공사</b>를 고객님이 휴대폰으로 어떻게 보고 계신지 보여드릴게요.'), E,
P('904는 공사가 시작되면 고객님께 <b>전용 링크</b>를 하나 보내드려요.'),
P('앱 설치나 가입 없이 누르면 바로 열리고, 공사 날짜와 그날그날 현장 사진이 다 들어 있어요.'), E,
H('1. 공사 전에 날짜부터 다 잡아 드려요'),
P('상인자이 현장은 11월 22일부터 12월 18일까지, 작업일 기준 9일 일정이에요.'),
P('철거 → 방수 → 타일 → 줄눈 → 돔·도기 → 케라폭시까지 공사 시작 전에 <b>날짜별 예정</b>으로 먼저 보여드렸어요.'),
I(2, '공사 전 날짜별 예정 일정'), E,
H('2. 작업이 끝나면 예정이 완료로 바뀌어요'),
P('작업하는 날엔 "오늘 작업 중", 끝나면 "완료"로 바뀌고, 현장에서 찍은 사진이 <b>그 날짜 밑에 점심 · 저녁으로 나눠서</b> 바로 붙어요.'),
I(3, '예정에서 완료로 바뀌는 화면'), E,
H('3. 철거 · 액체방수 (11.22)'),
P('점심엔 철거가 끝난 모습, 저녁엔 액체방수까지 마친 모습이 올라갔어요.'),
I(4, '11.22 철거 액체방수 점심 저녁 사진'), E,
H('4. 방수 도막(고마스) 1·2차 (11.23)'),
P('타일을 붙이면 다시는 볼 수 없는 곳이라, 도막 1·2차까지 끝난 방수층을 저녁 사진으로 꼭 남겨요.'),
I(5, '11.23 방수 도막 사진'), E,
H('5. 타일 시공 (11.25 ~ 11.26)'),
P('타일 첫날은 레이저로 기준선을 잡고 붙이는 과정이 <b>점심 사진</b>으로, 그날 끝난 벽은 <b>저녁 사진</b>으로 올라갔어요.'),
P('둘째 날엔 젠다이와 욕조 쪽까지 마무리됐어요.'),
I(6, '11.25 타일 시공 점심 저녁'), I(7, '11.26 타일 시공 점심 저녁'), E,
H('6. 줄눈 · 돔천장 · 도기 (11.28 ~ 12.1)'),
P('줄눈(메지) 마감, 돔천장과 도기 설치까지 공정이 끝날 때마다 완료로 바뀌고 사진이 붙어요.'),
I(8, '줄눈 도기 설치 사진'), E,
H('7. 지금은 공사 진행률 78%'),
P('지금 상인자이 현장은 진행률 78%, 마무리 단계예요. 다음 공정은 12월 17일 케라폭시 줄눈이에요.'),
P('실제로 들어간 타일 박스 수, 접착제, 배수구까지 <b>사용한 자재 내역</b>도 같은 화면에서 보실 수 있어요.'),
I(9, '공사 진행률 78% 다음 공정 케라폭시'), E,
P('904에서 공사하시면 이 화면을 고객님 휴대폰으로 똑같이 받아 보실 수 있어요. 궁금한 건 화면 아래 버튼으로 대표에게 바로 전화나 문자 주세요.'),
I(10, '말이 통하는 젊은 시공팀 904'), E] + footer_parts(P, E)
T = '대구 상인자이 욕실리모델링 | 공사 일정은 미리, 현장 사진은 점심·저녁마다'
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
s = re.sub(r'<a href="%s/1[1-9]\.jpg".*?</a>' % V, '', s)
os.makedirs(f'{B}/live-share', exist_ok=True)
open(f'{B}/live-share/index.html', 'w').write(s)
open(f'{B}/live-share/version.json', 'w').write('{"v": "%s"}' % V)
