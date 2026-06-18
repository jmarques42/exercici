from fastapi import FastAPI
from dependencies.core.exceptions import BusinessError, business_error_handler
from dependencies.routers import users, accounts, transactions

app = FastAPI(title="Sistema Financeiro", version="1.0.0")

app.add_exception_handler(BusinessError, business_error_handler)

app.include_router(users.router)
app.include_router(accounts.router)
app.include_router(transactions.router)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
