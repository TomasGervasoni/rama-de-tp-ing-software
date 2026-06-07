from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.deps import get_current_user, require_roles
from app.models import Medico, Paciente, Turno, Usuario
from app.schemas import TurnoCreate, TurnoEstadoUpdate, TurnoOut

router = APIRouter(prefix="/turnos", tags=["turnos"])


def to_turno_out(turno: Turno) -> TurnoOut:
    return TurnoOut(
        id=turno.id,
        codigo=turno.codigo,
        paciente_id=turno.paciente_id,
        medico_id=turno.medico_id,
        sede_id=turno.sede_id,
        fecha_hora=turno.fecha_hora,
        duracion_minutos=turno.duracion_minutos,
        estado=turno.estado,
        motivo=turno.motivo,
        observaciones=turno.observaciones,
        consultorio=turno.consultorio,
        paciente=f"{turno.paciente.nombre} {turno.paciente.apellido}",
        medico=f"Dr. {turno.medico.nombre} {turno.medico.apellido}",
        especialidad=turno.medico.especialidad,
    )


def next_code(db: Session) -> str:
    total = db.scalar(select(func.count(Turno.id))) or 0
    return f"A-{total + 1:03d}"


@router.get("", response_model=list[TurnoOut])
def listar_turnos(
    estado: str | None = None,
    fecha_desde: datetime | None = None,
    fecha_hasta: datetime | None = None,
    db: Session = Depends(get_db),
    user: Usuario = Depends(get_current_user),
) -> list[TurnoOut]:
    query = select(Turno).order_by(Turno.fecha_hora)
    if user.rol == "paciente":
        query = query.where(Turno.paciente_id == user.paciente_id)
    if user.rol == "medico":
        query = query.where(Turno.medico_id == user.medico_id)
    if estado:
        query = query.where(Turno.estado == estado)
    if fecha_desde:
        query = query.where(Turno.fecha_hora >= fecha_desde)
    if fecha_hasta:
        query = query.where(Turno.fecha_hora <= fecha_hasta)
    return [to_turno_out(turno) for turno in db.scalars(query)]


@router.post("", response_model=TurnoOut, status_code=201)
def crear_turno(
    payload: TurnoCreate,
    db: Session = Depends(get_db),
    user: Usuario = Depends(require_roles("paciente", "secretaria")),
) -> TurnoOut:
    if user.rol == "paciente" and payload.paciente_id != user.paciente_id:
        raise HTTPException(status_code=403, detail="No puede crear turnos para otro paciente")
    paciente = db.get(Paciente, payload.paciente_id)
    medico = db.get(Medico, payload.medico_id)
    if not paciente or not medico:
        raise HTTPException(status_code=404, detail="Paciente o medico inexistente")
    turno = Turno(
        codigo=next_code(db),
        paciente_id=payload.paciente_id,
        medico_id=payload.medico_id,
        sede_id=payload.sede_id,
        fecha_hora=payload.fecha_hora,
        estado="confirmado",
        motivo=payload.motivo,
        observaciones=payload.observaciones,
        consultorio=medico.consultorio,
    )
    db.add(turno)
    db.commit()
    db.refresh(turno)
    return to_turno_out(turno)


@router.patch("/{turno_id}/estado", response_model=TurnoOut)
def actualizar_estado(
    turno_id: int,
    payload: TurnoEstadoUpdate,
    db: Session = Depends(get_db),
    user: Usuario = Depends(require_roles("secretaria", "medico")),
) -> TurnoOut:
    turno = db.get(Turno, turno_id)
    if not turno:
        raise HTTPException(status_code=404, detail="Turno inexistente")
    if user.rol == "medico" and turno.medico_id != user.medico_id:
        raise HTTPException(status_code=403, detail="Turno de otro medico")
    turno.estado = payload.estado
    db.commit()
    db.refresh(turno)
    return to_turno_out(turno)
