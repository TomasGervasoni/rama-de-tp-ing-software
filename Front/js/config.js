export const API_BASE_URL =
  window.location.port === "8000" ? `${window.location.origin}/api/v1` : "http://localhost:8000/api/v1";

export const ROUTES = {
  paciente: "./paciente-dashboard.html",
  secretaria: "./secretaria.html",
  medico: "./medico.html",
  login: "./login.html",
};
