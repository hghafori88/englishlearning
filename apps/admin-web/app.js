import { AdminApiClient, AdminApiError } from "./api-client.js";

const api = new AdminApiClient({
  baseUrl: document.documentElement.dataset.apiBase || "http://localhost:8000/api/v1",
});
const loginView = document.querySelector("#login-view");
const adminView = document.querySelector("#admin-view");
const loginForm = document.querySelector("#login-form");
const loginMessage = document.querySelector("#login-message");
const appMessage = document.querySelector("#app-message");
const objectiveForm = document.querySelector("#objective-form");
const objectivesList = document.querySelector("#objectives-list");

function showMessage(element, message, kind = "info") {
  element.textContent = message;
  element.dataset.kind = kind;
}

function clearMessage(element) {
  element.textContent = "";
  delete element.dataset.kind;
}

function createText(tag, className, value) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  element.textContent = value;
  return element;
}

async function login(event) {
  event.preventDefault();
  clearMessage(loginMessage);
  const username = loginForm.elements.username.value.trim();
  const password = loginForm.elements.password.value;

  try {
    const result = await api.login(username, password);
    api.setToken(result.access_token);
    loginForm.reset();
    loginView.hidden = true;
    adminView.hidden = false;
    showMessage(appMessage, `ورود با نقش ${result.role} موفق بود.`, "success");
    await loadObjectives();
  } catch (error) {
    showMessage(
      loginMessage,
      error instanceof AdminApiError && error.status === 401
        ? "نام کاربری یا گذرواژه صحیح نیست."
        : error.message || "ورود انجام نشد.",
      "error",
    );
  }
}

async function loadObjectives() {
  objectivesList.replaceChildren(createText("p", "muted", "در حال دریافت فهرست..."));
  try {
    renderObjectives(await api.listObjectives());
  } catch (error) {
    objectivesList.replaceChildren(createText("p", "message", error.message));
  }
}

function renderObjectives(objectives) {
  objectivesList.replaceChildren();
  if (!objectives.length) {
    objectivesList.append(createText("p", "muted", "هدف آموزشی ثبت نشده است."));
    return;
  }

  for (const objective of objectives) {
    const card = document.createElement("article");
    card.className = "objective-card";
    card.append(createText("h3", "", objective.title));
    card.append(createText(
      "p",
      "",
      objective.description,
    ));
    card.append(createText(
      "div",
      "meta",
      `${objective.code} · ${objective.skill} · ${objective.level} · ترتیب ${objective.sequence_order} · ${objective.is_active ? "فعال" : "بایگانی‌شده"}`,
    ));

    const actions = document.createElement("div");
    actions.className = "actions";

    const edit = createText("button", "secondary", "ویرایش عنوان");
    edit.type = "button";
    edit.addEventListener("click", () => editObjective(objective));

    const archive = createText("button", "danger", "بایگانی");
    archive.type = "button";
    archive.disabled = !objective.is_active;
    archive.addEventListener("click", () => archiveObjective(objective));

    actions.append(edit, archive);
    card.append(actions);
    objectivesList.append(card);
  }
}

async function createObjective(event) {
  event.preventDefault();
  clearMessage(appMessage);
  const form = objectiveForm.elements;
  const payload = {
    code: form.code.value.trim().toUpperCase(),
    title: form.title.value.trim(),
    description: form.description.value.trim(),
    skill: form.skill.value,
    age_band: "6-8",
    level: form.level.value,
    sequence_order: Number(form.sequence_order.value),
  };

  try {
    await api.createObjective(payload);
    objectiveForm.reset();
    form.sequence_order.value = "10";
    showMessage(appMessage, "هدف آموزشی ثبت شد.", "success");
    await loadObjectives();
  } catch (error) {
    showMessage(appMessage, error.message || "ثبت هدف ناموفق بود.", "error");
  }
}

async function editObjective(objective) {
  const title = window.prompt("عنوان جدید هدف را وارد کنید:", objective.title);
  if (title === null || !title.trim()) return;

  try {
    await api.updateObjective(objective.id, { title: title.trim() });
    showMessage(appMessage, "عنوان هدف بروزرسانی شد.", "success");
    await loadObjectives();
  } catch (error) {
    showMessage(appMessage, error.message || "ویرایش هدف انجام نشد.", "error");
  }
}

async function archiveObjective(objective) {
  if (!window.confirm(`هدف «${objective.title}» بایگانی شود؟`)) return;

  try {
    await api.archiveObjective(objective.id);
    showMessage(appMessage, "هدف بایگانی شد.", "success");
    await loadObjectives();
  } catch (error) {
    showMessage(appMessage, error.message || "بایگانی هدف انجام نشد.", "error");
  }
}

async function logout() {
  try {
    await api.logout();
  } catch {
    // Drop the in-memory token even if the API is unreachable.
  } finally {
    api.clearToken();
    adminView.hidden = true;
    loginView.hidden = false;
    clearMessage(loginMessage);
    showMessage(loginMessage, "از پنل خارج شدید.", "success");
    objectivesList.replaceChildren();
  }
}

loginForm.addEventListener("submit", login);
objectiveForm.addEventListener("submit", createObjective);
document.querySelector("#logout-button").addEventListener("click", logout);
document.querySelector("#refresh-button").addEventListener("click", loadObjectives);
