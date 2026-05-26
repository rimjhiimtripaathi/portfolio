from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.contact import ContactCreate, ContactResponse
from app.services import contact as contact_service

router = APIRouter(prefix='/api/contact', tags=['contact'])


@router.post('', response_model=ContactResponse, status_code=status.HTTP_201_CREATED)
def submit_contact(data: ContactCreate, db: Session = Depends(get_db)):
    return contact_service.create_submission(db, data)
