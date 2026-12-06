"""실시간 공사현황 공유 세로 클립 1080x1920 (약 22초). 휴대폰 안에서 고객 화면이 스크롤됨.
python3 live_share_clip.py <out.mp4>   (화면 원본: /tmp/pr/full.png, lb.png)"""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1]; D = os.path.join(os.path.dirname(__file__), '..', 'assets')
F = lambda w, s: ImageFont.truetype(f'{D}/fonts/Pretendard-{w}.otf', s)
W, H, FPS, G = 1080, 1920, 30, (60, 255, 140)
full = Image.open('/tmp/pr/full.png').convert('RGB')
PW = 640; sc = PW / full.width; page = full.resize((PW, int(full.height * sc)), Image.LANCZOS)
PX, PY, PH = (W - PW) // 2, 620, 1180
lb = Image.open('/tmp/pr/lb.png').convert('RGB'); lb = lb.resize((PW, int(lb.height * PW / lb.width)))
end = Image.open(f'{D}/endcard_light.png').convert('RGB')
# (시작초, 끝초, 스크롤 시작y, 끝y(원본 px), 태그, 1줄, 2줄)
Y = lambda v: v * 3 * sc
SEG = [(0, 3, 0, 0, '공사 현황 실시간 공유', '우리 집 공사,', '폰으로 보세요'),
       (3, 6, 0, Y(290), '01 공사 진행률', '몇 % 왔는지', '색으로 한눈에'),
       (6, 13, Y(560), Y(2000), '02 날짜별 공정 · 사진', '작업하는 날마다', '현장 사진이 올라가요'),
       (13, 15.5, -1, -1, '사진은 크게', '누르면 크게,', '현장에 와 있는 것처럼'),
       (15.5, 18.5, Y(2330), Y(2540), '03 사용한 자재', '무슨 자재가 몇 개', '들어갔는지까지'),
       (18.5, 20.5, Y(2550), Y(2550), '카톡 링크 하나', '앱 설치 · 가입 없이', '링크 한 번이면 끝'),
       (20.5, 23, None, None, '', '', '')]
def tw(d, t, f): return d.textlength(t, font=f)
def frame(t):
    for a, b, y0, y1, tag, l1, l2 in SEG:
        if a <= t < b: break
    if y0 is None: return end
    im = Image.new('RGB', (W, H), (20, 20, 20)); d = ImageDraw.Draw(im)
    k = min(1, (t - a) / max(.1, (b - a) - .6)); k = k * k * (3 - 2 * k)
    # 휴대폰
    d.rounded_rectangle([PX - 16, PY - 16, PX + PW + 16, PY + PH + 400], 70, fill=(43, 43, 43))
    if y0 == -1: scr = lb.crop((0, 0, PW, PH)) if lb.height >= PH else lb
    else:
        y = int(y0 + (y1 - y0) * k); scr = page.crop((0, y, PW, y + PH + 400))
    m = Image.new('L', scr.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, scr.width, scr.height + 80], 56, fill=255)
    im.paste(scr, (PX, PY), m)
    g = Image.new('L', (1, 360)); [g.putpixel((0, i), int(255 * (i / 359) ** 1.4)) for i in range(360)]
    im.paste(Image.new('RGB', (W, 360), (20, 20, 20)), (0, H - 360), g.resize((W, 360)))
    # 글씨 (구간 시작 0.3초 페이드)
    al = min(1, (t - a) / .3); col = lambda c: tuple(int(20 + (x - 20) * al) for x in c)
    d.text((80, 130), '90.4 BATH', font=F('Bold', 30), fill=col((255, 255, 255)))
    ft = F('SemiBold', 34); w = tw(d, tag, ft)
    d.rounded_rectangle([80, 200, 80 + w + 52, 262], 31, fill=(14, 14, 14), outline=col(G), width=3)
    d.text((106, 210), tag, font=ft, fill=col(G))
    fb = F('ExtraBold', 96)
    d.text((76, 300), l1, font=fb, fill=col((255, 255, 255)))
    d.text((76, 425), l2, font=fb, fill=col((255, 255, 255)))
    d.rectangle([80, 548, 80 + tw(d, l2, fb), 556], fill=col(G))
    return im
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for i in range(int(23 * FPS)): p.stdin.write(frame(i / FPS).tobytes())
p.stdin.close(); p.wait()
