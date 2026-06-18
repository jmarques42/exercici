from sqlalchemy.orm import Session
from dependencies.models.account import Account, AccountStatus


def get_by_id(db: Session, account_id: int) -> Account | None:
    return db.query(Account).filter(Account.id == account_id).first()


def get_by_user(db: Session, user_id: int) -> list[Account]:
    return db.query(Account).filter(Account.user_id == user_id).all()


def get_all(db: Session, status: AccountStatus | None = None, limit: int = 10, offset: int = 0) -> list[Account]:
    q = db.query(Account)
    if status:
        q = q.filter(Account.status == status)
    return q.offset(offset).limit(limit).all()


def create(db: Session, user_id: int, balance: float) -> Account:
    account = Account(user_id=user_id, balance=balance)
    db.add(account)
    db.commit()
    db.refresh(account)
    return account


def save(db: Session, account: Account) -> Account:
    db.commit()
    db.refresh(account)
    return account
