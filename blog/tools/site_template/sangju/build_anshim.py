"""904 안심프로세스 블로그 연재 6편 (2026-12-20, 30명 토론 확정안).
이름: "904 안심프로세스 — 계약 전부터 A/S까지, 4단계"
발행 순서: 0편 → STEP 1 → STEP 2 → STEP 3 → STEP 4 → 마무리편 (2026-12-20 STEP 순서로 변경)
글마다 실제 현장 사진 + 4단계 안내 카드 1장, 글 끝은 '이전 이야기' 링크(발행된 글 주소)와 다음 편 예고.
STEP 1·2 예시 이미지(견적서·공유 화면)는 가상 정보 — 이미지 안에 '예시' 표기 유지.
실행: python3 build_anshim.py → blog/anshim-*/ 붙여넣기 페이지
"""
import sys, os, re, zipfile
sys.path.insert(0, '/home/claude/904-request/blog/tools')
sys.path.insert(0, '/home/claude/904-request/blog/tools/site_template/sangju')
from info_lib import make, C, Q, E, HR, INTRO
from blog_style import num_title as N
from blog_footer import add_paste_kit
from PIL import Image

V = '12201800'
RB = '/home/claude/904-request/blog/'
H = '/home/claude/home/img/'            # 904bath.com 홈페이지 이미지 (실제 현장 · 대표 사진)
A = '/home/claude/anshim/out/'          # 2026-12-20 안심프로세스 카드
AR = '/home/claude/anshim/'
TK = '/home/claude/904-media/tile-keep/12192240/'
NE = '/home/claude/904-media/no-extra/12132150/'
W = RB + 'why-904/12131500/'
LS = RB + 'live-share/12070000/'

ORDER = ['anshim-0', 'anshim-1', 'anshim-2', 'anshim-3', 'anshim-4', 'anshim-5']   # 발행 순서 = STEP 순서
NAMES = {'anshim-0': '904 안심프로세스를 만든 이유', 'anshim-1': 'STEP 1 · 추가금 없는 2차 견적',
         'anshim-2': 'STEP 2 · 아침 점심 저녁 현장 공유', 'anshim-3': 'STEP 3 · 대표가 직접 시공',
         'anshim-4': 'STEP 4 · 1년 무상 A/S · 남은 타일 2년 보관', 'anshim-5': '실제 현장으로 보는 904 공사 흐름'}

SRC = {
 'anshim-0': [H + 'team-03.jpg', W + '02.jpg', LS + '02.jpg', A + 'overview_0.jpg', H + 'chilgok-11.jpg',
              H + 'dongil-07.jpg', H + 'chilgok-18.jpg', H + 'sangju-27.jpg'],
 'anshim-1': [A + 'overview_1.jpg', A + 'step_01.jpg', NE + '04.jpg', H + 'sangju-02.jpg', H + 'sangju-03.jpg',
              AR + 'deliver/STEP1 예시 견적서 원본.jpg', A + 'step_02.jpg', H + 'dongil-01.jpg', H + 'wolbae-05.jpg',
              NE + '07.jpg', H + 'wolbae-24.jpg'],
 'anshim-2': [A + 'overview_2.jpg', A + 'step_03.jpg', AR + 'deliver/STEP2 공유화면 원본.jpg', H + 'dongil-07.jpg',
              H + 'dongil-13.jpg', H + 'dongil-18.jpg', A + 'step_04.jpg', H + 'dongil-28.jpg'],
 'anshim-3': [A + 'overview_3.jpg', H + 'team-01.jpg', H + 'team-02.jpg', H + 'chilgok-11.jpg', H + 'chilgok-12.jpg',
              H + 'sangju-07.jpg', H + 'wolbae-10.jpg', H + 'dongil-13.jpg', H + 'team-tools.jpg', H + 'sangju-29.jpg'],
 'anshim-4': [A + 'overview_4.jpg', TK + '01.jpg', TK + '04.jpg', H + 'wolbae-19.jpg', TK + '06.jpg', TK + '07.jpg',
              H + 'chilgok-18.jpg', H + 'dongil-30.jpg', TK + '08.jpg'],
 'anshim-5': [A + 'overview_0.jpg', H + 'sangju-02.jpg', H + 'sangju-03.jpg', H + 'sangju-07.jpg', H + 'sangju-10.jpg',
              H + 'sangju-20.jpg', H + 'sangju-26.jpg', H + 'sangju-27.jpg', H + 'sangju-29.jpg'],
}


