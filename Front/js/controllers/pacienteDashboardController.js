import { requireAuth, wireLogout } from "./authController.js";
import { api } from "../services/api.js";
import { Paciente } from "../models/Paciente.js";
import { Turno } from "../models/Turno.js";

const $ = (selector) => document.querySelector(selector);

function renderTurnos(turnos) {
  const list = $("#turnos-list");
  if (!list) return;
  list.innerHTML = turnos.length
    ? turnos
        .map((item) => {
          const turno = new Turno(item);
          return `<article class="rounded-lg border border-slate-200 bg-white p-4 shadow-sm">
            <div class="flex items-start justify-between gap-4">
              <div>
                <p class="font-semibold text-slate-900">${turno.medico || "Profesional"}</p>
                <p class="text-sm text-blue-700">${turno.especialidad || ""}</p>
                <p class="mt-2 text-sm text-slate-600">${turno.fechaLocal} · Consultorio ${turno.consultorio}</p>
              </div>
              <span class="rounded-full bg-blue-50 px-3 py-1 text-xs font-semibold text-blue-700">${turno.estado}</span>
            </div>
          </article>`;
        })
        .join("")
    : `<p class="rounded-lg bg-white p-4 text-slate-600">Todavia no tenes turnos cargados.</p>`;
}

export async function initPacienteDashboard() {
  const user = await requireAuth(["paciente"]);
  wireLogout();
  const paciente = new Paciente(await api.get("/pacientes/me"));
  const turnos = await api.get("/turnos");

  $("#welcome").textContent = `Hola, ${paciente.nombre}`;
  $("#patient-info").textContent = `${paciente.obra_social || "Sin cobertura"} · DNI ${paciente.dni}`;
  $("#user-email").textContent = user.email;
  renderTurnos(turnos);
}
