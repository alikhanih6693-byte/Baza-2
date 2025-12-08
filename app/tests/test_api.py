import pytest

@pytest.mark.asyncio
async def test_register_and_login(client):
    # register
    r = await client.post("/auth/register", json={"email":"test1@example.com","password":"pass123","name":"Test"})
    assert r.status_code == 200
    data = r.json()
    assert data["email"] == "test1@example.com"

    # login
    r2 = await client.post("/auth/login", data={"username":"test1@example.com","password":"pass123"})
    assert r2.status_code == 200
    token = r2.json()["access_token"]
    assert token
