"""캐러셀 장(1080x1350)들을 세로 클립(1080x1920)으로. 장마다 살짝 줌 + 0.3초 겹침 전환.
SCROLL 위치에 '실제 화면 스크롤' 구간(휴대폰 안에서 /tmp/sp/real_full.png 스크롤)을 넣을 수 있음.
python3 slides_clip.py out.mp4 <dir> <장수> [scroll_after=9] [sec=2.0] [end=12]"""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont
OUT, DIR, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
SCR = int(sys.argv[4]) if len(sys.argv) > 4 else 0
SEC = float(sys.argv[5]) if len(sys.argv) > 5 else 2.0
END = int(sys.argv[6]) if len(sys.argv) > 6 else N
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
W, H, FPS, BG, G = 1080, 1920, 30, (20, 20, 20), (60, 255, 140)
F = lambda w, s: ImageFont.truetype(f'{D}/fonts/Pretendard-{w}.otf', s)
def canvas(sl, z):
    im = Image.new('RGB', (W, H), BG)
    w, h = int(1080 * z), int(1350 * z); s = sl.resize((w, h), Image.BILINEAR)
    im.paste(s, ((W - w) // 2, (H - h) // 2)); return im
# 구간 목록: (종류, 데이터, 길이)
SEG = []
for i in range(1, N + 1):
    if i == END: SEG.append(('end', Image.open(f'{D}/endcard_light.png').convert('RGB').resize((W, H)), 2.6)); continue
    SEG.append(('slide', Image.open(f'{DIR}/{i:02d}.jpg').convert('RGB'), 2.6 if i <= 2 else SEC))
    if i == SCR: SEG.append(('scroll', None, 5.0))
real = Image.open('/tmp/sp/real_full.png').convert('RGB'); PW = 640; real = real.resize((PW, int(real.height * PW / real.width)), Image.LANCZOS)
PX, PY, PH = (W - PW) // 2, 520, 1300
def scroll(a, L):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    k = min(1, max(0, (a - 0.4) / (L - 0.8))); k = k * k * (3 - 2 * k)
    y = int(k * (real.height - PH)); scr = real.crop((0, y, PW, y + PH))
    d.rounded_rectangle([PX - 16, PY - 16, PX + PW + 16, PY + PH + 300], 70, fill=(43, 43, 43))
    m = Image.new('L', scr.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, PW, PH + 80], 54, fill=255); im.paste(scr, (PX, PY), m)
    g = Image.new('L', (1, 260)); [g.putpixel((0, j), int(255 * (j / 259) ** 1.4)) for j in range(260)]
    im.paste(Image.new('RGB', (W, 260), BG), (0, H - 260), g.resize((W, 260)))
    ft = F('SemiBold', 34); tag = '12.6 기준 · 상인자이 실제 화면'; tw = d.textlength(tag, font=ft)
    d.rounded_rectangle([80, 150, 80 + tw + 52, 212], 31, fill=(14, 14, 14), outline=G, width=3); d.text((106, 160), tag, font=ft, fill=G)
    fb = F('ExtraBold', 84); d.text((76, 250), '지금 고객님 폰에는', font=fb, fill=(255, 255, 255)); d.text((76, 360), '이렇게 보여요', font=fb, fill=(255, 255, 255))
    d.rectangle([80, 470, 80 + d.textlength('이렇게 보여요', font=fb), 477], fill=G)
    return im
def render(seg, a):
    k, data, L = seg
    if k == 'end': return data
    if k == 'scroll': return scroll(a, L)
    return canvas(data, 1.0 + 0.025 * a / L)
T0 = [0];
for s in SEG: T0.append(T0[-1] + s[2])
TOT = T0[-1]; X = 0.3
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for n in range(int(TOT * FPS)):
    t = n / FPS; i = max(j for j in range(len(SEG)) if T0[j] <= t); a = t - T0[i]
    fr = render(SEG[i], a)
    if i > 0 and a < X: fr = Image.blend(render(SEG[i - 1], SEG[i - 1][2]), fr, a / X)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print(round(TOT, 1), 's')
