from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models import Medico
from app.schemas import MedicoOut

router = APIRouter(tags=["catalogos"])


@router.get("/medicos", response_model=list[MedicoOut])
def listar_medicos(especialidad: str | None = None, db: Session = Depends(get_db)) -> list[Medico]:
    query = select(Medico).order_by(Medico.apellido, Medico.nombre)
    if especialidad:
        query = query.where(Medico.especialidad == especialidad)
    return list(db.scalars(query))


@router.get("/especialidades", response_model=list[str])
def listar_especialidades(db: Session = Depends(get_db)) -> list[str]:
    return list(db.scalars(select(Medico.especialidad).distinct().order_by(Medico.especialidad)))
