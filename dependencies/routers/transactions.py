from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from dependencies.core.database import get_db
from dependencies.schemas.transaction import TransactionCreate, TransactionOut
from dependencies.services import transaction_service

router = APIRouter(prefix="/transactions", tags=["transactions"])


@router.post("/", response_model=TransactionOut, status_code=201)
def transfer(body: TransactionCreate, db: Session = Depends(get_db)) -> TransactionOut:
    return transaction_service.transfer(
        db,
        from_account_id=body.from_account_id,
        to_account_id=body.to_account_id,
        amount=body.amount,
    )


@router.get("/", response_model=list[TransactionOut])
def list_transactions(
    account_id: int | None = Query(None),
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
) -> list[TransactionOut]:
    return transaction_service.get_all(db, account_id=account_id, limit=limit, offset=offset)


@router.patch("/{transaction_id}/cancel", response_model=TransactionOut)
def cancel(transaction_id: int, db: Session = Depends(get_db)) -> TransactionOut:
    return transaction_service.cancel(db, transaction_id=transaction_id)
