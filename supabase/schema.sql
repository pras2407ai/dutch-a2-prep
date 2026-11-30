-- Shared progress board for PD and CM.
-- Anyone with the app can READ the board. Writing goes only through
-- record_result(), which checks the household code on the server.

create table if not exists learners (name text primary key);
insert into learners (name) values ('PD'), ('CM') on conflict do nothing;

create table if not exists results (
  learner text not null references learners(name),
  module_id text not null,
  best_score int not null check (best_score between 0 and 5),
  passed boolean not null default false,
  attempts int not null default 0,
  updated_at timestamptz not null default now(),
  primary key (learner, module_id)
);

create table if not exists study_days (
  learner text not null references learners(name),
  day date not null,
  primary key (learner, day)
);

-- Holds the sha256 of the household code. No policies, so it can't be read from the app.
create table if not exists household (code_hash text not null);

alter table learners enable row level security;
alter table results enable row level security;
alter table study_days enable row level security;
alter table household enable row level security;

create policy "board is readable" on learners for select to anon, authenticated using (true);
create policy "board is readable" on results for select to anon, authenticated using (true);
create policy "board is readable" on study_days for select to anon, authenticated using (true);

create or replace function check_code(p_code text) returns boolean
language sql security definer set search_path = public stable as $$
  select exists (select 1 from household where code_hash = encode(sha256(convert_to(p_code, 'UTF8')), 'hex'));
$$;

create or replace function record_result(p_code text, p_learner text, p_module text, p_score int, p_passed boolean, p_day date)
returns void language plpgsql security definer set search_path = public as $$
begin
  if not check_code(p_code) then raise exception 'bad household code'; end if;
  if p_score < 0 or p_score > 5 then raise exception 'bad score'; end if;
  insert into results as r (learner, module_id, best_score, passed, attempts, updated_at)
  values (p_learner, p_module, p_score, p_passed, 1, now())
  on conflict (learner, module_id) do update
    set best_score = greatest(r.best_score, excluded.best_score),
        passed = r.passed or excluded.passed,
        attempts = r.attempts + 1,
        updated_at = now();
  insert into study_days (learner, day) values (p_learner, p_day) on conflict do nothing;
end;
$$;

revoke all on function check_code(text) from public;
revoke all on function record_result(text, text, text, int, boolean, date) from public;
grant execute on function check_code(text) to anon, authenticated;
grant execute on function record_result(text, text, text, int, boolean, date) to anon, authenticated;

-- Set the household code once (run separately, replacing the code):
-- insert into household (code_hash) values (encode(sha256(convert_to('your-code', 'UTF8')), 'hex'));

-- Study plans (exam dates, minutes per day, days per week), one per learner.
create table if not exists plans (
  learner text primary key references learners(name),
  plan jsonb not null,
  updated_at timestamptz not null default now()
);
alter table plans enable row level security;
create policy "board is readable" on plans for select to anon, authenticated using (true);

create or replace function save_plan(p_code text, p_learner text, p_plan jsonb)
returns void language plpgsql security definer set search_path = public as $$
begin
  if not check_code(p_code) then raise exception 'bad household code'; end if;
  if octet_length(p_plan::text) > 4000 then raise exception 'plan too large'; end if;
  insert into plans (learner, plan, updated_at) values (p_learner, p_plan, now())
  on conflict (learner) do update set plan = excluded.plan, updated_at = now();
end;
$$;
revoke all on function save_plan(text, text, jsonb) from public;
grant execute on function save_plan(text, text, jsonb) to anon, authenticated;
