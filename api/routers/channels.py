from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from database import get_db

router = APIRouter(
    prefix="/channels",
    tags=["Channels"]
)


@router.get("/")
def channel_summary(db: Session = Depends(get_db)):

    query = text("""

    SELECT
        channel_name,
        total_posts,
        avg_views
    FROM analytics.dim_channels
    ORDER BY total_posts DESC;

    """)

    result = db.execute(query)

    return [
        dict(row._mapping)
        for row in result
    ]