def opener(step, name):
    return ('<p style="text-align:center"><span style="font-size:15px;color:#888">“</span></p>'
            f'<p style="text-align:center"><span style="font-size:24px"><i>904 안심프로세스 .. {step}</i></span></p>'
            f'<p style="text-align:center"><span style="font-size:17px"><b>{name}</b></span></p>'
            '<p style="text-align:center"><span style="font-size:15px;color:#888">”</span></p>')


IM = lambda *ns: ''.join(f'@@IMG:{n}@@' for n in ns)
STEPS = C('<b>📌 904 안심프로세스 — 계약 전부터 A/S까지, 4단계</b>', '',
          'STEP 1 · 시공 전 — 추가금 없는 2차 견적',
          'STEP 2 · 시공 중 — 아침 점심 저녁 현장 공유',
          'STEP 3 · 시공 중 — 대표가 직접 시공',
          'STEP 4 · 시공 후 — 1년 무상 A/S · 남은 타일 2년 보관')
PRICE = [C('<b>💰 금액은 이렇게 봐 주세요</b>'), E,
         C('욕실 1칸, 자재 포함 최소 기준', '덧방(300×600) 250만 원부터', '철거 후 시공(300×600) 400만 원부터'), E,
         C('정찰제가 아니라', '고르시는 제품(타일 · 세면대 등)과 현장 상태에 따라 달라져요.',
           '정확한 금액은 현장 미팅 후 2차 견적으로 드려요.'), HR]
NEXT_TXT = {'anshim-0': 'STEP 1 · 추가금 없는 2차 견적', 'anshim-1': 'STEP 2 · 아침 점심 저녁 현장 공유',
            'anshim-2': 'STEP 3 · 대표가 직접 시공', 'anshim-3': 'STEP 4 · 1년 무상 A/S · 남은 타일 2년 보관',
            'anshim-4': '실제 현장으로 보는 904 공사 흐름', 'anshim-5': None}


def ENDING(slug):
    out = [C('<span style="font-size:13px;color:#888">904 안심프로세스 연재</span>')]
    i = ORDER.index(slug)
    if i > 0:
        out.append(f'<p style="text-align:center"><a class="prevlink" href="#" style="color:#111"><span style="font-size:17px"><b><u>← 지난 이야기 · {NAMES[ORDER[i - 1]]}</u></b></span></a></p>')
    nx = NEXT_TXT[slug]
    out.append(C(f'다음 이야기 → <b>{nx}</b>') if nx else C('<b>904 안심프로세스</b> 연재, 끝까지 봐 주셔서 고마워요.'))
    return out + [HR]


TB = '#대구욕실리모델링 #욕실리모델링 #화장실리모델링비용 #대구타일시공 #904안심프로세스 #904BATH'
posts = {}

