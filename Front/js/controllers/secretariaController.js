import { requireAuth, wireLogout } from "./authController.js";
import { api } from "../services/api.js";
import { Turno } from "../models/Turno.js";

const $ = (selector) => document.querySelector(selector);

function estadoClass(estado) {
  return {
    confirmado: "bg-blue-50 text-blue-700",
    en_sala: "bg-teal-50 text-teal-700",
    llamando: "bg-amber-50 text-amber-700",
    atendido: "bg-green-50 text-green-700",
    ausente: "bg-red-50 text-red-700",
    cancelado: "bg-slate-100 text-slate-500",
  }[estado] || "bg-slate-100 text-slate-700";
}

async function loadTurnos() {
  const turnos = await api.get("/turnos");
  $("#turnos-table").innerHTML = turnos
    .map((item) => {
      const turno = new Turno(item);
      return `<tr class="border-b border-slate-100">
        <td class="px-4 py-3 font-semibold text-blue-700">${turno.fechaLocal}</td>
        <td class="px-4 py-3">${turno.codigo}</td>
        <td class="px-4 py-3">${turno.paciente || `Paciente #${turno.paciente_id}`}</td>
        <td class="px-4 py-3">${turno.medico || `Medico #${turno.medico_id}`}</td>
        <td class="px-4 py-3"><span class="rounded-full px-3 py-1 text-xs font-semibold ${estadoClass(turno.estado)}">${turno.estado}</span></td>
        <td class="px-4 py-3 text-right">
          <button class="rounded bg-teal-600 px-3 py-1.5 text-sm font-semibold text-white" data-state="en_sala" data-id="${turno.id}">Dar presente</button>
          <button class="rounded bg-red-50 px-3 py-1.5 text-sm font-semibold text-red-700" data-state="cancelado" data-id="${turno.id}">Cancelar</button>
        </td>
      </tr>`;
    })
    .join("");

  document.querySelectorAll("[data-state]").forEach((button) => {
    button.addEventListener("click", async () => {
      await api.patch(`/turnos/${button.dataset.id}/estado`, { estado: button.dataset.state });
      await loadTurnos();
    });
  });
}

export async function initSecretaria() {
  await requireAuth(["secretaria"]);
  wireLogout();
  const [pacientes, medicos] = await Promise.all([api.get("/pacientes"), api.get("/medicos")]);
  $("#paciente_id").innerHTML = pacientes
    .map((paciente) => `<option value="${paciente.id}">${paciente.apellido}, ${paciente.nombre} · DNI ${paciente.dni}</option>`)
    .join("");
  $("#medico_id").innerHTML = medicos
    .map((medico) => `<option value="${medico.id}" data-sede="${medico.sede_id}">Dr. ${medico.apellido} · ${medico.especialidad}</option>`)
    .join("");
  await loadTurnos();

  $("#call-next").addEventListener("click", async () => {
    const llamado = await api.post("/sala-espera/llamar-siguiente", {});
    $("#secretaria-message").textContent = `Llamando ${llamado.codigo} a ${llamado.destino}`;
    await loadTurnos();
  });

  $("#nuevo-turno-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    const payload = {
      paciente_id: Number($("#paciente_id").value),
      medico_id: Number($("#medico_id").value),
      sede_id: Number($("#sede_id").value || 1),
      fecha_hora: new Date($("#fecha_hora").value).toISOString(),
      motivo: $("#motivo").value,
      observaciones: $("#observaciones").value,
    };
    const turno = await api.post("/turnos", payload);
    $("#secretaria-message").textContent = `Turno creado: ${turno.codigo}`;
    await loadTurnos();
  });
}
