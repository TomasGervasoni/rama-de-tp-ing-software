import { api } from "../services/api.js";

const $ = (selector) => document.querySelector(selector);

export function initKiosco() {
  $("#checkin-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    $("#kiosco-message").textContent = "Buscando turno...";
    try {
      const result = await api.post("/checkin", {
        dni: $("#dni").value.trim(),
        sede_id: Number($("#sede_id").value),
      });
      $("#kiosco-result").innerHTML = `<div class="rounded-xl bg-teal-50 p-6 text-center">
        <p class="text-sm font-semibold uppercase tracking-wide text-teal-700">Check-in confirmado</p>
        <p class="mt-2 text-6xl font-bold text-teal-700">${result.codigo_llamado}</p>
        <p class="mt-4 font-semibold text-slate-900">${result.paciente}</p>
        <p class="text-slate-600">${result.medico} · Consultorio ${result.consultorio}</p>
      </div>`;
      $("#kiosco-message").textContent = "";
    } catch (error) {
      $("#kiosco-message").textContent = error.message;
    }
  });
}
