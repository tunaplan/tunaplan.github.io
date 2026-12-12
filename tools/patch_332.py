# 3.31 (12/12): 대문 소개 코너(책 · 식당 · 음악 — 참부장이 고른 것만. 비어 있으면 안 보인다)
import sys,pathlib
p=pathlib.Path(sys.argv[1]);s=p.read_text(encoding='utf-8')
def once(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
once("function renderGate(){","/* 소개 코너: 참부장이 고른 것만 적는다(지어내지 않는다). k 라벨 · t 제목 · s 한 줄 · u 밖으로 나가는 주소(https). t가 빈 줄은 안 보이고, 다 비면 코너가 없다 */\nconst PICKS=[{k:'책',t:'',s:'',u:''},{k:'식당',t:'',s:'',u:''},{k:'음악',t:'',s:'',u:''}];\nconst gPicks=()=>{const L=(window.__picks||PICKS).filter(x=>x.t);return L.length?`<div class=\"gpick\">${L.map((x,i)=>{const ok=/^https:\\/\\//.test(x.u||''),tag=ok?'a':'div';return `<${tag} class=\"gp\"${ok?` href=\"${esc(x.u)}\" target=\"_blank\" rel=\"noopener\"`:''}><em>${i?'':'<i></i>'}${esc(x.k)}</em><b>${esc(x.t)}</b>${x.s?`<span>${esc(x.s)}</span>`:''}</${tag}>`}).join('')}</div>`:''};\nfunction renderGate(){")
once("<div class=\"gpair\">${PAIR.map(g=>tile(g,false)).join('')}</div>","<div class=\"gpair\">${PAIR.map(g=>tile(g,false)).join('')}</div>${gPicks()}")
once(".gpair{display:grid;",".gpick{margin:30px -20px 0;background:var(--deep);padding:14px 20px 22px}.gp{display:block;padding:18px 0 4px;text-decoration:none}.gp em{display:flex;align-items:center;gap:7px;font:500 11px/1 \"IBM Plex Sans KR\",sans-serif;font-style:normal;letter-spacing:.24em;color:#9FB8E0}.gp em i{width:5px;height:5px;border-radius:50%;background:var(--sig)}.gp b{display:block;font:400 21px/1.4 \"Gowun Batang\",serif;color:#fff;margin-top:9px;word-break:keep-all}.gp span{display:block;font:14px/1.6 \"Gowun Batang\",serif;color:#C9D8F0;margin-top:3px;word-break:keep-all}\n.gpair{display:grid;")
p.write_text(s,encoding='utf-8');print('ok')
