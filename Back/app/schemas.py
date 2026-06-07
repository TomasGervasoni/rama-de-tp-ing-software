from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr


RolLiteral = Literal["paciente", "secretaria", "medico"]
EstadoTurnoLiteral = Literal["pendiente", "confirmado", "en_sala", "llamando", "atendido", "ausente", "cancelado"]


class LoginRequest(BaseModel):
    identifier: str
    password: str


class AuthUser(BaseModel):
    id: int
    nombre: str
    email: EmailStr
    rol: RolLiteral
    paciente_id: int | None = None
    medico_id: int | None = None
    sede_id: int | None = None

    model_config = ConfigDict(from_attributes=True)


class PacienteOut(BaseModel):
    id: int
    dni: str
    nombre: str
    apellido: str
    fecha_nacimiento: date | None = None
    obra_social: str | None = None
    credencial: str | None = None
    telefono: str | None = None
    email: EmailStr | None = None

    model_config = ConfigDict(from_attributes=True)


class MedicoOut(BaseModel):
    id: int
    nombre: str
    apellido: str
    especialidad: str
    matricula: str
    sede_id: int
    consultorio: str

    model_config = ConfigDict(from_attributes=True)


class TurnoCreate(BaseModel):
    paciente_id: int
    medico_id: int
    sede_id: int
    fecha_hora: datetime
    motivo: str | None = None
    observaciones: str | None = None


class TurnoEstadoUpdate(BaseModel):
    estado: EstadoTurnoLiteral


class TurnoOut(BaseModel):
    id: int
    codigo: str
    paciente_id: int
    medico_id: int
    sede_id: int
    fecha_hora: datetime
    duracion_minutos: int
    estado: EstadoTurnoLiteral
    motivo: str | None = None
    observaciones: str | None = None
    consultorio: str
    paciente: str | None = None
    medico: str | None = None
    especialidad: str | None = None


class CheckinRequest(BaseModel):
    dni: str
    sede_id: int


class CheckinResponse(BaseModel):
    turno_id: int
    codigo_llamado: str
    paciente: str
    medico: str
    consultorio: str
    estado: EstadoTurnoLiteral


class SalaActual(BaseModel):
    codigo: str
    destino: str
    consultorio: str


class SalaReciente(BaseModel):
    codigo: str
    especialidad: str
    consultorio: str
    llamado_hace_minutos: int


class SalaEsperaResponse(BaseModel):
    actual: SalaActual | None
    recientes: list[SalaReciente]
    proximos: list[str]
