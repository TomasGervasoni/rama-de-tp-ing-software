from datetime import date, datetime
from enum import Enum

from sqlalchemy import Date, DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Rol(str, Enum):
    paciente = "paciente"
    secretaria = "secretaria"
    medico = "medico"


class EstadoTurno(str, Enum):
    pendiente = "pendiente"
    confirmado = "confirmado"
    en_sala = "en_sala"
    llamando = "llamando"
    atendido = "atendido"
    ausente = "ausente"
    cancelado = "cancelado"


class Sede(Base):
    __tablename__ = "sedes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nombre: Mapped[str] = mapped_column(String(120), nullable=False)
    direccion: Mapped[str] = mapped_column(String(200), nullable=False)
    ciudad: Mapped[str] = mapped_column(String(80), default="Buenos Aires")


class Paciente(Base):
    __tablename__ = "pacientes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    dni: Mapped[str] = mapped_column(String(20), unique=True, index=True, nullable=False)
    nombre: Mapped[str] = mapped_column(String(80), nullable=False)
    apellido: Mapped[str] = mapped_column(String(80), nullable=False)
    fecha_nacimiento: Mapped[date | None] = mapped_column(Date, nullable=True)
    obra_social: Mapped[str | None] = mapped_column(String(80), nullable=True)
    credencial: Mapped[str | None] = mapped_column(String(80), nullable=True)
    telefono: Mapped[str | None] = mapped_column(String(40), nullable=True)
    email: Mapped[str | None] = mapped_column(String(120), nullable=True)

    usuarios: Mapped[list["Usuario"]] = relationship(back_populates="paciente")
    turnos: Mapped[list["Turno"]] = relationship(back_populates="paciente")


class Medico(Base):
    __tablename__ = "medicos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nombre: Mapped[str] = mapped_column(String(80), nullable=False)
    apellido: Mapped[str] = mapped_column(String(80), nullable=False)
    especialidad: Mapped[str] = mapped_column(String(80), nullable=False)
    matricula: Mapped[str] = mapped_column(String(40), unique=True, nullable=False)
    sede_id: Mapped[int] = mapped_column(ForeignKey("sedes.id"), nullable=False)
    consultorio: Mapped[str] = mapped_column(String(20), nullable=False)

    sede: Mapped[Sede] = relationship()
    usuarios: Mapped[list["Usuario"]] = relationship(back_populates="medico")
    turnos: Mapped[list["Turno"]] = relationship(back_populates="medico")


class Usuario(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    identifier: Mapped[str] = mapped_column(String(120), unique=True, index=True, nullable=False)
    nombre: Mapped[str] = mapped_column(String(120), nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, index=True, nullable=False)
    rol: Mapped[Rol] = mapped_column(String(20), nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    paciente_id: Mapped[int | None] = mapped_column(ForeignKey("pacientes.id"), nullable=True)
    medico_id: Mapped[int | None] = mapped_column(ForeignKey("medicos.id"), nullable=True)
    sede_id: Mapped[int | None] = mapped_column(ForeignKey("sedes.id"), nullable=True)

    paciente: Mapped[Paciente | None] = relationship(back_populates="usuarios")
    medico: Mapped[Medico | None] = relationship(back_populates="usuarios")
    sede: Mapped[Sede | None] = relationship()


class Turno(Base):
    __tablename__ = "turnos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    codigo: Mapped[str] = mapped_column(String(20), unique=True, index=True, nullable=False)
    paciente_id: Mapped[int] = mapped_column(ForeignKey("pacientes.id"), nullable=False)
    medico_id: Mapped[int] = mapped_column(ForeignKey("medicos.id"), nullable=False)
    sede_id: Mapped[int] = mapped_column(ForeignKey("sedes.id"), nullable=False)
    fecha_hora: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    duracion_minutos: Mapped[int] = mapped_column(Integer, default=30)
    estado: Mapped[EstadoTurno] = mapped_column(String(20), default=EstadoTurno.confirmado.value, nullable=False)
    motivo: Mapped[str | None] = mapped_column(String(200), nullable=True)
    observaciones: Mapped[str | None] = mapped_column(Text, nullable=True)
    consultorio: Mapped[str] = mapped_column(String(20), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    paciente: Mapped[Paciente] = relationship(back_populates="turnos")
    medico: Mapped[Medico] = relationship(back_populates="turnos")
    sede: Mapped[Sede] = relationship()


class SalaLlamado(Base):
    __tablename__ = "sala_llamados"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    turno_id: Mapped[int] = mapped_column(ForeignKey("turnos.id"), nullable=False)
    codigo: Mapped[str] = mapped_column(String(20), nullable=False)
    destino: Mapped[str] = mapped_column(String(120), nullable=False)
    consultorio: Mapped[str] = mapped_column(String(20), nullable=False)
    especialidad: Mapped[str] = mapped_column(String(80), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    turno: Mapped[Turno] = relationship()
