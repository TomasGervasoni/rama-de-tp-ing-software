from datetime import UTC, datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.deps import require_roles
from app.models import SalaLlamado, Turno, Usuario
from app.schemas import SalaActual, SalaEsperaResponse, SalaReciente

router = APIRouter(prefix="/sala-espera", tags=["sala-espera"])


@router.get("", response_model=SalaEsperaResponse)
def ver_sala(db: Session = Depends(get_db)) -> SalaEsperaResponse:
    llamados = list(db.scalars(select(SalaLlamado).order_by(SalaLlamado.created_at.desc()).limit(5)))
    actual = llamados[0] if llamados else None
    proximos = list(
        db.scalars(
            select(Turno.codigo)
            .where(Turno.estado.in_(["en_sala", "confirmado"]))
            .order_by(Turno.fecha_hora)
            .limit(8)
        )
    )
    now = datetime.now(UTC)
    def minutes_ago(item: SalaLlamado) -> int:
        created_at = item.created_at
        if created_at.tzinfo is None:
            created_at = created_at.replace(tzinfo=UTC)
        return max(0, int((now - created_at).total_seconds() // 60))

    return SalaEsperaResponse(
        actual=SalaActual(codigo=actual.codigo, destino=actual.destino, consultorio=actual.consultorio) if actual else None,
        recientes=[
            SalaReciente(
                codigo=item.codigo,
                especialidad=item.especialidad,
                consultorio=item.consultorio,
                llamado_hace_minutos=minutes_ago(item),
            )
            for item in llamados[1:]
        ],
        proximos=proximos,
    )


@router.post("/llamar-siguiente", response_model=SalaActual)
def llamar_siguiente(
    db: Session = Depends(get_db),
    user: Usuario = Depends(require_roles("secretaria", "medico")),
) -> SalaActual:
    query = select(Turno).where(Turno.estado.in_(["en_sala", "confirmado"])).order_by(Turno.fecha_hora).limit(1)
    if user.rol == "medico":
        query = query.where(Turno.medico_id == user.medico_id)
    turno = db.scalar(query)
    if not turno:
        raise HTTPException(status_code=404, detail="No hay pacientes para llamar")
    turno.estado = "llamando"
    destino = f"Dr. {turno.medico.apellido} - Consultorio {turno.consultorio}"
    llamado = SalaLlamado(
        turno_id=turno.id,
        codigo=turno.codigo,
        destino=destino,
        consultorio=turno.consultorio,
        especialidad=turno.medico.especialidad,
    )
    db.add(llamado)
    db.commit()
    return SalaActual(codigo=llamado.codigo, destino=llamado.destino, consultorio=llamado.consultorio)