posts['anshim-0'] = (
 '대구 욕실리모델링 | 인테리어 맡기기 겁나시죠? 904 안심프로세스를 만든 이유 (화장실 리모델링 비용)',
 '#인테리어피해 #욕실공사업체 #인테리어업체고르는법 ' + TB, [
 opener('0편', '안심프로세스를 만든 이유'), E, IM(1), E,
 C('대구 욕실리모델링 · 타일 시공팀'), C('안녕하세요.', '90년대생 시공팀, <b>90.4 BATH</b>입니다.'), E,
 C('오늘부터 조금 다른 이야기를 연재해요.', '시공기가 아니라', '<b>"904는 고객님 집을 어떻게 지키는지"</b>에 대한 이야기예요.'), HR,
 N('01', '인테리어, 왜 이렇게 겁날까요?'), E,
 C('한국소비자원에 들어온 인테리어 피해구제 신청 중', '<b>하자보수 불만이 56.9%</b>로 가장 많았어요.', '(SBS Biz, 2026.10.07 보도)'), IM(2), E,
 C('중개 플랫폼을 통한 인테리어 피해 중에는', '<b>업체와 연락이 끊긴 경우가 22.3%</b>였고요.', '(파이낸셜뉴스, 2025.07 보도)'), IM(3), E,
 Q('견적보다 더 나오고, 연락은 안 되고, 고친 티는 나고'), C('공사를 맡기는 분들이 제일 많이 하시는 걱정이에요.'), HR,
 N('02', '걱정은 공사 단계마다 달라요'), E,
 C('<b>계약 전</b>엔 "나중에 돈 더 달라고 하면 어떡하지?"', '<b>공사 중</b>엔 "지금 제대로 하고 있나? 누가 와서 하지?"', '<b>공사 후</b>엔 "하자 나면 고쳐 줄까?"'), E,
 C('그래서 904는 걱정이 생기는 순서 그대로', '<b>4단계 약속</b>을 만들었어요.'), HR,
 N('03', '904 안심프로세스 4단계'), E, IM(4), E, STEPS, E,
 C('한 번에 다 설명하면 길어지니까', '<b>한 단계씩</b> 실제 현장 사진과 같이 보여 드릴게요.'), HR,
 N('04', '왜 904는 이렇게까지 하냐면요'), E,
 C('904는 인테리어 업체들이 <b>타일을 맡기는 시공팀</b>이에요.', '업체 현장에서 손이 검증된 팀이', '이제 고객님 집에 직접 갑니다.'), IM(5, 6), E,
 C('직접 시공하는 팀이 직접 견적 내고 직접 책임지니까', '중간에서 말이 빠지거나', '책임을 미룰 사람이 없어요.'), E,
 Q('말한 사람이 붙이고, 붙인 사람이 고쳐요'), IM(7, 8), HR,
 *PRICE,
 C('<b>💬 자주 물어보세요</b>'), E,
 C('<b>Q. 상담 · 현장 방문은 돈 들어요?</b>', '아니요. 견적 · 현장 방문 모두 무료고 대표가 직접 가요.'), E,
 C('<b>Q. 4단계는 모든 공사에 다 돼요?</b>', '904가 고객님께 직접 받는 욕실 공사 기준이에요.', '공사마다 다른 부분은 상담 때 미리 말씀드려요.'), HR,
 *ENDING('anshim-0')])

