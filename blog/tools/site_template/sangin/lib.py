import sys, re, os, html, zipfile, shutil, subprocess
sys.path.insert(0, '/home/claude/904-request/blog/tools')
from blog_footer import footer_parts, add_paste_kit
from blog_style import open_quote, work_box, num_title
from PIL import Image

R = '/home/claude/904-request/'
MR = '/home/claude/904-media/'
W = '/home/claude/sangin/w/'
VID = '/home/claude/sangin/vids/'
V = '12191530'

E = '<p><br></p>'
P = lambda t: f'<p>{t}</p>'
C = lambda *ts: ''.join(f'<p style="text-align:center">{t}</p>' for t in ts)
Q = lambda t: f'<blockquote style="border-left:4px solid #1f1d1a;margin:18px 0;padding:10px 18px;background:#f6f5f2"><p style="text-align:center"><b>“ {t} ”</b></p></blockquote>'
HR = '<hr style="border:0;border-top:1px solid #ccc;margin:26px 0">'
VMARK = lambda k, t: f'<p style="text-align:center;background:#fff3a8">[영상 {k} 넣기: {t} — 블로그 \'동영상\' 버튼으로 올리고 이 줄은 지우세요]</p>'
BOLD = lambda t: f'<b>{t}</b>'


def build_blog(slug, title, tags, seq, body_fn, videos, reel_name, site_label):
    """seq: [(work file key, alt)], body_fn(I) -> list of html blocks, I(*keys) inserts photos.
    videos: [(letter, clip file in VID, desc)]"""
    D = R + f'blog/{slug}/{V}/'
    os.makedirs(D, exist_ok=True)
    for i, (f, a) in enumerate(seq, 1):
        im = Image.open(W + f + '.jpg'); im.thumbnail((1600, 1600), Image.LANCZOS); im.save(f'{D}{i:02d}.jpg', quality=88)
    with zipfile.ZipFile(D + 'blog_photos.zip', 'w') as z:
        for i in range(1, len(seq) + 1): z.write(f'{D}{i:02d}.jpg', f'{i:02d}.jpg')
    N = {f: i for i, (f, a) in enumerate(seq, 1)}
    assert len(N) == len(seq), 'dup key'
    used = []
    def I(*fs):
        out = ''
        for f in fs:
            used.append(f)
            out += f'<p style="text-align:center"><img src="https://904bath.github.io/904-request/blog/{slug}/{V}/{N[f]:02d}.jpg" alt="{seq[N[f]-1][1]}" style="max-width:100%"></p>'
        return out
    body = body_fn(I)
    assert used == [f for f, a in seq], ('photo order mismatch', [f for f in used], [f for f, a in seq])
    body += [x.replace('<p>', '<p style="text-align:center">').replace('<h3>', '<h3 style="text-align:center">') for x in footer_parts(P, E)]
    body += [E, C('인스타그램에서 영상으로도 보실 수 있어요 👉 <a href="https://www.instagram.com/904bath/">@904bath</a>'), E, P(tags)]
    tpl = open(R + 'blog/sangju/index.html').read()
    head = tpl[:tpl.index('<div class="paper">')]
    head = re.sub(r'<a href="12112215/blog_photos.zip".*?</button>', '', head, flags=re.S)
    head = re.sub(r'<div class="how" style="background:#fff3a8.*?</div>', '', head, count=1, flags=re.S)
    head = re.sub(r'<div class="how" id="photos">.*$', '', head, flags=re.S)
    head = head.replace('상주 현장', site_label).replace('"12112215"', f'"{V}"').replace('#sangju', f'#{slug}')
    head = head.replace('<b>④ 완성 사진 바로 위에 영상(릴스와 같은 것)을 동영상으로 올려주세요</b> (네이버 동영상 검색에도 같이 떠요).',
                        '<b>④ 본문 노란 줄 [영상 A~D] 자리마다 아래 영상을 블로그 \'동영상\' 버튼으로 올려주세요</b> (네이버 동영상 검색에도 같이 떠요).')
    assert 'sangju' not in head and '12112215' not in head, head[-600:]
    vl = ''.join(f'<div style="margin:6px 0"><a href="https://904bath.github.io/904-media/{slug}/{V}/blogvid_{k}.mp4" download style="background:#111;color:#fff;border-radius:6px;padding:6px 12px;text-decoration:none;font-weight:700">🎬 영상 {k} 받기</a> &nbsp;{d}</div>' for k, f, d in videos)
    head += f'<div class="how" style="background:#fff;border-radius:8px;padding:12px 16px"><b>🎬 본문에 넣을 영상 (노란 줄 [영상 A~D] 자리)</b>{vl}</div>\n'
    tail = tpl[tpl.index('<script>\nasync function cp'):]
    tail = tail[:tail.index('</script>') + 9] + '</body></html>'
    page = head + f'<div class="paper"><div class="ttl" id="title">{html.escape(title)}</div><div id="post">{"".join(body)}</div>\n<div id="tags" style="display:none">{html.escape(tags)}</div></div>\n' + tail
    page = add_paste_kit(page, V, len(seq), video_url=f'https://904bath.github.io/904-media/{slug}/{V}/{reel_name}')
    open(R + f'blog/{slug}/index.html', 'w').write(page)
    open(R + f'blog/{slug}/version.json', 'w').write('{"v": "%s"}' % V)
    # body videos (real speed, smaller)
    M = MR + f'{slug}/{V}/'
    os.makedirs(M, exist_ok=True)
    for k, f, d in videos:
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', VID + f, '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', M + f'blogvid_{k}.mp4'], check=True)
    return len(seq)


LOGO = 'file://' + R + 'blog/assets/logo-line-white.png'


def cover_html(src, name, pos='center'):
    return f'''<html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body><div style="width:1080px;height:1080px;position:relative;overflow:hidden">
<img src="file://{src}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos}">
<div style="position:absolute;left:0;right:0;bottom:0;height:230px;background:linear-gradient(transparent,rgba(0,0,0,.6))"></div>
<div style="position:absolute;left:56px;bottom:52px;color:#fff"><div style="font-family:Lora,serif;font-size:28px;letter-spacing:1px">after ..</div><div style="font-family:'Noto Sans CJK KR';font-weight:700;font-size:44px;margin-top:4px">{name}</div></div>
<img src="{LOGO}" style="position:absolute;right:48px;bottom:46px;width:130px"></div></body></html>'''


def blog_covers(slug, items):
    from playwright.sync_api import sync_playwright
    M = MR + f'{slug}/{V}/'; os.makedirs(M, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1080})
        for k, src, name, pos in items:
            open('/tmp/c.html', 'w').write(cover_html(src, name, pos)); pg.goto('file:///tmp/c.html'); pg.wait_for_timeout(300)
            pg.screenshot(path=f'{M}blog_cover_{k}.jpg', type='jpeg', quality=92)
        b.close()
