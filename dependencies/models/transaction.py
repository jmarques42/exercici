import enum
from datetime import datetime
from sqlalchemy import Integer, Numeric, ForeignKey, Enum, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from dependencies.core.database import Base


class TransactionStatus(str, enum.Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    from_account_id: Mapped[int] = mapped_column(Integer, ForeignKey("accounts.id"), nullable=False)
    to_account_id: Mapped[int] = mapped_column(Integer, ForeignKey("accounts.id"), nullable=False)
    amount: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    status: Mapped[TransactionStatus] = mapped_column(Enum(TransactionStatus), default=TransactionStatus.PENDING)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    from_account: Mapped["Account"] = relationship("Account", foreign_keys=[from_account_id], back_populates="sent_transactions")
    to_account: Mapped["Account"] = relationship("Account", foreign_keys=[to_account_id], back_populates="received_transactions")