posts['anshim-1'] = (
 '대구 욕실리모델링 | 견적보다 더 나올까 걱정? 904는 2차 견적 그대로 갑니다 (화장실 리모델링 비용)',
 '#욕실견적 #인테리어추가금 #욕실견적서 ' + TB, [
 opener('STEP 1 · 시공 전', '추가금 없는 2차 견적'), E, IM(1), E,
 C('대구 욕실리모델링 · 타일 시공팀'), C('안녕하세요.', '90년대생 시공팀, <b>90.4 BATH</b>입니다.'), E,
 C('904 안심프로세스, 첫 번째 단계는', '<b>계약 전, 금액</b> 이야기예요.'), E, Q('공사 끝나고 "추가요~" 들어 보셨어요?'), IM(2), HR,
 C('<b>📌 한 줄 요약</b>'), E, C('1차 견적 → 대표 현장 미팅 → <b>2차 견적</b>', '2차 견적이 나오면', '특별한 경우가 아니면 <b>그 금액 그대로</b> 끝까지 갑니다.'), HR,
 N('01', '추가금은 왜 생길까요?'), E,
 C('대부분은 <b>처음 견적서에 빠져 있던 항목</b> 때문이에요.', '보양, 폐기물, 방수, 악세사리…', '처음엔 안 적혀 있다가 공사 중에 "이건 따로예요"가 붙는 거죠.'), IM(3), E,
 Q('싼 견적이 문제가 아니라, 빠진 견적이 문제예요'), HR,
 N('02', '대표가 먼저 현장을 봐요'), E,
 C('견적요청을 주시면 <b>1시간 안에</b> 연락드리고', '1차 견적서로 대략적인 금액부터 알려 드려요.'), E,
 C('그다음 <b>대표가 직접</b> 현장에 가서 실측하고', '철거하면 드러날 수 있는 변수까지', '<b>공사 전에 미리</b> 확인해서 말씀드려요.'), E,
 C('오래된 욕실은 철거해 보면 이런 상태예요.', '이런 부분을 미팅 때 최대한 미리 짚어 두는 거예요.'), IM(4, 5), HR,
 N('03', '2차 견적서는 이렇게 생겼어요'), E,
 C('"욕실 한 칸 얼마"로 끝내지 않아요.', '보양 · 철거 · 방수 · 타일 · 도기 · 돔까지', '<b>공정별 · 욕실별로 한 줄씩</b> 적어 드려요.'), IM(6), E,
 C('<span style="font-size:13px;color:#888">※ 예시 견적서예요. 실제 고객 정보가 아니고, 금액은 현장마다 달라 가렸어요.</span>'), E,
 C('방수 3단계(액방 → 도막 1차 → 도막 2차)도 한 줄씩,', '젠다이 · 파티션도 <b>"추가"</b> 표시로 따로 보여요.'), IM(7), HR,
 N('04', '견적서에 적힌 그대로 시공해요'), E,
 C('견적서에 "도막 방수 2차"가 있으면', '현장에서도 그대로 두 번 올라가요.'), IM(8, 9), E,
 C('타일에 덮이면 다시 안 보이는 공정이라', '<b>사진으로 남겨 두는</b> 이유이기도 해요.'), HR,
 N('05', '그래도 바뀌는 경우는요'), E,
 C('✔ 고객님이 제품이나 범위를 <b>바꾸실 때</b>', '✔ 철거해 보니 구조 · 배관 문제가 <b>드러났을 때</b>'), E,
 C('이런 특별한 경우만이고,', '그때도 <b>먼저 말씀드리고</b> 진행해요.'), IM(10), E,
 C('금액이 달라지는 가장 큰 이유는', '고객님이 고르시는 <b>제품(타일 · 세면대 등) 가격</b>이에요.'), IM(11), HR,
 *PRICE,
 C('<b>💬 자주 물어보세요</b>'), E,
 C('<b>Q. 계약금은 얼마예요?</b>', '10%만 받아요.'), E,
 C('<b>Q. 견적 받으면 꼭 해야 돼요?</b>', '아니요. 견적 · 현장 방문은 무료라 부담 없이 비교해 보세요.'), E,
 C('<b>Q. 욕실 한 칸씩 나눠서도 돼요?</b>', '가능해요. 다만 기간 · 금액이 조금 늘 수 있어요.'), HR,
 *ENDING('anshim-1')])

