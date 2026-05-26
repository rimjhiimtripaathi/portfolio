from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.blog import BlogPost
from app.schemas.blog import BlogPostCreate, BlogPostUpdate


def list_posts(db: Session, include_unpublished: bool = False) -> list[BlogPost]:
    stmt = select(BlogPost).order_by(BlogPost.created_at.desc())
    if not include_unpublished:
        stmt = stmt.where(BlogPost.published.is_(True))
    return list(db.execute(stmt).scalars().all())


def get_post_by_slug(db: Session, slug: str) -> BlogPost | None:
    return db.execute(select(BlogPost).where(BlogPost.slug == slug)).scalar_one_or_none()


def create_post(db: Session, data: BlogPostCreate) -> BlogPost:
    post = BlogPost(**data.model_dump())
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


def update_post(db: Session, post: BlogPost, data: BlogPostUpdate) -> BlogPost:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(post, field, value)
    db.commit()
    db.refresh(post)
    return post


def delete_post(db: Session, post: BlogPost) -> None:
    db.delete(post)
    db.commit()
