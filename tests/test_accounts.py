import pytest


@pytest.fixture
def user(client):
    r = client.post("/users/", json={"name": "Ana", "email": "ana@email.com"})
    return r.json()


def test_criar_conta(client, user):
    r = client.post("/accounts/", json={"user_id": user["id"], "balance": 100})
    assert r.status_code == 201
    assert r.json()["balance"] == 100


def test_saldo_inicial_negativo_invalido(client, user):
    r = client.post("/accounts/", json={"user_id": user["id"], "balance": -50})
    assert r.status_code == 422


def test_usuario_inexistente(client):
    r = client.post("/accounts/", json={"user_id": 9999, "balance": 0})
    assert r.status_code == 404


def test_transicao_status_valida(client, user):
    acc = client.post("/accounts/", json={"user_id": user["id"], "balance": 0}).json()
    r = client.patch(f"/accounts/{acc['id']}/status", json={"status": "inactive"})
    assert r.status_code == 200
    assert r.json()["status"] == "inactive"


def test_transicao_status_invalida(client, user):
    acc = client.post("/accounts/", json={"user_id": user["id"], "balance": 0}).json()
    # blocked é terminal, não pode voltar
    client.patch(f"/accounts/{acc['id']}/status", json={"status": "blocked"})
    r = client.patch(f"/accounts/{acc['id']}/status", json={"status": "active"})
    assert r.status_code == 400
    assert r.json()["error"] == "INVALID_STATUS_TRANSITION"


def test_listar_contas_com_filtro(client, user):
    client.post("/accounts/", json={"user_id": user["id"], "balance": 0})
    r = client.get("/accounts/?status=active")
    assert r.status_code == 200
    assert all(a["status"] == "active" for a in r.json())
