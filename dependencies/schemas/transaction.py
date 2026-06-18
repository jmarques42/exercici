from pydantic import BaseModel, field_validator, model_validator
from dependencies.models.transaction import TransactionStatus
from datetime import datetime


class TransactionCreate(BaseModel):
    from_account_id: int
    to_account_id: int
    amount: float

    @field_validator("amount")
    @classmethod
    def amount_positivo(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("O valor da transferência deve ser maior que zero.")
        return v

    @model_validator(mode="after")
    def contas_diferentes(self) -> "TransactionCreate":
        if self.from_account_id == self.to_account_id:
            raise ValueError("Não é possível transferir para a própria conta.")
        return self


class TransactionOut(BaseModel):
    id: int
    from_account_id: int
    to_account_id: int
    amount: float
    status: TransactionStatus
    created_at: datetime

    model_config = {"from_attributes": True}
