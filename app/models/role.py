from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy.orm import relationship
from app.db.base import Base


class Role(Base):

    __tablename__ = "roles"

    id = Column(Integer, primary_key=True)

    name = Column(
        String(50),
        nullable=False,
        unique=True
    )
    users = relationship(
        "User",
        back_populates="role"
    )