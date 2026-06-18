import enum
from sqlalchemy import String, Integer, Numeric, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from dependencies.core.database import Base


class AccountStatus(str, enum.Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    BLOCKED = "blocked"


class Account(Base):
    __tablename__ = "accounts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    balance: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False, default=0)
    status: Mapped[AccountStatus] = mapped_column(Enum(AccountStatus), default=AccountStatus.ACTIVE)

    user: Mapped["User"] = relationship("User", back_populates="accounts")
    sent_transactions: Mapped[list["Transaction"]] = relationship("Transaction", foreign_keys="Transaction.from_account_id", back_populates="from_account")
    received_transactions: Mapped[list["Transaction"]] = relationship("Transaction", foreign_keys="Transaction.to_account_id", back_populates="to_account")
