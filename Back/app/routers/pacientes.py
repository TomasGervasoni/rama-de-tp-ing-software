from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.deps import require_roles
from app.models import Paciente, Usuario
from app.schemas import PacienteOut

router = APIRouter(prefix="/pacientes", tags=["pacientes"])


@router.get("/me", response_model=PacienteOut)
def paciente_me(user: Usuario = Depends(require_roles("paciente"))) -> object:
    if not user.paciente:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")
    return user.paciente


@router.get("", response_model=list[PacienteOut])
def listar_pacientes(
    search: str | None = None,
    db: Session = Depends(get_db),
    _: Usuario = Depends(require_roles("secretaria")),
) -> list[Paciente]:
    query = select(Paciente).order_by(Paciente.apellido, Paciente.nombre)
    if search:
        like = f"%{search}%"
        query = query.where(or_(Paciente.dni.ilike(like), Paciente.apellido.ilike(like), Paciente.nombre.ilike(like)))
    return list(db.scalars(query.limit(50)))
