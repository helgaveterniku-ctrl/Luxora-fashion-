from app import app

def login(client, username, password):
    return client.post("/login", data={"username": username, "password": password})

def test_customer_can_see_own_order():
    client = app.test_client()
    login(client, "ana", "ana09008")
    response = client.get("/orders/1")
    assert response.status_code == 200

def test_customer_cannot_see_other_order():
    client = app.test_client()
    login(client, "ana", "ana09008")
    response = client.get("/orders/3")
    assert response.status_code == 403

def test_employee_cannot_open_admin():
    client = app.test_client()
    login(client, "Samuel", "sam345")
    response = client.get("admin")
    assert response.status_code == 403

def test_admin_can_open_admin():
    client = app.test_client()
    login(client, "Roel", "ad123min")
    response = client.get("/admin")
    assert response.status_code == 200