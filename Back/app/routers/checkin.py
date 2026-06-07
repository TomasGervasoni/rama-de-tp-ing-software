from datetime import UTC, datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models import Paciente, SalaLlamado, Turno
from app.schemas import CheckinRequest, CheckinResponse

router = APIRouter(prefix="/checkin", tags=["checkin"])


@router.post("", response_model=CheckinResponse)
def checkin(payload: CheckinRequest, db: Session = Depends(get_db)) -> CheckinResponse:
    paciente = db.scalar(select(Paciente).where(Paciente.dni == payload.dni))
    if not paciente:
        raise HTTPException(status_code=404, detail="No encontramos un paciente con ese DNI")

    now = datetime.now(UTC)
    turno = db.scalar(
        select(Turno)
        .where(
            Turno.paciente_id == paciente.id,
            Turno.sede_id == payload.sede_id,
            Turno.fecha_hora >= now - timedelta(hours=2),
            Turno.estado.in_(["pendiente", "confirmado"]),
        )
        .order_by(Turno.fecha_hora)
        .limit(1)
    )
    if not turno:
        raise HTTPException(status_code=404, detail="No hay turnos activos para registrar")

    turno.estado = "en_sala"
    codigo_llamado = f"T-{turno.id:02d}"
    db.add(
        SalaLlamado(
            turno_id=turno.id,
            codigo=codigo_llamado,
            destino=f"Consultorio {turno.consultorio}",
            consultorio=turno.consultorio,
            especialidad=turno.medico.especialidad,
        )
    )
    db.commit()
    return CheckinResponse(
        turno_id=turno.id,
        codigo_llamado=codigo_llamado,
        paciente=f"{paciente.nombre} {paciente.apellido}",
        medico=f"Dr. {turno.medico.nombre} {turno.medico.apellido}",
        consultorio=turno.consultorio,
        estado=turno.estado,
    )
