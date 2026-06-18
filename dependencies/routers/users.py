from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from dependencies.core.database import get_db
from dependencies.schemas.user import UserCreate, UserOut
from dependencies.services import user_service

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=UserOut, status_code=201)
def create_user(body: UserCreate, db: Session = Depends(get_db)) -> UserOut:
    return user_service.create_user(db, name=body.name, email=body.email)


@router.get("/", response_model=list[UserOut])
def list_users(db: Session = Depends(get_db)) -> list[UserOut]:
    return user_service.get_all(db)
