"""904BATH 블로그 시공기 공통 꼬리말 + 붙여넣기 페이지 도구 (2026-12-04 확정, 2026-12-13 개편 꼬리말 배너 추가 — blog_style.py와 같이 씀)

모든 블로그 글 맨 아래 순서:
  1) 한팀장 한마디 (노란 칸, 한팀장이 직접 3~5줄 타이핑)
  2) 공통 꼬리말 (홈페이지 904bath.com 링크 ?from=blog — 2026-12-19부터, 예전엔 3D 견적요청서, 진행 방식, 서비스 키워드, 연락처)
  3) 장소 첨부 자리 (노란 칸, 블로그 '장소' 버튼으로 904BATH) — 이게 있어야 플레이스 '블로그 리뷰'에 뜸

사진은 복사 붙여넣기(외부 주소)로 넣으면 플레이스 사진으로 잘 안 잡히므로,
붙여넣기 페이지에 '사진 zip 받기' + '글만 복사(사진 자리 표시)' + '휴대폰용 번호별 사진 그리드'를 같이 넣는다.

사용:
    from blog_footer import footer_parts, add_paste_kit
    body += footer_parts(P, E)          # P(html)->'<p>..</p>', E -> '<p><br></p>'
    page = add_paste_kit(page, version, n_photos, video_url=None)
"""

REQUEST_URL = "https://904bath.github.io/904-request/customer/?from=blog"  # (예전 글용) 3D 견적요청서
HOME_URL = "https://904bath.com/?from=blog"  # 2026-12-19부터 꼬리말은 3D 견적 대신 홈페이지로
PLACE_URL = "https://map.naver.com/p/entry/place/2018592692"
KAKAO_URL = "http://pf.kakao.com/_xlxeVxmX/chat"
PHONE = "0507-1420-9904"  # 네이버 스마트콜 번호 (2026-12-11부터 홍보물 대표번호)
BANNER = "https://904bath.github.io/904-request/blog/assets/"


def banner(img, url, alt):
    """링크 걸린 이미지 배너 (블로그에서 이미지 눌러 바로 이동)."""
    return f'<p style="text-align:center"><a href="{url}"><img src="{BANNER}{img}" alt="{alt}" style="max-width:100%"></a></p>'
YELLOW = 'style="background:#fff3a8"'


def footer_parts(P, E):
    """블로그 본문 맨 아래에 붙일 블록 리스트."""
    return [
        '<h3><b>한팀장 한마디</b></h3>',
        f'<p {YELLOW}>[여기 3~5줄 직접 타이핑 — 이 현장에서 신경 쓴 점, 고객님 반응 등. 이 노란 줄은 지우고 쓰세요]</p>', E,
        banner('brand/banner_footer_home.png', HOME_URL, '상담은 편하게, 시공은 확실하게 — 904BATH 홈페이지'),  # 2026-12-19 홈페이지 배너
        '<h3><b>904BATH가 궁금하다면</b></h3>',
        P('추가금 없는 견적, 대표 직접 시공, 진행상황 공유, 남은 타일 보관까지<br><b>904 안심프로세스</b>를 홈페이지에 한눈에 정리해 뒀어요.'),
        banner('banner_home.png', HOME_URL, '904BATH 홈페이지'),
        P(f'👉 <a href="{HOME_URL}">904bath.com</a>'),
        P('요청 주시면 <b>1시간 안에</b> 연락드리고, 1차 견적 → 현장 미팅 → 2차 견적, 특별한 변수가 없으면 2차 견적 그대로 시공합니다.'),
        P('타일은 대구 중구 제휴 타일 매장 <b>폴세라믹</b>에서 실물로 보고 고르실 수 있어요. 혼자 가셔도 되고, 원하시면 같이 가서 골라 드려요. 904 고객은 가격 혜택도 있어요.'), E,
        P('<b>90.4 BATH INTERIOR DESIGN</b> — 욕실 · 현관 · 베란다 · 주방 타일'),  # 검색 키워드는 본문 첫 문장에 (여기 넣으면 네이버 검색 설명에 연락처 줄이 뜸)
        P('90년대생의 요즘 공사 904. 대부분의 공정은 저희 팀이 직접 하고, 나머지도 오래 손발 맞춘 팀만 들어와요. 대표가 시작부터 마감까지 책임집니다.'),
        banner('banner_kakao.png', KAKAO_URL, '카카오톡으로 상담하기'),
        banner('banner_call.png', f'tel:{PHONE.replace("-", "")}', '전화 상담'),
        P(f'☎ {PHONE} · 카카오톡 <a href="{KAKAO_URL}">{KAKAO_URL}</a> · 인스타그램 @904bath'),
        P(f'네이버 플레이스 <a href="{PLACE_URL}">{PLACE_URL}</a>'), E,
        f'<p {YELLOW}>[여기에 장소 첨부: 글쓰기 상단 \'장소\' → 904BATH 검색 → 추가. 이 노란 줄은 지우세요]</p>',
    ]


