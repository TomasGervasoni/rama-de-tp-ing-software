import { requireAuth, wireLogout } from "./authController.js";
import { api } from "../services/api.js";
import { Turno } from "../models/Turno.js";

const $ = (selector) => document.querySelector(selector);

async function loadAgenda() {
  const turnos = await api.get("/turnos");
  $("#medico-agenda").innerHTML = turnos
    .map((item) => {
      const turno = new Turno(item);
      return `<article class="rounded-lg border border-slate-200 bg-white p-4 shadow-sm">
        <div class="flex items-start justify-between gap-4">
          <div>
            <p class="font-semibold">${turno.paciente || `Paciente #${turno.paciente_id}`}</p>
            <p class="text-sm text-slate-600">${turno.fechaLocal} · ${turno.motivo || "Consulta"}</p>
          </div>
          <button class="rounded bg-green-600 px-3 py-1.5 text-sm font-semibold text-white" data-finish="${turno.id}">Atendido</button>
        </div>
      </article>`;
    })
    .join("");
  document.querySelectorAll("[data-finish]").forEach((button) => {
    button.addEventListener("click", async () => {
      await api.patch(`/turnos/${button.dataset.finish}/estado`, { estado: "atendido" });
      await loadAgenda();
    });
  });
}

export async function initMedico() {
  const user = await requireAuth(["medico"]);
  wireLogout();
  $("#medico-title").textContent = `Agenda de ${user.nombre}`;
  await loadAgenda();
  $("#call-next").addEventListener("click", async () => {
    const llamado = await api.post("/sala-espera/llamar-siguiente", {});
    $("#medico-message").textContent = `Paciente llamado: ${llamado.codigo}`;
    await loadAgenda();
  });
}
