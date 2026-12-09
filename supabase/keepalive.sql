-- Keep-alive for the free plan: Supabase pauses a project after 7 days
-- without activity. A weekly GitHub Action (.github/workflows/keepalive.yml)
-- calls keepalive_ping(), which updates the date below.
create table if not exists public.keepalive (
  id int primary key default 1 check (id = 1),
  last_ping timestamptz not null default now()
);
insert into public.keepalive (id) values (1) on conflict (id) do nothing;
alter table public.keepalive enable row level security;
create policy "anyone can read keepalive" on public.keepalive for select using (true);

create or replace function public.keepalive_ping()
returns timestamptz
language sql
security definer
set search_path = public
as $$
  update public.keepalive set last_ping = now() where id = 1 returning last_ping;
$$;
revoke all on function public.keepalive_ping() from public;
grant execute on function public.keepalive_ping() to anon, authenticated;
grant select on public.keepalive to anon, authenticated;
