from collections.abc import Generator

from sqlalchemy.orm import Session

from customer_management_api.database import get_db


def get_db() -> Generator[Session, None, None]:
    db = get_db

    try:
        yield db
    finally:
        db.close()