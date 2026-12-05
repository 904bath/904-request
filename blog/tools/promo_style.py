"""904BATH 홍보 이미지 공통 스타일 (2026-12-05 확정, 플레이스 광고 이미지 기준)

- 글꼴: Pretendard (blog/assets/fonts). 큰 문구 ExtraBold 92px, 자간 -4
- 포인트 색: 레이저 수평기 초록 #3CFF8C
  - 태그 칩: 검은 채움 + 초록 테두리 + 초록 글씨
  - 강조 줄: 글씨 '아래'에 얇은 초록 밑줄 (글씨를 덮는 굵은 띠 금지)
- 작은 문구 Medium 28px 회색, 로고 글자 "90.4 BATH" Bold 26px 자간 +5
- 사진은 화면을 꽉 채우고, 글씨 쪽만 검은 그라데이션
- 사람(팀) 사진은 사람이 가려지지 않게 빈 공간(천장 등)이 있는 쪽에 글씨 배치 (top=True)

사용 예:
    from promo_style import square, make
    make(square('photo.jpg', (x0,y0,x1,y1)), "90년대생 시공팀", "말이 통하는", "젊은 시공팀",
         "90년대생이 시공하는 트렌디한 공사 904", "out.jpg", hl=1, top=True)
"""
import os
from PIL import Image, ImageDraw, ImageFont

_FONT_DIR = os.path.join(os.path.dirname(__file__), '..', 'assets', 'fonts')
S = 1080
GREEN = (60, 255, 140)
SLOGAN = "90년대생이 시공하는 트렌디한 공사 904"
HEADLINE = ("말이 통하는", "젊은 시공팀")


def font(weight, size):
    return ImageFont.truetype(os.path.join(_FONT_DIR, f'Pretendard-{weight}.otf'), size)


def square(path, box=None):
    im = Image.open(path).convert('RGB')
    if box:
        im = im.crop(box)
    return im.resize((S, S), Image.LANCZOS)


def _shade(im, top):
    h, a = (640, 215) if top else (520, 215)
    g = Image.new('L', (1, h))
    for y in range(h):
        t = (1 - y / h) if top else (y / h)
        g.putpixel((0, y), int(a * t ** (1.2 if top else 1.5)))
    im.paste(Image.new('RGB', (S, h)), (0, 0 if top else S - h), g.resize((S, h)))


def _w(d, t, ft, tr):
    return sum(d.textlength(c, font=ft) for c in t) + tr * (len(t) - 1)


def _tx(d, xy, t, ft, fill, tr=0):
    x, y = xy
    for c in t:
        d.text((x, y), c, font=ft, fill=fill)
        x += d.textlength(c, font=ft) + tr


def make(im, tag, line1, line2, small, out, hl=1, top=False):
    """hl: 초록 밑줄을 넣을 줄 (1 또는 2, 0이면 없음). top: 글씨를 위쪽에."""
    _shade(im, top)
    d = ImageDraw.Draw(im)
    off = -(S - 372) + 70 if top else -22
    ft = font('SemiBold', 30)
    w = _w(d, tag, ft, -0.5)
    d.rounded_rectangle([64, S - 372 + off, 64 + w + 44, S - 322 + off], 25,
                        fill=(14, 14, 14), outline=GREEN, width=3)
    _tx(d, (86, S - 366 + off), tag, ft, GREEN, -0.5)
    big, tr = font('ExtraBold', 92), -4
    for i, (t, y) in enumerate([(line1, S - 300 + off), (line2, S - 188 + off)]):
        if i + 1 == hl:
            d.rectangle([66, y + 104, 64 + _w(d, t, big, tr), y + 111], fill=GREEN)
        _tx(d, (64, y), t, big, 'white', tr)
    _tx(d, (66, 388 if top else S - 78), small, font('Medium', 28), (205, 205, 205), -0.5)
    ft = font('Bold', 26)
    t = "90.4 BATH"
    _tx(d, (S - 64 - _w(d, t, ft, 5), 84 if top else S - 78), t, ft, 'white', 5)
    im.save(out, quality=95)
    return out
