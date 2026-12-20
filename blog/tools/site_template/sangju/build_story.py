"""904 이야기 연재 6편 (2026-12-20, 한성욱 팀장 1인칭) — Claude 문서 "904 이야기 연재 최종본" markdown 내보내기 → 붙여넣기 페이지.
발행: 안심프로세스(화)와 번갈아 금요일. 카테고리 "904 이야기".
실행: python3 build_story.py <story.md>  → blog/story-1 ~ story-6
"""
import sys, os, re, html, zipfile
sys.path.insert(0, '/home/claude/904-request/blog/tools')
sys.path.insert(0, '/home/claude/904-request/blog/tools/site_template/sangju')
from info_lib import make, C, Q, E, HR, PH
from blog_style import num_title as N
from blog_footer import add_paste_kit
from PIL import Image

V = '12210000'
RB = '/home/claude/904-request/blog/'
H = '/home/claude/home/img/'
md = html.unescape(open(sys.argv[1]).read()).replace('\\]', ']').replace('\\[', '[')

TOP = {1: 'team-03.jpg', 2: 'dongil-04.jpg', 3: 'dongil-07.jpg', 4: 'chilgok-11.jpg', 5: 'sangju-07.jpg', 6: 'team-01.jpg'}
PHOTO = {(1, '팀장 3인'): 'team-card-02.jpg', (2, '현장 작업'): 'chilgok-12.jpg', (3, '철거 후 벽 상태'): 'sangju-03.jpg',
         (3, '방수 공정'): 'dongil-01.jpg', (4, '팀장 3인 작업'): 'team-02.jpg', (4, '3D 견적 화면'): 'q3d-phone.jpg',
         (5, '현장 작업'): 'dongil-13.jpg', (5, '팀장 3인 / 연장'): 'team-tools.jpg', (6, '팀장 3인'): 'team-card-01.jpg'}
TAGS = '#904이야기 #대구욕실리모델링 #욕실리모델링 #대구타일시공 #욕실시공팀 #90년대생 #904BATH'

def inline(s):
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*(.+?)\*(?!\w)', r'<i>\1</i>', s)
    return s

def lines_of(par):
    # 짧게 끊은 줄: 문장 끝(. ? !)과 닫는 따옴표 뒤에서 줄바꿈
    out = []
    for raw in par.split('\n'):
        raw = raw.rstrip('\\').strip()
        if not raw: continue
        parts = re.split(r'(?:(?<=[.?!]")|(?<=[.?!]))\s+', raw)
        out += [p for p in parts if p]
    return out