def add_paste_kit(page, version, n_photos, video_url=None):
    """붙여넣기 페이지에 사진 zip·글만 복사·휴대폰 사진 그리드·(선택)영상 받기 추가.
    zip은 미리 blog/<슬러그>/<version>/blog_photos.zip 으로 만들어 둘 것."""
    btn_old = "<button onclick=\"cp('tags')\">③ 태그 복사</button>"
    btn_new = btn_old + (
        f'<a href="{version}/blog_photos.zip" download style="background:#ffd54a;color:#111;border-radius:8px;'
        'padding:10px 14px;font-size:14px;font-weight:700;text-decoration:none">📷 사진 한번에 받기</a>'
        '<button onclick="cpText()" style="background:#ffd54a">②-B 글만 복사 (사진 자리 표시)</button>')
    page = page.replace(btn_old, btn_new, 1)
    how = ('<div class="how" style="background:#fff3a8;border-radius:8px;padding:12px 16px;color:#222">'
           '<b>플레이스에 사진까지 뜨게 하려면 (추천)</b><br>사진은 블로그 \'사진\' 버튼으로 직접 올려야 네이버가 우리 사진으로 인식해요. '
           '<b>📷 사진 받기</b> → <b>②-B 글만 복사</b>로 글 붙이기 → <b>[사진 07~08 한번에]</b> 자리마다 사진 버튼 → 그 번호 사진들을 Shift로 한번에 골라 올리기 → '
           '노란 줄(한팀장 한마디 직접 쓰기 · 맨 아래 장소 904BATH 첨부) 처리 후 발행.</div>')
    vid = (f' &nbsp;<a href="{video_url}" download style="background:#111;color:#fff;border-radius:6px;padding:4px 10px;'
           'text-decoration:none;font-weight:700">🎬 블로그 영상 받기</a>') if video_url else ''
    cells = ''.join(
        f'<a href="{version}/{i:02d}.jpg" target="_blank" style="position:relative;display:block">'
        f'<img src="{version}/{i:02d}.jpg" loading="lazy" style="width:100%;display:block;border-radius:6px">'
        f'<span style="position:absolute;left:4px;top:4px;background:#111;color:#fff;font-size:12px;padding:1px 6px;border-radius:4px">{i:02d}</span></a>'
        for i in range(1, n_photos + 1))
    grid = ('<div class="how" id="photos"><b>📱 휴대폰이면: 사진을 꾹 눌러 하나씩 저장 (번호 = 본문 [사진 NN] 자리)</b>'
            + vid + '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:8px">' + cells + '</div></div>')
    bn = ''.join(f'<div style="margin-top:8px"><img src="{BANNER}{f}" style="width:100%;max-width:450px;display:block;border-radius:8px"><span style="font-size:13px">링크: {u}</span></div>'
                 for f, u in [('brand/banner_footer_home.png', HOME_URL), ('banner_home.png', HOME_URL), ('banner_kakao.png', KAKAO_URL), ('banner_call.png', 'tel:' + PHONE.replace('-', ''))])
    grid += ('<div class="how" id="banners"><b>🔗 배너 이미지 (꾹 눌러 저장 → 블로그에 올린 뒤 이미지 선택 → 링크 버튼에 아래 주소)</b>' + bn + '</div>')
    page = page.replace('<div class="how">', how + '<div class="how">', 1)
    page = page.replace('<div class="paper">', grid + '<div class="paper">', 1)
    js = '''<script>
function cpText(){
  const el=document.getElementById('post').cloneNode(true);
  /* 연속된 사진 묶음은 [사진 07~08 한번에] 한 줄로 */
  var ps=Array.prototype.slice.call(el.children);
  for(var i=0;i<ps.length;i++){var p=ps[i];var im=p.querySelector&&p.querySelector('img');if(!im||im.src.indexOf('banner_')>=0)continue;
    var nums=[];var j=i;while(j<ps.length){var q=ps[j].querySelector&&ps[j].querySelector('img');if(!q||q.src.indexOf('banner_')>=0)break;var mm=q.src.match(/(\\d\\d)\\.jpg/);nums.push(mm?mm[1]:'');j++;}
    var t=document.createElement('p');t.textContent=nums.length>1?'[사진 '+nums[0]+'~'+nums[nums.length-1]+' 한번에 ('+nums.length+'장)]':'[사진 '+nums[0]+']';
    p.replaceWith(t);for(var k=i+1;k<j;k++)ps[k].remove();i=j-1;}
  el.querySelectorAll('img').forEach(function(im){if(im.src.indexOf('banner_')>=0){const b=document.createElement('span');b.textContent='[배너: '+im.alt+' — 아래 배너 받기에서 같은 이미지 올리고 링크 걸기]';im.replaceWith(b);return;}const m=im.src.match(/(\\d\\d)\\.jpg/);const t=document.createElement('span');t.textContent='[사진 '+(m?m[1]:'')+']';im.replaceWith(t);});
  el.querySelectorAll('blockquote').forEach(function(q){var p=document.createElement('p');p.style.textAlign='center';p.innerHTML='<span style="font-size:19px;background:#f1efea"><b>'+(q.querySelector('b')?q.querySelector('b').innerHTML:q.innerHTML)+'</b></span>';q.replaceWith(p);});
  el.querySelectorAll('p,h3').forEach(function(b){if(!b.style.textAlign)b.style.textAlign='center';});
  var html=el.innerHTML; var txt=el.innerText.replace(/\\n{3,}/g,'\\n\\n');
  var ok=function(){document.getElementById('msg').textContent='글(가운데 정렬·굵게 포함, 사진 자리 표시)을 복사했어요. 붙인 뒤 [사진] 자리에 사진을 올리세요.';};
  var bad=function(){document.getElementById('msg').textContent='복사가 안 됐어요. 아래 본문을 드래그해서 복사해 주세요.';};
  if(window.ClipboardItem){navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([html],{type:'text/html'}),'text/plain':new Blob([txt],{type:'text/plain'})})]).then(ok,bad);}
  else{navigator.clipboard.writeText(txt).then(ok,bad);}
}
</script></body>'''
    return page.replace('</body>', js, 1)
