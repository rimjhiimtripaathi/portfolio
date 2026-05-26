from datetime import datetime

from pydantic import BaseModel


class BlogPostBase(BaseModel):
    title: str
    content: str
    published: bool = False


class BlogPostCreate(BlogPostBase):
    slug: str


class BlogPostUpdate(BaseModel):
    title: str | None = None
    slug: str | None = None
    content: str | None = None
    published: bool | None = None


class BlogPostResponse(BlogPostBase):
    id: str
    slug: str
    created_at: datetime
    updated_at: datetime

    model_config = {'from_attributes': True}


class BlogPostListResponse(BaseModel):
    id: str
    title: str
    slug: str
    published: bool
    created_at: datetime

    model_config = {'from_attributes': True}
