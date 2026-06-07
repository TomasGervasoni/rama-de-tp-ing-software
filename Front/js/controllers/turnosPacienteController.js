import { requireAuth, wireLogout } from "./authController.js";
import { api } from "../services/api.js";

const $ = (selector) => document.querySelector(selector);

let pacienteId = null;
let selectedMedico = null;

function isoFromLocalInput(value) {
  return new Date(value).toISOString();
}

function renderMedicos(medicos) {
  const list = $("#medicos-list");
  list.innerHTML = medicos
    .map(
      (medico) => `<button class="medico-card rounded-lg border border-slate-200 bg-white p-4 text-left shadow-sm hover:border-blue-600" data-id="${medico.id}" data-sede="${medico.sede_id}" data-consultorio="${medico.consultorio}">
        <p class="font-semibold text-slate-900">Dr. ${medico.nombre} ${medico.apellido}</p>
        <p class="text-sm text-blue-700">${medico.especialidad}</p>
        <p class="mt-2 text-xs text-slate-500">Matricula ${medico.matricula} · Consultorio ${medico.consultorio}</p>
      </button>`
    )
    .join("");

  document.querySelectorAll(".medico-card").forEach((button) => {
    button.addEventListener("click", () => {
      document.querySelectorAll(".medico-card").forEach((card) => card.classList.remove("border-blue-600", "bg-blue-50"));
      button.classList.add("border-blue-600", "bg-blue-50");
      selectedMedico = {
        id: Number(button.dataset.id),
        sede_id: Number(button.dataset.sede),
      };
    });
  });
}

export async function initSolicitarTurno() {
  await requireAuth(["paciente"]);
  wireLogout();
  const paciente = await api.get("/pacientes/me");
  pacienteId = paciente.id;
  $("#patient-label").textContent = `${paciente.nombre} ${paciente.apellido}`;

  const [especialidades, medicos] = await Promise.all([api.get("/especialidades"), api.get("/medicos")]);
  $("#especialidad").innerHTML = `<option value="">Todas</option>${especialidades
    .map((item) => `<option value="${item}">${item}</option>`)
    .join("")}`;
  renderMedicos(medicos);

  $("#especialidad").addEventListener("change", async (event) => {
    const query = event.target.value ? `?especialidad=${encodeURIComponent(event.target.value)}` : "";
    renderMedicos(await api.get(`/medicos${query}`));
  });

  $("#turno-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    if (!selectedMedico) {
      $("#form-message").textContent = "Selecciona un medico.";
      return;
    }
    try {
      const payload = {
        paciente_id: pacienteId,
        medico_id: selectedMedico.id,
        sede_id: selectedMedico.sede_id,
        fecha_hora: isoFromLocalInput($("#fecha_hora").value),
        motivo: $("#motivo").value,
        observaciones: $("#observaciones").value,
      };
      const turno = await api.post("/turnos", payload);
      $("#form-message").textContent = `Turno confirmado: ${turno.codigo}`;
      $("#form-message").className = "text-sm text-green-700";
    } catch (error) {
      $("#form-message").textContent = error.message;
      $("#form-message").className = "text-sm text-red-700";
    }
  });
}