posts['anshim-2'] = (
 '대구 욕실리모델링 | 공사 잘 되고 있나 궁금할 때, 904는 링크 하나로 다 보여드려요 (화장실 리모델링 비용)',
 '#공사진행상황 #인테리어연락두절 #욕실공사 #현장사진 ' + TB, [
 opener('STEP 2 · 시공 중', '아침 점심 저녁 현장 공유'), E, IM(1), E,
 C('대구 욕실리모델링 · 타일 시공팀'), C('안녕하세요.', '90년대생 시공팀, <b>90.4 BATH</b>입니다.'), E,
 C('904 안심프로세스, 두 번째 단계는', '<b>공사 중</b> 이야기예요.'), E,
 Q('오늘 작업은 했나? 어디까지 됐지?'), C('공사 맡기신 분들이 제일 궁금해하시는 거예요.', '매번 현장에 가 볼 수도, 계속 물어보기도 어렵죠.'), HR,
 C('<b>📌 한 줄 요약</b>'), E, C('공사 첫날 <b>링크 하나</b>만 보내 드려요.', '그다음부터는 현장에서 찍은 사진이 링크에 <b>자동으로</b> 올라가요.', '궁금할 때 열어 보시기만 하면 돼요.'), HR,
 N('01', '링크는 처음 한 번'), E,
 C('공사가 시작되는 날', '<b>고객님 전용 링크</b>를 카톡으로 한 번 보내 드려요.'), E,
 C('앱 설치도, 회원가입도 없이', '누르면 바로 열려요.'), IM(7), HR,
 N('02', '열면 이렇게 보여요'), E,
 C('맨 위에 <b>진행률</b>이 % 숫자로,', '지금 단계와 다음 단계가 바로 보이고', '아래엔 <b>날짜별 일정</b>이 완료 · 진행 중 · 예정으로 나와요.'), IM(2, 3), E,
 C('<span style="font-size:13px;color:#888">※ 예시 화면이에요. 고객 정보 보호를 위해 가상 현장으로 만들었어요.</span>'), HR,
 N('03', '아침 · 점심 · 저녁, 현장 사진'), E,
 C('현장에서 작업하며 찍은 사진이', '<b>아침 · 점심 · 저녁</b> 칸에 날짜별로 붙어요.'), E,
 C('실제로는 이런 사진들이 올라가요.', '레이저로 기준선 잡는 아침,'), IM(4), E,
 C('바닥 타일 붙이는 점심,'), IM(5), E, C('하루 작업이 끝난 저녁.'), IM(6), E,
 C('멀리 계셔도', '<b>현장에 와 있는 것처럼</b> 보실 수 있어요.'), HR,
 N('04', '묻지 않아도, 언제든'), E,
 C('업체가 보내 줄 때까지 기다리는 게 아니라', '<b>궁금할 때 내가 열어 보는 것.</b>'), E,
 Q('연락을 기다리게 하지 않을게요'), E,
 C('물론 궁금한 게 있으면', '대표에게 바로 전화 · 카톡 주시면 돼요.'), IM(8), HR,
 *PRICE,
 C('<b>💬 자주 물어보세요</b>'), E,
 C('<b>Q. 링크는 언제 받아요?</b>', '공사 첫날 카톡으로 한 번 보내 드려요.'), E,
 C('<b>Q. 앱 깔아야 돼요?</b>', '아니요. 받은 링크만 누르면 돼요.'), E,
 C('<b>Q. 사진은 매번 보내 주시는 거예요?</b>', '아니요. 현장에서 올리면 링크에 자동으로 붙어요.', '카톡이 계속 울리지 않아요.'), HR,
 *ENDING('anshim-2')])

posts['anshim-3'] = (
 '대구 욕실리모델링 | 상담한 사람이 시공하러 오나요? 904는 대표가 현장에 직접 들어가요 (화장실 리모델링 비용)',
 '#대표직접시공 #하청없는 #욕실시공 #90년대생 ' + TB, [
 opener('STEP 3 · 시공 중', '대표가 직접 시공'), E, IM(1), E,
 C('대구 욕실리모델링 · 타일 시공팀'), C('안녕하세요.', '90년대생 시공팀, <b>90.4 BATH</b>입니다.'), E,
 C('904 안심프로세스, 세 번째 단계는', '<b>누가 와서 시공하는지</b> 이야기예요.'), E,
 Q('계약한 사람이랑 시공하러 온 사람이 달라요'), C('단계가 많을수록 상담 때 한 말은 중간에 빠지고,', '하자가 나면 서로 미루게 돼요.'), HR,
 C('<b>📌 한 줄 요약</b>'), E, C('상담은 <b>대표가 직접</b> 하고,', '시공도 <b>대표 중 한 명이 현장에 직접</b> 들어가 끝까지 책임져요.'), HR,
 N('01', '904는 대표가 세 명이에요'), E,
 C('30대 공동대표 <b>동식 · 희태 · 성욱</b>.', '현장에선 팀장이라고 부르지만 셋 다 대표예요.'), IM(2, 3), E,
 C('대표가 셋이라', '상담부터 마감까지 <b>대표 중 한 명이 직접</b> 챙길 수 있어요.'), HR,
 N('02', '대표도 현장에서 붙여요'), E,
 C('사무실에서 지시만 하는 대표가 아니에요.', '레이저 잡고, 타일 붙이고, 줄눈 맞추는 것까지', '<b>대표가 직접</b> 해요.'), IM(4, 5), E,
 C('904 직원들도 같이 들어가지만,', '<b>대표가 현장에 직접</b> 들어가요.'), IM(6, 7), HR,
 N('03', '말한 사람이 붙이니까'), E,
 C('상담 때 "여긴 이렇게 해 주세요" 하신 말,', '중간 업체를 거치며 빠지는 일이 없어요.', '<b>904 대표가 듣고, 904 팀이 직접 붙이니까요.</b>'), IM(8), E,
 Q('듣는 팀과 붙이는 팀이 같아요'), HR,
 N('04', '대부분 공정은 직접, 나머지도 아는 팀만'), E,
 C('철거부터 방수 · 타일까지', '<b>대부분 공정을 저희가 직접</b> 해요.'), E,
 C('외주가 들어가는 공정도', '오래 손발 맞춘 <b>정해진 협력사</b>만 들어와요.', '처음 보는 작업자가 들락날락하지 않아요.'), E,
 C('장비도 다 저희 거예요.', '현장마다 필요한 연장을 다 챙겨서 가요.'), IM(9), HR,
 N('05', '끝까지 책임져요'), E,
 C('마감까지 대표가 직접 보고,', 'A/S도 <b>시공한 팀이 직접</b> 와서 고쳐요.'), IM(10), HR,
 *PRICE,
 C('<b>💬 자주 물어보세요</b>'), E,
 C('<b>Q. 현장 방문에 돈 들어요?</b>', '아니요. 상담 · 견적 · 현장 방문 모두 무료고 대표가 직접 가요.'), E,
 C('<b>Q. 대구 말고도 와요?</b>', '네, 가능해요. 거리가 먼 곳은 출장비가 따로 있어요.'), HR,
 *ENDING('anshim-3')])

