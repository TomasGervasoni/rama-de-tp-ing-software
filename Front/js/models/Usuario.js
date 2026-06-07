export class Usuario {
  constructor(data) {
    Object.assign(this, data);
  }

  get isPaciente() {
    return this.rol === "paciente";
  }

  get isSecretaria() {
    return this.rol === "secretaria";
  }

  get isMedico() {
    return this.rol === "medico";
  }
}
