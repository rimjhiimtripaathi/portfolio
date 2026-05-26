from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.blog import BlogPostCreate, BlogPostListResponse, BlogPostResponse, BlogPostUpdate
from app.services import blog as blog_service

router = APIRouter(prefix='/api/blog', tags=['blog'])


@router.get('', response_model=list[BlogPostListResponse])
def list_posts(db: Session = Depends(get_db)):
    return blog_service.list_posts(db)


@router.get('/{slug}', response_model=BlogPostResponse)
def get_post(slug: str, db: Session = Depends(get_db)):
    post = blog_service.get_post_by_slug(db, slug)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Post not found')
    return post


@router.post('', response_model=BlogPostResponse, status_code=status.HTTP_201_CREATED)
def create_post(data: BlogPostCreate, db: Session = Depends(get_db)):
    existing = blog_service.get_post_by_slug(db, data.slug)
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Slug already exists')
    return blog_service.create_post(db, data)


@router.put('/{slug}', response_model=BlogPostResponse)
def update_post(slug: str, data: BlogPostUpdate, db: Session = Depends(get_db)):
    post = blog_service.get_post_by_slug(db, slug)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Post not found')
    if data.slug and data.slug != slug:
        existing = blog_service.get_post_by_slug(db, data.slug)
        if existing:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Slug already exists')
    return blog_service.update_post(db, post, data)


@router.delete('/{slug}', status_code=status.HTTP_204_NO_CONTENT)
def delete_post(slug: str, db: Session = Depends(get_db)):
    post = blog_service.get_post_by_slug(db, slug)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Post not found')
    blog_service.delete_post(db, post)
