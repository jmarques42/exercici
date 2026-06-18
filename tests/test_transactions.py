import pytest


@pytest.fixture
def setup(client):
    u = client.post("/users/", json={"name": "Ana", "email": "ana@email.com"}).json()
    a1 = client.post("/accounts/", json={"user_id": u["id"], "balance": 500}).json()
    a2 = client.post("/accounts/", json={"user_id": u["id"], "balance": 0}).json()
    return a1, a2


def test_transferencia_ok(client, setup):
    a1, a2 = setup
    r = client.post("/transactions/", json={"from_account_id": a1["id"], "to_account_id": a2["id"], "amount": 100})
    assert r.status_code == 201
    assert r.json()["status"] == "completed"


def test_saldo_insuficiente(client, setup):
    a1, a2 = setup
    r = client.post("/transactions/", json={"from_account_id": a1["id"], "to_account_id": a2["id"], "amount": 9999})
    assert r.status_code == 400
    assert r.json()["error"] == "INSUFFICIENT_BALANCE"


def test_transferencia_para_si_mesmo(client, setup):
    a1, _ = setup
    r = client.post("/transactions/", json={"from_account_id": a1["id"], "to_account_id": a1["id"], "amount": 10})
    assert r.status_code == 422


def test_valor_zero_invalido(client, setup):
    a1, a2 = setup
    r = client.post("/transactions/", json={"from_account_id": a1["id"], "to_account_id": a2["id"], "amount": 0})
    assert r.status_code == 422


def test_conta_inativa_bloqueada(client, setup):
    a1, a2 = setup
    client.patch(f"/accounts/{a1['id']}/status", json={"status": "inactive"})
    r = client.post("/transactions/", json={"from_account_id": a1["id"], "to_account_id": a2["id"], "amount": 10})
    assert r.status_code == 400
    assert r.json()["error"] == "ACCOUNT_NOT_ACTIVE"


def test_cancelar_transacao_concluida(client, setup):
    a1, a2 = setup
    t = client.post("/transactions/", json={"from_account_id": a1["id"], "to_account_id": a2["id"], "amount": 50}).json()
    r = client.patch(f"/transactions/{t['id']}/cancel")
    assert r.status_code == 400
    assert r.json()["error"] == "TERMINAL_STATE"


def test_listar_transacoes_paginado(client, setup):
    a1, a2 = setup
    for _ in range(3):
        client.post("/transactions/", json={"from_account_id": a1["id"], "to_account_id": a2["id"], "amount": 1})
    r = client.get("/transactions/?limit=2&offset=0")
    assert r.status_code == 200
    assert len(r.json()) == 2
