from app.db.database import Base
from sqlalchemy import Column, DateTime, Integer, String, func


class Link(Base):
    __tablename__ = "links"

    id = Column(Integer, primary_key=True, index=True)
    long_url = Column(String, nullable=False)
    short_url = Column(String, nullable=False, unique=True, index=True)
    clicks = Column(Integer, nullable=False, default=0)
    visited_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
