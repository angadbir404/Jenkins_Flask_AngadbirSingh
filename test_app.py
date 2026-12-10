from app import app

def test_home():
    assert app.test_client().get("/").status_code == 200

def test_students():
    assert app.test_client().get("/api/students").status_code == 200
