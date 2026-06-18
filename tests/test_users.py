def test_criar_usuario(client):
    r = client.post("/users/", json={"name": "Ana", "email": "ana@email.com"})
    assert r.status_code == 201
    assert r.json()["email"] == "ana@email.com"


def test_email_duplicado(client):
    client.post("/users/", json={"name": "Ana", "email": "ana@email.com"})
    r = client.post("/users/", json={"name": "Ana2", "email": "ana@email.com"})
    assert r.status_code == 400
    assert r.json()["error"] == "EMAIL_ALREADY_EXISTS"


def test_listar_usuarios(client):
    client.post("/users/", json={"name": "Ana", "email": "ana@email.com"})
    r = client.get("/users/")
    assert r.status_code == 200
    assert len(r.json()) == 1
