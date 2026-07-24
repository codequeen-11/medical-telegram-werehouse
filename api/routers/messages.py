from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from database import get_db

router = APIRouter(
    prefix="/messages",
    tags=["Messages"]
)


@router.get("/top")
def top_messages(db: Session = Depends(get_db)):

    query = text("""

    SELECT

        message_id,

        message_text,

        view_count

    FROM analytics.fct_messages

    ORDER BY view_count DESC

    LIMIT 20;

    """)

    result = db.execute(query)

    return [
        dict(row._mapping)
        for row in result
    ]


@router.get("/search")
def search_messages(q: str,
                    db: Session = Depends(get_db)):

    query = text("""

    SELECT

        message_id,

        message_text,

        view_count

    FROM analytics.fct_messages

    WHERE message_text ILIKE :keyword

    LIMIT 20;

    """)

    result = db.execute(
        query,
        {"keyword": f"%{q}%"}
    )

    return [
        dict(row._mapping)
        for row in result
    ]