posts = re.split(r'^## (\d)편 · ', md, flags=re.M)[1:]
order = []
for k in range(0, len(posts), 2):
    no = int(posts[k]); body = posts[k + 1]
    name, rest = body.split('\n', 1)
    title = re.search(r'\*\*제목 후보:\*\*\s*(.+)', rest).group(1).strip()
    rest = re.sub(r'\*\*제목 후보:\*\*.*\n', '', rest)
    imgs = [H + TOP[no]]; blocks = ['@@IMG:1@@', E, C('대구 욕실리모델링 · 타일 시공팀'), E]
    n = 0
    for par in re.split(r'\n\s*\n', rest.strip()):
        par = par.strip()
        if not par: continue
        if par.startswith('### '):
            n += 1; t = re.sub(r'^[①②③④⑤⑥]\s*', '', par[4:].strip())
            blocks += [HR, N(f'{n:02d}', t), E]; continue
        m = re.match(r'\[사진: (.+?)\]$', par)
        if m:
            f = PHOTO.get((no, m.group(1)))
            if f:
                imgs.append(H + f); blocks += [f'@@IMG:{len(imgs)}@@', E]
            else:
                blocks += [PH(m.group(1)), E]
            continue
        if par.startswith('- '):
            blocks += [C(*['✔ ' + inline(x[2:].strip()) for x in par.split('\n')]), E]; continue
        if par.startswith('*다음 이야기'):
            blocks += [HR, C('<span style="font-size:13px;color:#888">904 이야기 연재</span>')]
            if no > 1:
                blocks.append(f'<p style="text-align:center"><a class="prevlink" href="#" style="color:#111"><b><u>← 지난 이야기</u></b></a></p>')
            blocks += [C(inline(par)), E]; continue
        mq = re.fullmatch(r'\*\*"(.+?)"\*\*', par)
        if mq and '\n' not in par:
            blocks += [Q(mq.group(1)), E]; continue
        blocks += [C(*[inline(x) for x in lines_of(par)]), E]
    if no == 6:
        blocks += [HR, C('<span style="font-size:13px;color:#888">904 이야기 연재</span>'),
                   '<p style="text-align:center"><a class="prevlink" href="#" style="color:#111"><b><u>← 지난 이야기</u></b></a></p>',
                   C('함께 읽으면 좋은 글 → <b>904 안심프로세스</b> 연재'), E]
    slug = f'story-{no}'; order.append(slug)
    D = RB + f'{slug}/{V}/'; os.makedirs(D, exist_ok=True)
    for i, f in enumerate(imgs, 1):
        im = Image.open(f).convert('RGB')
        if im.width > 1200: im = im.resize((1200, round(im.height * 1200 / im.width)))
        im.save(f'{D}{i:02d}.jpg', quality=90)
    with zipfile.ZipFile(D + 'blog_photos.zip', 'w') as z:
        for i in range(1, len(imgs) + 1): z.write(f'{D}{i:02d}.jpg', f'{i:02d}.jpg')
    url = f'https://904bath.github.io/904-request/blog/{slug}/{V}/'
    blocks = [re.sub(r'@@IMG:(\d+)@@', lambda m: f'<p style="text-align:center"><img src="{url}{int(m.group(1)):02d}.jpg" alt="904 이야기 {no}편" style="max-width:100%"></p>', x) for x in blocks]
    make(slug, title, TAGS, blocks)
    pg = open(RB + f'{slug}/index.html').read()
    # 이야기 글은 한팀장이 직접 쓴 글이라 '한팀장 한마디' 칸은 뺌
    pg = re.sub(r'<h3[^>]*><b>한팀장 한마디</b></h3><p style="text-align:center" style="background:#fff3a8">.*?</p>', '', pg, flags=re.S)
    pg = re.sub(r'<h3[^>]*><b>한팀장 한마디</b></h3>\s*<p[^>]*background:#fff3a8[^>]*>\[여기 3~5줄.*?</p>', '', pg, flags=re.S)
    HOW = ('<div class="how" style="background:#fff3a8;border-radius:8px;padding:12px 16px;color:#222"><b>904 이야기 연재 — 올리는 법</b><br>'
           '안심프로세스(화)와 번갈아 <b>금요일</b>에 1편부터 순서대로. 카테고리 <b>"904 이야기"</b>.<br>'
           '2편부터는 맨 위 초록 칸에 바로 앞 이야기 글 주소를 붙여 넣으세요 (글 끝 "지난 이야기" 링크가 바뀌어요).<br>'
           '①제목 → 📷 사진 받기 → <b>②-B 글만 복사</b> → [사진 NN] 자리에 그 번호 사진 → 노란 줄(사진 넣기 · 장소 904BATH) → ③태그 → 발행</div>')
    pg = re.sub(r'<div class="how" style="background:#fff3a8.*?</div>', HOW, pg, count=1, flags=re.S)
    pg = add_paste_kit(pg, V, len(imgs))
    a = pg.index('<div class="how" id="banners">'); b = pg.index('<div class="how" id="photos">')
    if a < b: pg = pg[:a] + pg[b:]
    if no > 1:
        box = ('<div class="how" style="background:#e9ffd0;border-radius:8px;padding:12px 16px;color:#222"><b>🔗 지난 이야기 주소</b> — 먼저 발행한 904 이야기 '
               f'{no-1}편 글 주소를 붙여 넣으세요<br><input id="prevurl" placeholder="https://blog.naver.com/904bath/..." style="width:100%;font-size:15px;padding:8px;margin-top:6px;box-sizing:border-box" oninput="setPrev()"><span id="prevok" style="font-size:13px"></span></div>')
        pg = pg.replace('<div class="paper">', box + '<div class="paper">', 1)
        pg = pg.replace('</body>', '''<script>
var NK="story-prev-%s";
function setPrev(){var v=document.getElementById('prevurl').value.trim();document.querySelectorAll('#post a.prevlink').forEach(function(a){a.href=v||'#';});
 document.getElementById('prevok').textContent=v?'✔ 글 끝 지난 이야기 링크에 들어갔어요':'';try{localStorage.setItem(NK,v)}catch(e){}}
try{var s=localStorage.getItem(NK);if(s){document.getElementById('prevurl').value=s;setPrev();}}catch(e){}
</script></body>''' % slug, 1)
    else:
        pg = pg.replace('<a class="prevlink"', '<a class="prevlink" style="display:none"')
    pg = re.sub(r'var PV="[^"]*"', f'var PV="{V}"', pg)
    open(RB + f'{slug}/index.html', 'w').write(pg)
    open(RB + f'{slug}/version.json', 'w').write('{"v": "%s"}' % V)
    print(slug, title[:40], len(imgs), pg.count('한팀장 한마디'), pg.count('사진 넣기'))
