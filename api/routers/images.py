from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from database import get_db

router = APIRouter(
    prefix="/images",
    tags=["Images"]
)


@router.get("/stats")
def image_statistics(db: Session = Depends(get_db)):

    query = text("""

    SELECT

        image_category,

        COUNT(*) AS total_images

    FROM analytics.fct_image_detections

    GROUP BY image_category

    ORDER BY total_images DESC;

    """)

    result = db.execute(query)

    return [
        dict(row._mapping)
        for row in result
    ]


@router.get("/top-objects")
def top_objects(db: Session = Depends(get_db)):

    query = text("""

    SELECT

        detected_class,

        COUNT(*) AS frequency

    FROM analytics.fct_image_detections

    GROUP BY detected_class

    ORDER BY frequency DESC

    LIMIT 10;

    """)

    result = db.execute(query)

    return [
        dict(row._mapping)
        for row in result
    ]