-- 튜나문고 공개 판: 가게 기록(운영자만 쓰기) · 운영자 명단
-- Supabase 대시보드 SQL 편집기에서 한 번 돌린다. 운영자 전자우편은 이 파일에 쓰지 않고 맨 아래처럼 대시보드에서 넣는다.
create table if not exists shop_ops(email text primary key, ch text not null check (ch in ('tomato','tree')));
create table if not exists shop_doc(path text primary key, data jsonb not null, updated_at timestamptz default now());
alter table shop_ops enable row level security;   -- 정책 없음: API로는 아무도 못 읽는다
alter table shop_doc enable row level security;
create or replace function shop_is_op() returns text language sql security definer stable set search_path = public
 as $$ select ch from shop_ops where lower(email) = lower(coalesce(auth.jwt()->>'email','')) $$;
create or replace function shop_ops_ids() returns jsonb language sql security definer stable set search_path = public, auth
 as $$ select case when shop_is_op() is null then '{}'::jsonb else coalesce((select jsonb_object_agg(u.id::text, o.ch) from shop_ops o join auth.users u on lower(u.email)=lower(o.email)),'{}'::jsonb) end $$;
revoke all on function shop_ops_ids() from public; grant execute on function shop_is_op() to anon, authenticated; grant execute on function shop_ops_ids() to authenticated;
drop policy if exists shop_doc_r on shop_doc; drop policy if exists shop_doc_i on shop_doc; drop policy if exists shop_doc_u on shop_doc;
create policy shop_doc_r on shop_doc for select to authenticated using (shop_is_op() is not null);
create policy shop_doc_i on shop_doc for insert to authenticated with check (shop_is_op() is not null);
create policy shop_doc_u on shop_doc for update to authenticated using (shop_is_op() is not null) with check (shop_is_op() is not null);
do $$ begin alter publication supabase_realtime add table shop_doc; exception when duplicate_object then null; end $$;
-- 운영자 두 명(대시보드에서, 실제 주소로):
-- insert into shop_ops(email,ch) values ('주인@예시','tomato'),('예나@예시','tree');
-- Authentication → URL Configuration → Redirect URLs 에 https://tunaplan.github.io/shop/ 추가.
