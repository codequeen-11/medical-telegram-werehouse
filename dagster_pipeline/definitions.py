from dagster import Definitions

from .assets import (
    # telegram_scraping,
    load_raw_database,
    image_detection,
    load_image_database,
    dbt_transformation
)

defs = Definitions(

    assets=[

        # telegram_scraping,

        load_raw_database,

        image_detection,

        load_image_database,

        dbt_transformation

    ]

) 