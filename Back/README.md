# SaludPlus API

Backend FastAPI con PostgreSQL, Swagger y autenticacion JWT via cookies HttpOnly.

## Levantar en desarrollo

```powershell
cd C:\Users\tomas\Desktop\TP-IngSoftware
docker compose up -d postgres
cd Back
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

- Swagger: `http://localhost:8000/docs`
- OpenAPI JSON: `http://localhost:8000/openapi.json`
- Front servido por FastAPI: `http://localhost:8000/front/views/login.html`

## Usuarios semilla

- Paciente: `30123456` / `paciente123`
- Secretaria: `11222333` / `secretaria123`
- Medico: `20333444` / `medico123`

## Contratos principales

Login:

```json
{
  "identifier": "30123456",
  "password": "string"
}
```

Crear turno:

```json
{
  "paciente_id": 1,
  "medico_id": 1,
  "sede_id": 1,
  "fecha_hora": "2026-06-08T10:30:00-03:00",
  "motivo": "Control cardiologico",
  "observaciones": ""
}
```

Check-in kiosco:

```json
{
  "dni": "30123456",
  "sede_id": 1
}
```

Cambiar estado de turno:

```json
{
  "estado": "en_sala"
}
```

Estados soportados: `pendiente`, `confirmado`, `en_sala`, `llamando`, `atendido`, `ausente`, `cancelado`.

## Cookies

`POST /api/v1/auth/login` setea:

- `access_token`: JWT HttpOnly.
- `refresh_token`: JWT HttpOnly.
- `csrf_token`: cookie legible por JS.

Para requests mutantes autenticados, el front envia `X-CSRF-Token` con el valor de `csrf_token`.
