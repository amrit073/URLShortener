from app.utils.database import get_db
from typing import Optional


def create_url(original_url: str) -> int:
    """Create a new URL record and return the row ID."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO urls (original_url) VALUES (?)", (original_url,))
        conn.commit()
        row_id = cursor.lastrowid

    assert row_id is not None, "Row id is always set after insert"
    return row_id


def get_url_by_id_and_increment(url_id: int) -> Optional[str]:
    """Get URL by ID and atomically increment visit count. Returns original_url or None if not found."""
    with get_db() as conn:
        cursor = conn.cursor()
        # Use a single SQL statement to update and return the original URL
        cursor.execute(
            """
            UPDATE urls 
            SET visit_count = visit_count + 1 
            WHERE id = ? 
            RETURNING original_url
        """,
            (url_id,),
        )
        result = cursor.fetchone()
        conn.commit()
        return result[0] if result else None