posts['anshim-4'] = (
 '대구 욕실리모델링 | 하자 나면 고친 티 날까 걱정? 904는 남은 타일 2년 보관해요 (화장실 리모델링 비용)',
 '#욕실AS #하자보수 #타일보관 #타일로트 ' + TB, [
 opener('STEP 4 · 시공 후', '1년 무상 A/S · 남은 타일 2년 보관'), E, IM(1), E,
 C('대구 욕실리모델링 · 타일 시공팀'), C('안녕하세요.', '90년대생 시공팀, <b>90.4 BATH</b>입니다.'), E,
 C('904 안심프로세스, 마지막 단계는', '<b>공사가 끝난 뒤</b> 이야기예요.'), E,
 Q('타일 한 장 깨지면, 같은 타일 있으세요?'), HR,
 C('<b>📌 한 줄 요약</b>'), E, C('시공 후 <b>1년 무상 A/S</b>,', '남은 새 타일은 <b>904 창고에 2년 보관</b>해서', '고칠 때 <b>그 현장 그 타일</b>로 고쳐요.'), HR,
 N('01', '왜 같은 타일이 없을까요?'), E,
 C('타일은 같은 제품이어도', '<b>생산 시기(로트)마다 색이 조금씩</b> 달라요.', '몇 년 사이에 단종되는 경우도 있고요.'), IM(2, 3), E,
 C('줄눈까지 딱 맞춰 붙인 욕실이라', '한 장만 색이 달라도 바로 티가 나요.'), IM(4), HR,
 N('02', '남은 새 타일, 2년 보관'), E,
 C('시공하고 남은 <b>새 타일</b>을 버리지 않고', '<b>904 창고에서 2년 동안</b> 보관해요.'), E,
 C('박스마다 현장 · 구역 · 품번 · 로트 · 줄눈 색까지', '적어 둬요.'), IM(5), HR,
 N('03', '그 타일로 고쳐요'), E,
 C('문제가 생기면 카톡으로 사진 한 장 보내 주세요.', '<b>시공한 팀이 직접</b> 보관해 둔 그 타일을 들고 가서', '고친 티 안 나게 고쳐요.'), IM(6), E,
 Q('A/S는 약속이 아니라 준비예요'), HR,
 N('04', 'A/S 1년, 보관 2년'), E,
 C('무상 A/S는 <b>시공 후 1년</b>이에요.', '타일 보관은 그보다 긴 <b>2년</b>이라', 'A/S 기간이 끝난 뒤에도 같은 타일로 고칠 수 있어요.'), IM(7, 8), E,
 HR,
 N('05', '이렇게 공사가 끝나요'), E,
 C('계약 전엔 <b>2차 견적 그대로</b>,', '공사 중엔 <b>링크로 현장 공유 · 대표 직접 시공</b>,', '공사 후엔 <b>A/S와 타일 보관</b>까지.'), IM(9), HR,
 *PRICE,
 C('<b>💬 자주 물어보세요</b>'), E,
 C('<b>Q. 2년 지나면 남은 타일은요?</b>', '돌려받으실지, 처분할지 고르실 수 있어요.'), E,
 C('<b>Q. 타일은 어디서 골라요?</b>', '대구 중구 제휴 매장 폴세라믹에서 실물로 보고 고르실 수 있어요.'), HR,
 *ENDING('anshim-4')])

