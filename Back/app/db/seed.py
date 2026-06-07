from datetime import UTC, date, datetime, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import get_password_hash
from app.models import Medico, Paciente, Sede, Turno, Usuario


def seed_data(db: Session) -> None:
    exists = db.scalar(select(Usuario).limit(1))
    if exists:
        return

    sede = Sede(nombre="Sede Central", direccion="Av. Santa Fe 2500", ciudad="Buenos Aires")
    db.add(sede)
    db.flush()

    paciente = Paciente(
        dni="30123456",
        nombre="Maria",
        apellido="Gonzalez",
        fecha_nacimiento=date(1990, 5, 20),
        obra_social="OSDE",
        credencial="310-9210",
        telefono="+5491112345678",
        email="maria@email.com",
    )
    medico = Medico(
        nombre="Roberto",
        apellido="Gomez",
        especialidad="Cardiologia",
        matricula="MN12345",
        sede_id=sede.id,
        consultorio="4",
    )
    pediatra = Medico(
        nombre="Ana",
        apellido="Silva",
        especialidad="Pediatria",
        matricula="MN54321",
        sede_id=sede.id,
        consultorio="1",
    )
    db.add_all([paciente, medico, pediatra])
    db.flush()

    db.add_all(
        [
            Usuario(
                identifier="30123456",
                nombre="Maria Gonzalez",
                email="maria@email.com",
                rol="paciente",
                hashed_password=get_password_hash("paciente123"),
                paciente_id=paciente.id,
                sede_id=sede.id,
            ),
            Usuario(
                identifier="11222333",
                nombre="Laura Secretaria",
                email="secretaria@saludplus.com",
                rol="secretaria",
                hashed_password=get_password_hash("secretaria123"),
                sede_id=sede.id,
            ),
            Usuario(
                identifier="20333444",
                nombre="Dr. Roberto Gomez",
                email="medico@saludplus.com",
                rol="medico",
                hashed_password=get_password_hash("medico123"),
                medico_id=medico.id,
                sede_id=sede.id,
            ),
        ]
    )

    now = datetime.now(UTC).replace(second=0, microsecond=0)
    db.add_all(
        [
            Turno(
                codigo="A-012",
                paciente_id=paciente.id,
                medico_id=medico.id,
                sede_id=sede.id,
                fecha_hora=now + timedelta(hours=1),
                estado="confirmado",
                motivo="Control cardiologico",
                observaciones="",
                consultorio=medico.consultorio,
            ),
            Turno(
                codigo="B-045",
                paciente_id=paciente.id,
                medico_id=pediatra.id,
                sede_id=sede.id,
                fecha_hora=now + timedelta(hours=2),
                estado="pendiente",
                motivo="Consulta general",
                observaciones="",
                consultorio=pediatra.consultorio,
            ),
        ]
    )
    db.commit()
