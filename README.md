# Sistema Financeiro — FastAPI

API REST para gerenciamento de contas e transferências financeiras.

## Domínio

Usuários possuem contas bancárias. Contas podem transferir saldo entre si. Todas as ações relevantes são auditadas.

## Diagrama ER (ASCII)

```
┌─────────────┐       ┌──────────────────┐       ┌─────────────────────┐
│    User     │       │    Account       │       │    Transaction      │
│─────────────│       │──────────────────│       │─────────────────────│
│ id (PK)     │ 1   N │ id (PK)          │ 1   N │ id (PK)             │
│ name        │───────│ user_id (FK)     │───────│ from_account_id(FK) │
│ email       │       │ balance          │       │ to_account_id  (FK) │
└─────────────┘       │ status           │       │ amount              │
                      └──────────────────┘       │ status              │
                                                 │ created_at          │
                                                 └─────────────────────┘

┌──────────────────┐
│   AuditLog       │
│──────────────────│
│ id (PK)          │
│ entity           │  ← "account" ou "transaction"
│ entity_id        │
│ action           │
│ detail           │
│ created_at       │
└──────────────────┘
```

## Como rodar

```bash
cp .env.example .env
docker compose up --build
```

Acesse: http://localhost:8000/docs

Rodar testes dentro do container:
```bash
docker compose run api pytest
```

## Regras de Negócio

| ID | Regra |
|----|-------|
| RN-001 | Conta de origem deve estar ativa para transferir |
| RN-002 | Conta de destino deve estar ativa para receber |
| RN-003 | Saldo deve ser suficiente para a transferência |
| RN-004 | Transação concluída não pode ser cancelada (estado terminal) |
| RN-005 | Não é possível transferir para a própria conta |
| RN-006 | Conta bloqueada não pode mudar de estado (estado terminal) |

## Estados das Entidades

**Account:** `active` ↔ `inactive` → `blocked` (terminal)

**Transaction:** `pending` → `completed` (terminal) | `cancelled`

## Decisões de Design

- **Regras no service, nunca no router:** routers apenas orquestram chamadas.
- **Validators Pydantic para formato** (valor > 0, contas diferentes), **service para regras de negócio** (saldo, status).
- **Migration 2** adicionou índices pois extrato por conta é a query mais frequente — sem índice vira full scan.
- **AuditLog** permite rastrear divergências de saldo sem depender de logs de aplicação.
- **Race condition:** em produção, usaria `SELECT FOR UPDATE` na conta antes de debitar. Para o escopo do exercício, a transação do SQLAlchemy já provê isolamento básico.

## Cenários de Borda Tratados

1. **Conta zerada:** retorna `INSUFFICIENT_BALANCE` com saldo atual nos detalhes.
2. **Conta em estado terminal (blocked):** qualquer transição retorna `INVALID_STATUS_TRANSITION`.
3. **Transação concluída:** tentativa de cancelar retorna `TERMINAL_STATE`.
