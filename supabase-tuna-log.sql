-- tu:na 방문 · 열람 기록 (모두의 것을 모아, 주인만 읽는다)
-- Supabase(nn-tuna) → SQL Editor에 붙여 넣고, 맨 아래 '여기에-나만-아는-말'을 바꾼 뒤 실행.
-- 그다음 내 폰에서 한 번 https://tunaplan.github.io/#me=그말 로 열면 그 폰에서만 정보 → 기록이 보인다.
create table if not exists tuna_log(id bigserial primary key, at timestamptz default now(), e jsonb);
alter table tuna_log enable row level security;
create table if not exists tuna_owner(phrase text primary key);
alter table tuna_owner enable row level security;

create or replace function tuna_log(pe jsonb) returns void language sql security definer set search_path=public as $$
  insert into tuna_log(e)
  select pe where pg_column_size(pe) < 2000
    and (select count(*) from tuna_log where at > now() - interval '1 minute') < 600;
$$;

create or replace function tuna_seen(p text) returns jsonb language sql security definer set search_path=public as $$
  select case when exists(select 1 from tuna_owner where phrase = p) then
    coalesce((select jsonb_agg(s.e || jsonb_build_object('at', (extract(epoch from s.at)*1000)::bigint) order by s.at desc)
              from (select * from tuna_log order by at desc limit 5000) s), '[]'::jsonb)
  end;
$$;

revoke all on function tuna_log(jsonb) from public; grant execute on function tuna_log(jsonb) to anon;
revoke all on function tuna_seen(text) from public; grant execute on function tuna_seen(text) to anon;

insert into tuna_owner values ('여기에-나만-아는-말') on conflict do nothing;
