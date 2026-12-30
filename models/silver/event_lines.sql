with current_lines as (
  select * except (load_rank)
  from (
    select
      *,
      rank() over (partition by source_file order by loaded_at desc) as load_rank
    from {{ source('bronze', 'retrosheet_event_lines') }}
  )
  where load_rank = 1
),

w_recent_id as (
  select
    source_file, line_number, raw_line, loaded_at,
    case when starts_with(raw_line, 'id,')
      then split(raw_line, ',')[safe_offset(1)]
    end as id_marker
  from current_lines
)

select
  source_file, line_number, raw_line, loaded_at,
  last_value(id_marker ignore nulls) over (
    partition by source_file
    order by line_number
    rows between unbounded preceding and current row
  ) as game_id
from w_recent_id