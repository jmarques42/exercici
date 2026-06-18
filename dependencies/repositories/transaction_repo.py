from sqlalchemy.orm import Session
from dependencies.models.transaction import Transaction, TransactionStatus


def get_by_id(db: Session, transaction_id: int) -> Transaction | None:
    return db.query(Transaction).filter(Transaction.id == transaction_id).first()


def get_all(db: Session, account_id: int | None = None, limit: int = 10, offset: int = 0) -> list[Transaction]:
    q = db.query(Transaction)
    if account_id:
        q = q.filter(
            (Transaction.from_account_id == account_id) | (Transaction.to_account_id == account_id)
        )
    return q.order_by(Transaction.created_at.desc()).offset(offset).limit(limit).all()


def create(db: Session, from_account_id: int, to_account_id: int, amount: float) -> Transaction:
    t = Transaction(from_account_id=from_account_id, to_account_id=to_account_id, amount=amount)
    db.add(t)
    db.flush()
    return t


def save(db: Session, transaction: Transaction) -> Transaction:
    db.commit()
    db.refresh(transaction)
    return transaction
