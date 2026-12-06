"""904 강점 + 공사 진행 현황 통합 블로그 붙여넣기 페이지 (why-904 글을 바탕으로 '공사 중 실시간 공유' 단락 추가).
python3 combo_blog.py <ver>"""
import sys, re, os
V = sys.argv[1]; B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
U = f'https://904bath.github.io/904-request/blog/904-all/{V}/'
s = open(f'{B}/why-904/index.html').read()
a = s.index('<div id="post">') + len('<div id="post">'); e = s.index('<div id="tags"'); pe = s.rindex('</div>', a, e)
body = s[a:pe]
MAP = {14: 19}
body = re.sub(r'https://904bath\.github\.io/904-request/blog/why-904/12060500/(\d+)\.jpg',
              lambda m: f'{U}{MAP.get(int(m.group(1)), int(m.group(1))):02d}.jpg', body)
P = lambda t: f'<p>{t}</p>'; H = lambda t: f'<h3><b>{t}</b></h3>'; E = '<p><br></p>'
I = lambda n, a: f'<p style="text-align:center"><img src="{U}{n:02d}.jpg" alt="{a}" style="max-width:100%"></p>'
LIVE = ''.join([H('12. 공사 중 걱정 — 우리 집 공사, 폰으로 보세요'),
 P('공사가 시작되면 고객님 전용 링크 하나를 카톡으로 보내드려요. 앱 설치나 가입 없이 누르면 바로 열려요.'),
 I(14, '공사 시작하면 링크 하나'), E,
 P('공사 전에 철거부터 마감까지 <b>날짜별 예정</b>을 먼저 보여드리고, 작업이 끝나면 <b>완료</b>로 바뀌어요.'),
 I(15, '공사 전 날짜별 예정'), I(16, '예정에서 완료로'), E,
 P('작업하는 날마다 현장 팀이 찍은 사진이 <b>점심 · 저녁</b>으로 나눠서 그날 날짜 밑에 바로 붙어요. 멀리 계셔도 현장에 와 있는 것처럼 보실 수 있어요.'),
 I(17, '점심 저녁 현장 사진'), E,
 P('지금 진행 중인 대구 상인자이 현장은 11.22 철거 → 11.23 방수 → 11.25~26 타일 → 11.28 줄눈 → 12.1 돔·도기까지 끝나서 진행률 78%예요. 다음은 12.17 케라폭시예요. 고객님 폰에는 이렇게 보여요.'),
 I(18, '상인자이 실제 진행 상황'), E])
k = body.index('<h3>자주 물어보시는 것</h3>') if '<h3>자주 물어보시는 것</h3>' in body else body.index('자주 물어보시는 것')
k = body.rindex('<h3', 0, k + 5)
body = body[:k] + LIVE + body[k:]
body = body.replace('오늘은 시공기 대신, 욕실 리모델링을 맡기기 전에 꼭 알아두시면 좋은 이야기를 들고 왔어요.',
                    '오늘은 시공기 대신, 욕실 리모델링을 맡기기 전에 꼭 알아두시면 좋은 이야기와 904가 공사 중에 고객님과 진행 상황을 나누는 방법을 들고 왔어요.')
body = body.replace('금액, 추가금, 연락두절, 하자. 결국 걱정은 이 네 가지로 모이더라고요.', '금액, 추가금, 연락두절, 하자, 그리고 공사 중에 어떻게 되고 있는지. 걱정은 결국 이렇게 모이더라고요.')
body = body.replace('#인테리어하자보수 #904BATH', '#인테리어하자보수 #공사현황 #904BATH')
s = s[:a] + body + s[pe:]
s = s.replace('12060500', V).replace('media/#why-904', 'media/#904-all').replace('media/why-904/', 'media/904-all/').replace('blog/why-904/', 'blog/904-all/')
T = '대구 욕실리모델링 | 맡기기 전에 이것만 보세요 — 904가 다른 이유 + 공사 현황 실시간 공유'
s = re.sub(r'<title>[^<]*</title>', '<title>블로그 붙여넣기용 — 904 강점 + 공사 현황 공유</title>', s)
s = re.sub(r'(<div class="ttl" id="title">)[^<]*', lambda m: m.group(1) + T, s)
s = re.sub(r'(<div id="tags"[^>]*>)([^<]*)', lambda m: m.group(1) + m.group(2).replace('#904BATH', '#공사현황 #904BATH'), s)
ent = re.search(r'<a href="%s/15\.jpg".*?</a>' % V, s).group(0)
add = ''.join(ent.replace('/15.jpg', f'/{n:02d}.jpg').replace('>15<', f'>{n:02d}<') for n in range(16, 21))
s = s.replace(ent, ent + add, 1)
os.makedirs(f'{B}/904-all', exist_ok=True)
open(f'{B}/904-all/index.html', 'w').write(s); open(f'{B}/904-all/version.json', 'w').write('{"v": "%s"}' % V)
