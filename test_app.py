from app import health_check

def test_health_check():
    assert health_check() == "Application is running successfully!"
