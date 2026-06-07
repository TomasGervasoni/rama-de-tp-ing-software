import { ROUTES } from "../config.js";
import { api } from "../services/api.js";
import { Usuario } from "../models/Usuario.js";

function byId(id) {
  return document.getElementById(id);
}

function setMessage(message, type = "error") {
  const box = byId("auth-message");
  if (!box) return;
  box.textContent = message;
  box.className = type === "error" ? "text-sm text-red-700" : "text-sm text-green-700";
}

export async function requireAuth(roles = []) {
  const user = new Usuario(await api.get("/auth/me"));
  if (roles.length && !roles.includes(user.rol)) {
    window.location.href = ROUTES[user.rol] || ROUTES.login;
    throw new Error("Rol no autorizado");
  }
  return user;
}

export function initLogin() {
  const form = byId("login-form");
  form?.addEventListener("submit", async (event) => {
    event.preventDefault();
    setMessage("Ingresando...", "ok");
    const payload = {
      identifier: byId("identifier").value.trim(),
      password: byId("password").value,
    };
    try {
      const user = new Usuario(await api.post("/auth/login", payload));
      window.location.href = ROUTES[user.rol] || ROUTES.login;
    } catch (error) {
      setMessage(error.message);
    }
  });

  byId("toggle-password")?.addEventListener("click", () => {
    const password = byId("password");
    password.type = password.type === "password" ? "text" : "password";
  });
}

export function wireLogout() {
  document.querySelectorAll("[data-logout]").forEach((button) => {
    button.addEventListener("click", async () => {
      await api.post("/auth/logout", {});
      window.location.href = ROUTES.login;
    });
  });
}
