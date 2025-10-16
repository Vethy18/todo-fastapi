def test_crud_task(client):
    # 🟢 CREATE
    r = client.post("/tasks/", json={"title": "Test task", "description": "desc"})
    assert r.status_code == 201
    data = r.json()
    task_id = data["id"]
    assert data["title"] == "Test task"

    #  READ ONE
    r = client.get(f"/tasks/{task_id}")
    assert r.status_code == 200
    assert r.json()["id"] == task_id

    # 🟣 UPDATE
    r = client.put(f"/tasks/{task_id}", json={"title": "Updated task", "description": "updated desc"})
    assert r.status_code == 200
    updated = r.json()
    assert updated["title"] == "Updated task"

    #  LIST ALL
    r = client.get("/tasks/")
    assert r.status_code == 200
    assert any(t["id"] == task_id for t in r.json())

    #  DELETE
    r = client.delete(f"/tasks/{task_id}")
    assert r.status_code == 204

    #  VERIFY DELETION
    r = client.get(f"/tasks/{task_id}")
    assert r.status_code == 404
