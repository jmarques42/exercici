from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from dependencies.core.database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)

    accounts: Mapped[list["Account"]] = relationship("Account", back_populates="user")
