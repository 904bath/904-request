"""904 블로그 개편 스타일 블록 (2026-12-13 확정, 참고: 소공담디자인 블로그 구조).

시공기 글 순서:
  제목  지역 욕실리모델링 | 단지명 욕실 N칸 (타일 규격) [+ 화장실 리모델링 비용]
  1) open_quote(현장명)        — 맨 위 인용구 "after .. 현장명 / 시공 · 90.4 BATH"
  2) work_box(...)             — 검은 머리줄 "공사내용" 칸 (구역별 자재·공정 + 금액대 + 정찰제 아님)
  3) 대표 완성 사진 → 장소(지도) 첨부
  4) num_title('01', ...) ~ '08' — 번호 소제목 (상주 로직 본문 그대로)
  5) Q&A → blog_footer.footer_parts() (한팀장 한마디 + 꼬리말 배너 + 3D/카톡/전화 배너)

네이버 스마트에디터에 붙여 넣어도 남는 것 위주(표, 굵게, 글자 크기·색, 가운데 정렬)로 만든다.

사용:
    from blog_style import open_quote, work_box, num_title
    body += [open_quote('월배아이파크'), work_box('3일', [('철거 · 방수', ['바닥·벽 타일 철거', '액방 → 도막 1차 → 도막 2차']), ...],
                                              price='욕실 1칸 기준 OOO만~OOO만 원대')]
"""

INK = '#111111'
BEIGE = '#f4efe6'


def open_quote(site):
    return ('<p style="text-align:center"><span style="font-size:15px;color:#888">“</span></p>'
            f'<p style="text-align:center"><span style="font-size:24px"><i>after .. {site}</i></span></p>'
            '<p style="text-align:center"><span style="font-size:13px;color:#666">시공 · 90.4 BATH</span></p>'
            '<p style="text-align:center"><span style="font-size:15px;color:#888">”</span></p>')


def work_box(days, rows, price=None):
    """rows: [(구역 이름, [항목, ...]), ...]  — 2개씩 한 줄에 배치."""
    head = (f'<tr><td colspan="2" style="background:{INK};color:#ffffff;padding:12px 18px">'
            f'<b>공사내용</b>&nbsp;&nbsp;<span style="color:#c6ff3a"><b>공사 기간 {days}</b></span></td></tr>')
    cell = lambda r: ('' if r is None else
                      f'<b>{r[0]}</b><br>' + '<br>'.join('· ' + x for x in r[1]))
    body = ''
    for i in range(0, len(rows), 2):
        a, b = rows[i], rows[i + 1] if i + 1 < len(rows) else None
        body += (f'<tr><td style="padding:12px 18px;vertical-align:top;width:50%;border-top:1px solid #e5e5e5">{cell(a)}</td>'
                 f'<td style="padding:12px 18px;vertical-align:top;width:50%;border-top:1px solid #e5e5e5">{cell(b)}</td></tr>')
    note = (f'이 현장 금액대: {price} · ' if price else '') + '정찰제가 아니라 고르시는 제품·현장 상황에 따라 달라져요'
    foot = f'<tr><td colspan="2" style="background:{BEIGE};padding:10px 18px;font-size:13px;color:#444">{note}</td></tr>'
    return (f'<table style="width:100%;border-collapse:collapse;border:2px solid {INK};font-size:14px;line-height:1.7">'
            f'{head}{body}{foot}</table><p><br></p>')


def num_title(n, title):
    return (f'<p style="text-align:center"><span style="font-size:30px"><b><u>{n}</u></b></span></p>'
            f'<h3 style="text-align:center"><b>{title}</b></h3>')
