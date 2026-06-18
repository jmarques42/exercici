"""migration 2 - indice em transactions por conta

Revision ID: 002
Revises: 001
Create Date: 2024-01-02 00:00:00

Justificativa: O endpoint de extrato filtra transações por account_id com frequência.
Sem índice, isso vira full scan na tabela. Índice composto cobre os dois lados.
"""
from alembic import op

revision = "002"
down_revision = "001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_index("ix_transactions_from_account", "transactions", ["from_account_id"])
    op.create_index("ix_transactions_to_account", "transactions", ["to_account_id"])


def downgrade() -> None:
    op.drop_index("ix_transactions_from_account", table_name="transactions")
    op.drop_index("ix_transactions_to_account", table_name="transactions")
