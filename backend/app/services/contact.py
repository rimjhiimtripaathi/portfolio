from sqlalchemy.orm import Session

from app.models.contact import ContactSubmission
from app.schemas.contact import ContactCreate


def create_submission(db: Session, data: ContactCreate) -> ContactSubmission:
    submission = ContactSubmission(**data.model_dump())
    db.add(submission)
    db.commit()
    db.refresh(submission)
    return submission
