# tu:na 3.24 — 결과 띠의 주소 · 로고 빼기, 「무료.」, 공개 판은 누구에게나 대문이 처음
import re, sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def R(a, b):
    global s
    assert a in s, '없음: ' + a[:60]; s = s.replace(a, b)
R("site='  ·  tunaplan.github.io';", "site='';")
R("uLogo(x,W-72-46,S+(H-S)/2-27,48,null);x.restore()}", "x.restore()}")
s, n = re.subn(r"(U=sheet\[sheet\.length-1\]\.u;uFrame\(1\);)const lg=document\.querySelector\('\.mark img'\);if\(lg&&lg\.naturalWidth\)\{[^}]*\}", r"\1", s); assert n == 1, '아홉 장 로고'
R("function logo(c,x,y,w,cream){", "function logo(c,x,y,w,cream){if(isVis())return;")
R("U.mine?'':'tu:na',", "")
R('이렇게 나온 것은 표시 없이 마음대로 쓰세요.<br>원본 사진만 빼고.', '무료.')
R('여기서 나온 결과는 표시 없이 마음대로 써도 됩니다. 원본 사진의 권리는 찍은 사람에게 있습니다. © 2026 tu:na', '결과는 무료. 원본 사진의 권리는 찍은 사람에게 있습니다. © 2026 tu:na')
R("go(VIEWS.includes(h)?h:(isVis()?'gate':'desk'),'init')", "go(VIEWS.includes(h)?h:(window.TUNA_LOCAL?'gate':'desk'),'init')")
R("$('#pgh').onclick=()=>go(isVis()?'gate':'desk');", "$('#pgh').onclick=()=>go(window.TUNA_LOCAL?'gate':'desk');")
R('<span class="t">참토 사진으로</span>', '<span class="t">여기 사진으로</span>')  # 방문자는 참토를 모른다
# 단추 이름은 「~으로」 「~에」 같은 조사로 끝내지 않는다(12/12 참부장)
for a,b in [('내 사진으로', '내 사진'), ('여기 사진으로', '여기 사진'), ('이 그림으로', '이 그림 쓰기'), ('>원고로<', '>원고 만들기<'), ('아홉 장 한 장으로', '아홉 장 한 장'), ('>보관에<', '>보관<')]:
    s=s.replace(a,b)
# 단어를 차갑게: 구어 · 설명형을 빼고 명사 · 「~기」로(12/12 참부장 「아마추어 같은 단어」)
for a,b in [('<span class="t">퍼가기</span>', '<span class="t">공유</span>'), ('<span class="t">여기 사진</span>', '<span class="t">보관 사진</span>'), ('<span class="t">보관</span>', '<span class="t">보관하기</span>'), ('이 그림 쓰기', '적용'), ('>원고 만들기<', '>옮기기<'), ('아홉 장 한 장', '합치기'), ('>이 말로<', '>적용<')]:
    s=s.replace(a,b)
R('  <p class="g1">여기서 이렇게 놀아요.</p>\n', '')  # 대문에 문장을 쓰지 않는다. 그림만(12/12 참부장)
open(p, 'w', encoding='utf-8').write(s); print('ok')
