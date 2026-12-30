async def test_seats_counts_only_confirmed(client, app):
    await app.state.db.execute(
        "INSERT INTO bookings (workshop_id, user_id, status) VALUES (2, 'alice', 'confirmed')"
    )
    await app.state.db.execute(
        "INSERT INTO bookings (workshop_id, user_id, status) VALUES (2, 'bob', 'cancelled')"
    )
    r = await client.get("/api/workshops/2/seats")
    assert r.status_code == 200
    assert r.json() == {"capacity": 2, "taken": 1, "remaining": 1}


async def test_seats_empty_workshop(client):
    r = await client.get("/api/workshops/1/seats")
    assert r.status_code == 200
    assert r.json() == {"capacity": 5, "taken": 0, "remaining": 5}


async def test_seats_missing_workshop_is_404(client):
    r = await client.get("/api/workshops/999/seats")
    assert r.status_code == 404
