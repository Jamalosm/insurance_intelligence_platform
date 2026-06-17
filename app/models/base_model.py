from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import DateTime

from datetime import datetime


class BaseModel:

    id = Column(Integer, primary_key=True)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )