import { api } from "../services/api.js";

const $ = (selector) => document.querySelector(selector);

function render(data) {
  $("#codigo-actual").textContent = data.actual?.codigo || "--";
  $("#destino-actual").textContent = data.actual?.destino || "Esperando llamados";
  $("#recientes").innerHTML = data.recientes
    .map(
      (item) => `<li class="flex items-center justify-between rounded-lg bg-white/10 p-4">
        <span class="font-mono text-2xl font-bold text-teal-200">${item.codigo}</span>
        <span>${item.especialidad} · Cons. ${item.consultorio} · ${item.llamado_hace_minutos} min</span>
      </li>`
    )
    .join("");
  $("#proximos").innerHTML = data.proximos.map((codigo) => `<span class="rounded bg-white/10 px-4 py-2 font-mono">${codigo}</span>`).join("");
}

export async function initSalaEspera() {
  async function refresh() {
    try {
      render(await api.get("/sala-espera"));
    } catch (error) {
      $("#destino-actual").textContent = error.message;
    }
  }
  await refresh();
  setInterval(refresh, 10000);
}
