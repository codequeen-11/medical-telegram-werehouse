
with image_detections as (

    select *

    from {{ source('raw', 'image_detections') }}

),

messages as (

    select *

    from {{ ref('fct_messages') }}

)

select

    img.message_id,

    msg.channel_key,

    msg.date_key,

    img.detected_class,

    img.confidence_score,

    img.image_category

from image_detections img

inner join messages msg

    on img.message_id = msg.message_id