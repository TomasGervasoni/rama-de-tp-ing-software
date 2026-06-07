from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_openapi_contains_minimum_endpoints():
    schema = client.get("/openapi.json").json()
    paths = schema["paths"]

    expected = [
        "/api/v1/auth/login",
        "/api/v1/auth/logout",
        "/api/v1/auth/me",
        "/api/v1/pacientes/me",
        "/api/v1/pacientes",
        "/api/v1/medicos",
        "/api/v1/especialidades",
        "/api/v1/turnos",
        "/api/v1/turnos/{turno_id}/estado",
        "/api/v1/checkin",
        "/api/v1/sala-espera",
        "/api/v1/sala-espera/llamar-siguiente",
    ]

    for path in expected:
        assert path in paths
