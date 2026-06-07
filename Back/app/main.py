from pathlib import Path

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.core.config import get_settings
from app.db.seed import seed_data
from app.db.session import SessionLocal, engine
from app.deps import require_csrf
from app.models import Base
from app.routers import auth, checkin, medicos, pacientes, sala_espera, turnos


settings = get_settings()
app = FastAPI(
    title="SaludPlus API",
    description="API para turnos medicos, JWT en cookies y modulos de paciente, secretaria, medico, kiosco y sala.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        seed_data(db)


@app.get("/health", tags=["health"])
def health() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(auth.router, prefix="/api/v1")
app.include_router(pacientes.router, prefix="/api/v1")
app.include_router(medicos.router, prefix="/api/v1")
app.include_router(turnos.router, prefix="/api/v1", dependencies=[Depends(require_csrf)])
app.include_router(checkin.router, prefix="/api/v1")
app.include_router(sala_espera.router, prefix="/api/v1", dependencies=[Depends(require_csrf)])

front_dir = Path(__file__).resolve().parents[2] / "Front"
if front_dir.exists():
    app.mount("/front", StaticFiles(directory=front_dir, html=True), name="front")
