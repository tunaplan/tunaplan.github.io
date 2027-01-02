#!/usr/bin/env python3
"""공개 판 만들기: 원본(비공개 저장소 tuna-src의 index.html) → 이 저장소의 index.html

쓰는 법:  python3 tools/build_public.py            (기본: 옆 폴더 ../tuna-src/index.html)
          python3 tools/build_public.py <원본 index.html>

하는 일(규칙은 CLAUDE.md와 같다):
  1. 3째 줄 뒤에 relay 넘김 스크립트 · /local.js · 아이콘 · manifest · 링크 미리보기(og)
  2. </head> 앞에 숨김 스타일(AI 단추)
  3. 더숲 계정 · 로고 데이터 빼기, 기본 계정 'me'
  4. 안 쓰는 글꼴 주소 빼기(가볍게)
"""
import re, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root.parent / 'tuna-src' / 'index.html'
src = src_path.read_text(encoding='utf-8')
SITE = 'https://tunaplan.github.io'
CLOSED = False  # 1/2 토마토 「앱 열어이제」로 엶(12/12~1/2 닫혀 있었음). 다시 닫을 땐 True, 안내는 tools/closed.html

HEAD = '''<script>(function(){var h=location.hash,q=location.search,m=h.match(/[#&]k=([\\w-]+)/);if(m){try{localStorage.setItem('nn-key',m[1])}catch(e){}history.replaceState(null,'','/#relay')}else if(/[?&](roll|demo|card)\\b/.test(q)){window.__relayQ=q.slice(1);history.replaceState(null,'','/#relay')}})();</script>
<script src="/local.js"></script>
<link rel="icon" href="/icon-192.png"><link rel="apple-touch-icon" href="/icon-180.png"><meta name="theme-color" content="#FFFFFF"><link rel="manifest" href="/manifest.webmanifest"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="tu:na">
<meta property="og:type" content="website"><meta property="og:site_name" content="tu:na"><meta property="og:title" content="tu:na"><meta property="og:description" content="보는 것을 그리는 손."><meta property="og:url" content="%s/"><meta property="og:image" content="%s/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="description" content="보는 것을 그리는 손.">''' % (SITE, SITE)

lines = src.split('\n')
assert lines[0].lower().startswith('<!doctype'), '첫 줄이 <!DOCTYPE가 아님'
out = '\n'.join(lines[:3] + [HEAD] + lines[3:])

def once(a, b):
    global out
    assert a in out, '없음: ' + a[:60]
    out = out.replace(a, b, 1)

once('</head>', '<style id="standalone">\n#sayb,#vfix,.vfix,#viral,.viral,#mic{display:none!important}\n</style>\n</head>')
out, n = re.subn(r'const DEOSUP_LOGO="[^"]*";', 'const DEOSUP_LOGO="";', out, count=1); assert n == 1
out, n = re.subn(r"\n \{id:'deosup',[^\n]*", '\n];', out, count=1); assert n == 1, '더숲 프리셋 줄'
out = out.replace("||'deosup'", "||'me'")
# 글꼴: 화면에 쓰는 것만(고운바탕 · IBM Plex Sans KR · 함렡). 나머지 주소는 뺀다
out = re.sub(r'<link rel="stylesheet" href="https://cdn\.jsdelivr\.net/npm/pretendard[^>]*>\n?', '', out)
out, n = re.subn(r'https://fonts\.googleapis\.com/css2\?[^"]*', 'https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&family=Hahmlet:wght@300;400&family=IBM+Plex+Sans+KR:wght@400;500;600&display=swap', out, count=1)
if CLOSED:
    once('<body>', '<body>\n' + (root / 'tools' / 'closed.html').read_text(encoding='utf-8'))
assert '더숲 아카데미하우스' not in out, '더숲 이름이 남아 있음'
(root / 'index.html').write_text(out, encoding='utf-8')
print('공개 판 index.html', len(src), '→', len(out), '글자')
