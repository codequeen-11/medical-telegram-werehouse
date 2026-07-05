with channels as (

    select
        channel_name,
        min(message_date) as first_post_date,
        max(message_date) as last_post_date,
        count(*) as total_posts,
        avg(view_count) as avg_views

    from {{ ref('stg_telegram_messages') }}

    group by channel_name

)

select

    {{ dbt_utils.generate_surrogate_key(['channel_name']) }} as channel_key,

    channel_name,

    case
        when lower(channel_name) like '%chemed%' then 'Pharmaceutical'
        when lower(channel_name) like '%pharma%' then 'Pharmaceutical'
        when lower(channel_name) like '%lobelia%' then 'Cosmetics'
        else 'Medical'
    end as channel_type,

    first_post_date,

    last_post_date,

    total_posts,

    round(avg_views,2) as avg_views

from channels