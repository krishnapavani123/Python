from app.main import app

def test_health_check():
    client = app.test_client()
    response = client.get("/api/stats/unknown")
    assert response.status_code == 404
