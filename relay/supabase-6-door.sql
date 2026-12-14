-- 6. 누구나 · 혼자서도 놓기 (12/14 참부장 「초대 링크 없어도, 혼자서도」)
-- Supabase → SQL Editor에 붙여 넣고 Run. 한 번이면 된다.
-- 누구나 쓰는 문 열쇠 하나를 keys에 넣는다. 비밀이 아니다(chain.js의 DOOR에 그대로 있다).
-- 초대 링크(#k=…)로 받은 옛 열쇠도 그대로 쓰인다.
insert into public.keys values (encode(extensions.digest('nn-open-door','sha256'),'hex'))
  on conflict do nothing;

-- 다시 닫으려면(초대받은 사람만 놓기로):
-- delete from public.keys where hash = encode(extensions.digest('nn-open-door','sha256'),'hex');
