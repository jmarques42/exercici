from sqlalchemy.orm import Session
from dependencies.models.account import Account, AccountStatus
from dependencies.core.exceptions import BusinessError, NotFoundError
from dependencies.repositories import account_repo, user_repo, audit_repo

TERMINAL_STATUSES = {AccountStatus.BLOCKED}

ALLOWED_TRANSITIONS = {
    AccountStatus.ACTIVE: {AccountStatus.INACTIVE, AccountStatus.BLOCKED},
    AccountStatus.INACTIVE: {AccountStatus.ACTIVE},
    AccountStatus.BLOCKED: set(),  # estado terminal
}


def create_account(db: Session, user_id: int, balance: float) -> Account:
    user = user_repo.get_by_id(db, user_id)
    if not user:
        raise NotFoundError("Usuário", user_id)
    account = account_repo.create(db, user_id=user_id, balance=balance)
    audit_repo.log(db, "account", account.id, "CREATED", f"saldo inicial: {balance}")
    db.commit()
    return account


def update_status(db: Session, account_id: int, new_status: AccountStatus) -> Account:
    account = account_repo.get_by_id(db, account_id)
    if not account:
        raise NotFoundError("Conta", account_id)

    allowed = ALLOWED_TRANSITIONS.get(account.status, set())
    if new_status not in allowed:
        raise BusinessError(
            code="INVALID_STATUS_TRANSITION",
            message=f"Transição de '{account.status}' para '{new_status}' não é permitida.",
            details={"current_status": account.status, "requested_status": new_status},
        )

    old = account.status
    account.status = new_status
    audit_repo.log(db, "account", account_id, "STATUS_CHANGED", f"{old} -> {new_status}")
    return account_repo.save(db, account)


def get_all(db: Session, status: AccountStatus | None, limit: int, offset: int) -> list[Account]:
    return account_repo.get_all(db, status=status, limit=limit, offset=offset)
