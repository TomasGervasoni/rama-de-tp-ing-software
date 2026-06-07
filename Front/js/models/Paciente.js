export class Paciente {
  constructor(data) {
    Object.assign(this, data);
  }

  get nombreCompleto() {
    return `${this.nombre} ${this.apellido}`;
  }
}
