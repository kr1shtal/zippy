from sqlalchemy.orm import Session

from app.models.models import Link
from app.schemas.schemas import LinkCreate


def get_link_by_code(db: Session, short_url: str) -> Link | None:
    return db.query(Link).filter(Link.short_url == short_url).first()


def get_link_by_long_url(db: Session, long_url: str) -> Link | None:
    return db.query(Link).filter(Link.long_url == long_url).first()


def get_links(db: Session, skip: int = 0, limit: int = 25) -> list[Link]:
    return db.query(Link).order_by(Link.id).offset(skip).limit(limit).all()


def create_link(db: Session, link: LinkCreate, short_url: str) -> Link:
    db_link = Link(long_url=str(link.long_url), short_url=short_url)
    db.add(db_link)
    db.commit()
    db.refresh(db_link)
    return db_link
