# SaludPlus JSON Contracts

## Auth User

```json
{
  "id": 1,
  "nombre": "Maria Gonzalez",
  "email": "maria@email.com",
  "rol": "paciente",
  "paciente_id": 1,
  "medico_id": null,
  "sede_id": 1
}
```

## Paciente

```json
{
  "id": 1,
  "dni": "30123456",
  "nombre": "Maria",
  "apellido": "Gonzalez",
  "fecha_nacimiento": "1990-05-20",
  "obra_social": "OSDE",
  "credencial": "310-9210",
  "telefono": "+5491112345678",
  "email": "maria@email.com"
}
```

## Medico

```json
{
  "id": 1,
  "nombre": "Roberto",
  "apellido": "Gomez",
  "especialidad": "Cardiologia",
  "matricula": "MN12345",
  "sede_id": 1,
  "consultorio": "4"
}
```

## Turno

```json
{
  "id": 101,
  "codigo": "A-012",
  "paciente_id": 1,
  "medico_id": 1,
  "sede_id": 1,
  "fecha_hora": "2026-06-08T10:30:00-03:00",
  "duracion_minutos": 30,
  "estado": "confirmado",
  "motivo": "Control cardiologico",
  "observaciones": "",
  "consultorio": "4",
  "paciente": "Maria Gonzalez",
  "medico": "Dr. Roberto Gomez",
  "especialidad": "Cardiologia"
}
```

## Sala de espera

```json
{
  "actual": {
    "codigo": "A-123",
    "destino": "Secretaria - Puesto 3",
    "consultorio": "3"
  },
  "recientes": [
    {
      "codigo": "B-442",
      "especialidad": "Ginecologia",
      "consultorio": "2",
      "llamado_hace_minutos": 2
    }
  ],
  "proximos": ["A-124", "B-443", "A-125"]
}
```