posts['anshim-5'] = (
 '대구 욕실리모델링 | 철거부터 완성까지, 904 욕실 공사는 이렇게 흘러가요 (경북 상주)',
 '#욕실공사과정 #욕실철거 #욕실방수 #상주욕실리모델링 ' + TB, [
 opener('마무리', '실제 현장으로 보는 904 공사 흐름'), E, IM(1), E,
 C('대구 욕실리모델링 · 타일 시공팀'), C('안녕하세요.', '90년대생 시공팀, <b>90.4 BATH</b>입니다.'), E,
 C('904 안심프로세스 연재, 마지막 편이에요.', '4단계를 말로 설명했으니', '이번엔 <b>실제 현장 하나</b>로 공사가 어떻게 흘러가는지 보여 드릴게요.'), HR,
 C('<b>📍 현장 정보</b>'), E, C('지역 · 경북 상주', '공간 · 욕실 1칸 + 주방 벽 · 베란다 · 다용도실 · 현관', '포인트 · 세입자용 가성비 리모델링'), HR,
 N('01', '기존 마감 걷어낸 상태'), E,
 C('욕실은 기존 마감을 다 걷어낸 상태에서 시작했어요.', '이런 상태를 <b>공사 전 미팅 때</b> 최대한 미리 보고', '2차 견적에 반영하는 게 STEP 1이에요.'), IM(2, 3), HR,
 N('02', '방수는 순서 그대로'), E,
 C('<b>액방 → 도막 1차 → 도막 2차.</b>', '비용을 아끼는 현장이었지만', '방수 순서는 손대지 않았어요.'), IM(4), HR,
 N('03', '레이저로 기준부터'), E,
 C('수평 · 수직부터 잡고 시작해요.', '첫 줄이 반듯해야 끝까지 줄눈이 맞아요.'), IM(5), E,
 C('이렇게 작업하는 모습이', '고객님 링크에 <b>아침 · 점심 · 저녁</b>으로 올라가는 게 STEP 2,', '현장에 <b>대표가 직접</b> 들어가는 게 STEP 3이에요.'), IM(6), HR,
 N('04', '완성'), E,
 C('밝은 그레이 타일을 세로로 길게 붙여', '좁은 욕실이 덜 답답해 보여요.', '슬라이드바 샤워기, 코너 선반, 거울장 아래 간접조명까지.'), IM(7, 8, 9), E,
 C('904 공사가 끝나면', '남은 새 타일은 <b>904 창고에 2년</b>,', 'A/S는 <b>1년 무상</b> — 이게 STEP 4예요.'), HR,
 STEPS, HR,
 *PRICE,
 C('<b>💬 자주 물어보세요</b>'), E,
 C('<b>Q. 세 놓을 집인데 저렴하게도 되나요?</b>', '네, 이번 현장이 딱 그 경우예요.', '방수처럼 빼면 안 되는 건 지키고, 자재로 조절해요.'), E,
 C('<b>Q. 대구 밖도 와요?</b>', '네, 가능해요. 거리가 먼 곳은 출장비가 따로 있어요.'), HR,
 *ENDING('anshim-5')])

