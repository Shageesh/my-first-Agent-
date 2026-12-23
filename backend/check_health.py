from backend.main import startup, app

# Run startup handlers
startup()

from fastapi.testclient import TestClient

with TestClient(app) as client:
    print(client.get('/health').json())
