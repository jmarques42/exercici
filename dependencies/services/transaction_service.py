from sqlalchemy.orm import Session
from dependencies.models.account import AccountStatus
from dependencies.models.transaction import Transaction, TransactionStatus
from dependencies.core.exceptions import BusinessError, NotFoundError
from dependencies.repositories import account_repo, transaction_repo, audit_repo


def transfer(db: Session, from_account_id: int, to_account_id: int, amount: float) -> Transaction:
    from_account = account_repo.get_by_id(db, from_account_id)
    if not from_account:
        raise NotFoundError("Conta de origem", from_account_id)

    to_account = account_repo.get_by_id(db, to_account_id)
    if not to_account:
        raise NotFoundError("Conta de destino", to_account_id)

    # RN-001: conta de origem deve estar ativa
    if from_account.status != AccountStatus.ACTIVE:
        raise BusinessError(
            code="ACCOUNT_NOT_ACTIVE",
            message="A conta de origem não está ativa.",
            details={"account_id": from_account_id, "status": from_account.status},
        )

    # RN-002: conta de destino deve estar ativa
    if to_account.status != AccountStatus.ACTIVE:
        raise BusinessError(
            code="ACCOUNT_NOT_ACTIVE",
            message="A conta de destino não está ativa.",
            details={"account_id": to_account_id, "status": to_account.status},
        )

    # RN-003: saldo suficiente
    if float(from_account.balance) < amount:
        raise BusinessError(
            code="INSUFFICIENT_BALANCE",
            message="Saldo insuficiente para realizar a transferência.",
            details={"current_balance": float(from_account.balance), "requested_amount": amount},
        )

    transaction = transaction_repo.create(db, from_account_id, to_account_id, amount)

    from_account.balance = float(from_account.balance) - amount
    to_account.balance = float(to_account.balance) + amount
    transaction.status = TransactionStatus.COMPLETED

    audit_repo.log(db, "transaction", transaction.id, "COMPLETED", f"valor: {amount}")
    return transaction_repo.save(db, transaction)


def cancel(db: Session, transaction_id: int) -> Transaction:
    transaction = transaction_repo.get_by_id(db, transaction_id)
    if not transaction:
        raise NotFoundError("Transação", transaction_id)

    # RN-004: transação concluída não pode ser cancelada (estado terminal)
    if transaction.status == TransactionStatus.COMPLETED:
        raise BusinessError(
            code="TERMINAL_STATE",
            message="Transação já concluída não pode ser cancelada.",
            details={"transaction_id": transaction_id, "status": transaction.status},
        )

    if transaction.status == TransactionStatus.CANCELLED:
        raise BusinessError(
            code="ALREADY_CANCELLED",
            message="Transação já está cancelada.",
        )

    transaction.status = TransactionStatus.CANCELLED
    audit_repo.log(db, "transaction", transaction_id, "CANCELLED")
    return transaction_repo.save(db, transaction)


def get_all(db: Session, account_id: int | None, limit: int, offset: int) -> list[Transaction]:
    return transaction_repo.get_all(db, account_id=account_id, limit=limit, offset=offset)
