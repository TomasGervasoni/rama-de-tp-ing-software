export class Turno {
  constructor(data) {
    Object.assign(this, data);
  }

  get fechaLocal() {
    return new Date(this.fecha_hora).toLocaleString("es-AR", {
      dateStyle: "medium",
      timeStyle: "short",
    });
  }
}
