from backend.main import startup, app

# Run startup explicitly and print any side effects
startup()

from fastapi.testclient import TestClient

with TestClient(app) as client:
    print('health ->', client.get('/health').json())
