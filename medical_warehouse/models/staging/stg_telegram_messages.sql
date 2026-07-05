with source as (

    select *
    from {{ source('raw', 'telegram_messages') }}

),

cleaned as (

    select

        message_id,

        channel_name,

        cast(message_date as timestamp) as message_date,

        trim(message_text) as message_text,

        cast(views as integer) as view_count,

        cast(forwards as integer) as forward_count,

        cast(has_media as boolean) as has_media,

        image_path,

        length(coalesce(message_text, '')) as message_length,

        case
            when image_path is not null then true
            else false
        end as has_image

    from source

    where message_text is not null

)

select *
from cleaned