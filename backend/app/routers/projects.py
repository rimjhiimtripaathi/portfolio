from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.project import RepoResponse
from app.services import github as github_service

router = APIRouter(prefix='/api/projects', tags=['projects'])


@router.get('', response_model=list[RepoResponse])
def list_projects(db: Session = Depends(get_db)):
    try:
        return github_service.get_projects(db)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail=str(e))
