"""상인자이 실제 현장 기준 공사 진행 현황 세로 클립 1080x1920.
날짜마다 휴대폰 화면이 '예정 → 오늘 작업 중'으로 바뀌고 점심·저녁 사진이 붙는 흐름.
python3 live_share_clip.py <out.mp4>  (캡처: /tmp/sp/full_*.png, pos.json)"""
import sys, os, json, subprocess
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1]; D = os.path.join(os.path.dirname(__file__), '..', 'assets')
F = lambda w, s: ImageFont.truetype(f'{D}/fonts/Pretendard-{w}.otf', s)
W, H, FPS, G = 1080, 1920, 30, (60, 255, 140)
POS = json.load(open('/tmp/sp/pos.json'))
PW = 680; PX, PY, PH = (W - PW) // 2, 640, 1280; SC = PW / 1170
CACHE = {}
def page(s):
    if s not in CACHE:
        im = Image.open(f'/tmp/sp/full_{s}.png').convert('RGB'); CACHE[s] = im.resize((PW, int(im.height * SC)), Image.LANCZOS)
    return CACHE[s]
def rowy(s, date):
    for t, y, h in POS[s]['rows']:
        if t.startswith(date): return y * 3 * SC
def shot(s, y):
    p = page(s); y = max(0, min(int(y), p.height - PH)); return p.crop((0, y, PW, y + PH))
end = Image.open(f'{D}/endcard_light.png').convert('RGB')
# (상태, 날짜, 이전상태, 태그, 1줄, 2줄)
SEG = [('2026-11-21', None, None, '실제 현장 · 대구 상인자이', '공사 일정은 미리,', '날짜별로 먼저 보여드려요'),
       ('2026-11-22', '11.22', '2026-11-21', 'DAY 1 · 11.22 철거 · 액방', '예정 → 오늘 작업 중', '점심 12:00 · 저녁 17:40'),
       ('2026-11-23', '11.23', '2026-11-22', 'DAY 2 · 11.23 방수 도막 1·2차', '타일로 덮기 전에', '저녁 17:48 방수층 사진'),
       ('2026-11-25', '11.25', '2026-11-23', 'DAY 3 · 11.25 타일 첫날', '점심엔 진행 중,', '저녁엔 오늘 결과'),
       ('2026-11-26', '11.26', '2026-11-25', 'DAY 4 · 11.26 타일', '점심 12:12', '저녁 18:16'),
       ('2026-11-28', '11.28', '2026-11-26', 'DAY 5 · 11.28 줄눈(메지)', '공정 끝나는 날마다', '완료 + 사진'),
       ('2026-12-01', '12.1', '2026-11-28', 'DAY 6 · 12.1 돔 · 도기', '점심 14:14', '저녁 19:00'),
       ('2026-12-06', 'TOP', None, '지금 상인자이는', '공사 진행률 78%', '다음은 12.17 케라폭시'),
       (None, None, None, '', '', '')]
DUR = [3.0, 3.0, 2.8, 3.2, 2.6, 2.6, 2.8, 3.0, 2.6]
T0 = [sum(DUR[:i]) for i in range(len(DUR))]; TOT = sum(DUR)
def tw(d, t, f): return d.textlength(t, font=f)
def frame(t):
    i = max(k for k in range(len(SEG)) if T0[k] <= t); a = t - T0[i]
    s, date, prev, tag, l1, l2 = SEG[i]
    if s is None: return end
    im = Image.new('RGB', (W, H), (20, 20, 20)); d = ImageDraw.Draw(im)
    if date is None:   # 공사 전: 일정 목록으로 천천히 스크롤
        k = min(1, a / 2.4); k = k * k * (3 - 2 * k); y0 = 0; y1 = POS[s]['rows'][0][1] * 3 * SC - 120
        scr = shot(s, y0 + (y1 - y0) * k)
    elif date == 'TOP':
        k = min(1, a / 1.0); scr = shot(s, (1 - k) * (rowy(s, '12.1') - 80) + k * 0)
    else:
        y = rowy(s, date) - 60
        new = shot(s, y)
        if prev and a < 0.9:   # 이전 상태(예정)에서 새 상태로 전환
            old = shot(prev, rowy(prev, date) - 60)
            k = max(0, min(1, (a - 0.35) / 0.45)); scr = Image.blend(old, new, k)
        else: scr = new
    d.rounded_rectangle([PX - 16, PY - 16, PX + PW + 16, PY + PH + 400], 74, fill=(43, 43, 43))
    m = Image.new('L', scr.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, scr.width, scr.height + 80], 58, fill=255)
    im.paste(scr, (PX, PY), m)
    g = Image.new('L', (1, 300)); [g.putpixel((0, j), int(255 * (j / 299) ** 1.4)) for j in range(300)]
    im.paste(Image.new('RGB', (W, 300), (20, 20, 20)), (0, H - 300), g.resize((W, 300)))
    al = min(1, a / .3); col = lambda c: tuple(int(20 + (x - 20) * al) for x in c)
    d.text((80, 130), '90.4 BATH', font=F('Bold', 30), fill=(255, 255, 255))
    ft = F('SemiBold', 34); w = tw(d, tag, ft)
    d.rounded_rectangle([80, 200, 80 + w + 52, 262], 31, fill=(14, 14, 14), outline=col(G), width=3)
    d.text((106, 210), tag, font=ft, fill=col(G))
    fb = F('ExtraBold', 92)
    d.text((76, 300), l1, font=fb, fill=col((255, 255, 255))); d.text((76, 420), l2, font=fb, fill=col((255, 255, 255)))
    d.rectangle([80, 540, 80 + tw(d, l2, fb), 548], fill=col(G))
    return im
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for n in range(int(TOT * FPS)): p.stdin.write(frame(n / FPS).tobytes())
p.stdin.close(); p.wait()
