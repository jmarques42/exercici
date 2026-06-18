from pydantic import BaseModel, field_validator
from dependencies.models.account import AccountStatus


class AccountCreate(BaseModel):
    user_id: int
    balance: float = 0

    @field_validator("balance")
    @classmethod
    def balance_nao_negativo(cls, v: float) -> float:
        if v < 0:
            raise ValueError("Saldo inicial não pode ser negativo.")
        return v


class AccountStatusUpdate(BaseModel):
    status: AccountStatus


class AccountOut(BaseModel):
    id: int
    user_id: int
    balance: float
    status: AccountStatus

    model_config = {"from_attributes": True}
