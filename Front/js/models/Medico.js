export class Medico {
  constructor(data) {
    Object.assign(this, data);
  }

  get nombreCompleto() {
    return `Dr. ${this.nombre} ${this.apellido}`;
  }
}
