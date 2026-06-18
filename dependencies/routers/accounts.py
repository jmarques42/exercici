from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from dependencies.core.database import get_db
from dependencies.schemas.account import AccountCreate, AccountOut, AccountStatusUpdate
from dependencies.models.account import AccountStatus
from dependencies.services import account_service

router = APIRouter(prefix="/accounts", tags=["accounts"])


@router.post("/", response_model=AccountOut, status_code=201)
def create_account(body: AccountCreate, db: Session = Depends(get_db)) -> AccountOut:
    return account_service.create_account(db, user_id=body.user_id, balance=body.balance)


@router.get("/", response_model=list[AccountOut])
def list_accounts(
    status: AccountStatus | None = Query(None),
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
) -> list[AccountOut]:
    return account_service.get_all(db, status=status, limit=limit, offset=offset)


@router.patch("/{account_id}/status", response_model=AccountOut)
def update_status(account_id: int, body: AccountStatusUpdate, db: Session = Depends(get_db)) -> AccountOut:
    return account_service.update_status(db, account_id=account_id, new_status=body.status)
