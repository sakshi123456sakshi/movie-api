def test_crud_flow(client):
    payload = {
        "title": "The Matrix",
        "director": "Lana Wachowski, Lilly Wachowski",
        "releaseYear": 1999,
        "genre": "Sci-Fi",
        "rating": 9.5,
    }
    r = client.post("/movies/", json=payload)
    assert r.status_code == 201, r.text
    created = r.json()
    movie_id = created["id"]

    r = client.get(f"/movies/{movie_id}")
    assert r.status_code == 200
    data = r.json()
    assert data["title"] == "The Matrix"

    r = client.get("/movies/?page=1&page_size=10")
    assert r.status_code == 200
    listing = r.json()
    assert listing["meta"]["total"] >= 1

    upd = {"rating": 9.7}
    r = client.put(f"/movies/{movie_id}", json=upd)
    assert r.status_code == 200
    assert r.json()["rating"] == 9.7

    r = client.delete(f"/movies/{movie_id}")
    assert r.status_code == 204

    r = client.get(f"/movies/{movie_id}")
    assert r.status_code == 404

def test_validation_errors(client):
    bad = {"title": "Bad Movie", "rating": 15}
    r = client.post("/movies/", json=bad)
    assert r.status_code in (400, 422)

    r = client.get("/movies/?page=0&page_size=10")
    assert r.status_code == 400