HOW = ('<div class="how" style="background:#fff3a8;border-radius:8px;padding:12px 16px;color:#222"><b>904 안심프로세스 연재 — 올리는 순서</b><br>'
       '<b>0편 → STEP 1 → STEP 2 → STEP 3 → STEP 4 → 마무리편</b> (화 · 금 주 2회, 블로그 → 같은 날 21:00 인스타 → 다음 날 플레이스 · 당근 소식).<br>'
       '0편이 아니면 맨 위 <b>"지난 이야기 주소"</b> 칸에 바로 앞에 발행한 글 주소를 붙여 넣으세요 (글 끝 링크가 바뀌어요).<br>'
       '①제목 → 📷 사진 받기 → <b>②-B 글만 복사</b> → [사진 NN] 자리에 그 번호 사진 → 따옴표 문장은 66 인용구 → 노란 줄(한팀장 한마디 · 장소 904BATH) → ③태그 → 카테고리 "904 이야기" → 발행</div>')

for slug, (title, tags, body) in posts.items():
    D = RB + f'{slug}/{V}/'
    os.makedirs(D, exist_ok=True)
    for i, f in enumerate(SRC[slug], 1):
        im = Image.open(f).convert('RGB')
        if im.width > 1200: im = im.resize((1200, round(im.height * 1200 / im.width)))
        im.save(f'{D}{i:02d}.jpg', quality=90)
    with zipfile.ZipFile(D + 'blog_photos.zip', 'w') as z:
        for i in range(1, len(SRC[slug]) + 1): z.write(f'{D}{i:02d}.jpg', f'{i:02d}.jpg')
    url = f'https://904bath.github.io/904-request/blog/{slug}/{V}/'
    used = sorted({int(n) for x in body for n in re.findall(r'@@IMG:(\d+)@@', x)})
    assert used == list(range(1, len(SRC[slug]) + 1)), (slug, used)
    body = [re.sub(r'@@IMG:(\d+)@@', lambda m: f'<p style="text-align:center"><img src="{url}{int(m.group(1)):02d}.jpg" alt="{NAMES[slug]}" style="max-width:100%"></p>', x) for x in body]
    make(slug, title, tags, body)
    pg = open(RB + f'{slug}/index.html').read()
    pg = re.sub(r'<div class="how" style="background:#fff3a8.*?</div>', HOW, pg, count=1, flags=re.S)
    pg = add_paste_kit(pg, V, len(SRC[slug]))
    a = pg.index('<div class="how" id="banners">'); b = pg.index('<div class="how" id="photos">')
    if a < b: pg = pg[:a] + pg[b:]
    i = ORDER.index(slug)
    if i > 0:
        pv = ORDER[i - 1]
        box = (f'<div class="how" style="background:#e9ffd0;border-radius:8px;padding:12px 16px;color:#222"><b>🔗 지난 이야기 주소</b> — 먼저 발행한 「{NAMES[pv]}」 글 주소를 붙여 넣으세요<br>'
               f'<input id="prevurl" placeholder="https://blog.naver.com/904bath/..." style="width:100%;font-size:15px;padding:8px;margin-top:6px;box-sizing:border-box" oninput="setPrev()"><span id="prevok" style="font-size:13px"></span></div>')
        pg = pg.replace('<div class="paper">', box + '<div class="paper">', 1)
        pg = pg.replace('</body>', '''<script>
var NK="anshim-prev-%s";
function setPrev(){var v=document.getElementById('prevurl').value.trim();document.querySelectorAll('#post a.prevlink').forEach(function(a){a.href=v||'#';});
 document.getElementById('prevok').textContent=v?'✔ 글 끝 지난 이야기 링크에 들어갔어요':'';try{localStorage.setItem(NK,v)}catch(e){}}
try{var s=localStorage.getItem(NK);if(s){document.getElementById('prevurl').value=s;setPrev();}}catch(e){}
</script></body>''' % slug, 1)
    pg = re.sub(r'var PV="[^"]*"', f'var PV="{V}"', pg)
    open(RB + f'{slug}/index.html', 'w').write(pg)
    open(RB + f'{slug}/version.json', 'w').write('{"v": "%s"}' % V)
    print(slug, len(SRC[slug]), pg.count('<img src="' + url))
