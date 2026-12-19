import { ApiClient, ApiError } from "./api-client.js";

const apiBase = document.documentElement.dataset.apiBase || "http://localhost:8000/api/v1";
const api = new ApiClient({ baseUrl: apiBase });

const loginView = document.querySelector("#login-view");
const dashboardView = document.querySelector("#dashboard-view");
const otpRequestForm = document.querySelector("#otp-request-form");
const otpVerifyForm = document.querySelector("#otp-verify-form");
const phoneInput = document.querySelector("#phone-number");
const otpInput = document.querySelector("#otp-code");
const authMessage = document.querySelector("#auth-message");
const appMessage = document.querySelector("#app-message");
const childForm = document.querySelector("#child-form");
const childrenList = document.querySelector("#children-list");
const learningPanel = document.querySelector("#learning-panel");
const learningTitle = document.querySelector("#learning-title");
const learningSummary = document.querySelector("#learning-summary");

let challengeId = null;
let pendingPhone = null;
let objectiveTitles = new Map();

function showMessage(element, message, kind = "info") {
  element.textContent = message;
  element.dataset.kind = kind;
}

function clearMessage(element) {
  element.textContent = "";
  delete element.dataset.kind;
}

function translateStatus(status) {
  const labels = {
    not_started: "شروع نشده",
    in_progress: "در حال یادگیری",
    mastered: "شواهد تسلط ثبت شده",
  };
  return labels[status] || status;
}

function translateSkill(skill) {
  const labels = {
    vocabulary: "واژگان",
    listening: "شنیداری",
    speaking: "گفتاری",
    phonics: "آواشناسی",
    sentence_building: "جمله‌سازی",
    reading: "خواندن",
  };
  return labels[skill] || skill;
}

function createTextElement(tag, className, text) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  element.textContent = text;
  return element;
}

async function requestOtp(event) {
  event.preventDefault();
  clearMessage(authMessage);
  pendingPhone = phoneInput.value.trim();

  try {
    const result = await api.requestOtp(pendingPhone);
    challengeId = result.challenge_id;
    otpRequestForm.hidden = true;
    otpVerifyForm.hidden = false;
    showMessage(authMessage, "کد ورود درخواست شد. پیامک را بررسی کنید.", "success");
    otpInput.focus();
  } catch (error) {
    const message = error instanceof ApiError && error.status === 503
      ? "سرویس ارسال پیامک در این محیط پیکربندی نشده است؛ هیچ کدی ارسال نشده است."
      : error.message || "درخواست کد ورود انجام نشد.";
    showMessage(authMessage, message, "error");
  }
}

async function verifyOtp(event) {
  event.preventDefault();
  clearMessage(authMessage);

  try {
    const result = await api.verifyOtp(
      pendingPhone,
      challengeId,
      otpInput.value.trim(),
    );
    api.setToken(result.access_token);
    loginView.hidden = true;
    dashboardView.hidden = false;
    otpVerifyForm.reset();
    showMessage(appMessage, "ورود والد با موفقیت انجام شد.", "success");
    await loadDashboard();
  } catch (error) {
    showMessage(
      authMessage,
      error instanceof ApiError && error.status === 401
        ? "کد ورود معتبر نیست یا منقضی شده است."
        : error.message || "تأیید کد ورود انجام نشد.",
      "error",
    );
  }
}

async function loadDashboard() {
  await Promise.all([loadChildren(), loadObjectives()]);
}

async function loadChildren() {
  childrenList.replaceChildren(createTextElement("p", "muted", "در حال دریافت پروفایل‌ها..."));
  try {
    const children = await api.listChildren();
    renderChildren(children);
  } catch (error) {
    childrenList.replaceChildren(
      createTextElement("p", "message", error.message || "دریافت پروفایل‌ها ناموفق بود."),
    );
  }
}

async function loadObjectives() {
  try {
    const objectives = await api.listObjectives();
    objectiveTitles = new Map(objectives.map((item) => [item.id, item]));
  } catch {
    objectiveTitles = new Map();
  }
}

function renderChildren(children) {
  childrenList.replaceChildren();

  if (!children.length) {
    childrenList.append(createTextElement("p", "muted", "هنوز پروفایل فعالی ایجاد نشده است."));
    return;
  }

  for (const child of children) {
    const card = document.createElement("article");
    card.className = "child-card";
    card.append(createTextElement("h3", "", child.display_name));
    card.append(createTextElement(
      "div",
      "child-meta",
      `گروه سنی ${child.age_band} · زبان یادگیری انگلیسی · رابط والد فارسی`,
    ));

    const actions = document.createElement("div");
    actions.className = "child-actions";

    const progressButton = createTextElement("button", "button button-quiet", "مشاهده گزارش یادگیری");
    progressButton.type = "button";
    progressButton.addEventListener("click", () => loadLearning(child));

    const deactivateButton = createTextElement("button", "button button-danger", "غیرفعال‌سازی");
    deactivateButton.type = "button";
    deactivateButton.addEventListener("click", () => deactivateChild(child));

    actions.append(progressButton, deactivateButton);
    card.append(actions);
    childrenList.append(card);
  }
}

async function createChild(event) {
  event.preventDefault();
  clearMessage(appMessage);

  const payload = {
    display_name: childForm.elements.display_name.value.trim(),
    age_band: "6-8",
    learning_locale: "en",
    interface_locale: "fa-IR",
  };

  try {
    const child = await api.createChild(payload);
    const consentRows = [
      { purpose: "account", granted: document.querySelector("#consent-account").checked },
      { purpose: "personalization", granted: document.querySelector("#consent-personalization").checked },
      { purpose: "voice_processing", granted: document.querySelector("#consent-voice").checked },
    ];

    for (const consent of consentRows) {
      await api.recordConsent(child.id, {
        ...consent,
        policy_version: "1.0",
      });
    }

    childForm.reset();
    showMessage(appMessage, "پروفایل کودک ایجاد شد و رضایت‌های انتخاب‌شده ثبت شدند.", "success");
    await loadChildren();
  } catch (error) {
    showMessage(
      appMessage,
      error.message || "ایجاد پروفایل کامل نشد. وضعیت سرور را بررسی کنید.",
      "error",
    );
    await loadChildren();
  }
}

async function deactivateChild(child) {
  const approved = window.confirm(`پروفایل «${child.display_name}» غیرفعال شود؟`);
  if (!approved) return;

  try {
    await api.deactivateChild(child.id);
    learningPanel.hidden = true;
    showMessage(appMessage, "پروفایل غیرفعال شد.", "success");
    await loadChildren();
  } catch (error) {
    showMessage(appMessage, error.message || "غیرفعال‌سازی انجام نشد.", "error");
  }
}

async function loadLearning(child) {
  clearMessage(appMessage);
  learningPanel.hidden = false;
  learningTitle.textContent = `گزارش یادگیری: ${child.display_name}`;
  learningSummary.replaceChildren(createTextElement("p", "muted", "در حال دریافت شواهد یادگیری..."));
  learningPanel.scrollIntoView({ behavior: "smooth", block: "start" });

  try {
    const progressRows = await api.getLearningProgress(child.id);
    const dueRows = await api.getDueReviews(child.id);
    renderLearning(progressRows, dueRows);
  } catch (error) {
    learningSummary.replaceChildren(
      createTextElement("p", "message", error.message || "دریافت گزارش ناموفق بود."),
    );
  }
}

function renderLearning(progressRows, dueRows) {
  learningSummary.replaceChildren();

  if (!progressRows.length) {
    learningSummary.append(createTextElement(
      "p",
      "muted",
      "هنوز شواهد آموزشی برای این کودک ثبت نشده است.",
    ));
    return;
  }

  const dueIds = new Set(dueRows.map((row) => row.objective_id));
  for (const row of progressRows) {
    const objective = objectiveTitles.get(row.objective_id);
    const item = document.createElement("article");
    item.className = "objective-row";

    const details = document.createElement("div");
    details.append(createTextElement(
      "strong",
      "",
      objective?.title || "هدف آموزشی",
    ));
    details.append(createTextElement(
      "small",
      "",
      `${translateSkill(objective?.skill || "")} · ${row.completion_count} تکمیل · ${row.correct_attempt_count} پاسخ صحیح · ${row.repeated_success_count} موفقیت تکراری`,
    ));
    if (dueIds.has(row.objective_id)) {
      details.append(createTextElement("small", "", "این هدف برای مرور مجدد سررسید شده است."));
    }

    const status = createTextElement("span", "status-pill", translateStatus(row.status));
    status.dataset.status = row.status;
    item.append(details, status);
    learningSummary.append(item);
  }

  learningSummary.append(createTextElement(
    "p",
    "muted",
    "توجه: این گزارش شواهد فعالیت است؛ امتیاز بازی یا تکمیل فعالیت به‌تنهایی معادل تسلط زبانی نیست.",
  ));
}

async function logout() {
  try {
    await api.logout();
  } catch {
    // Clear the in-memory credential even when the API is unreachable.
  } finally {
    api.clearToken();
    challengeId = null;
    pendingPhone = null;
    dashboardView.hidden = true;
    learningPanel.hidden = true;
    loginView.hidden = false;
    otpRequestForm.hidden = false;
    otpVerifyForm.hidden = true;
    phoneInput.value = "";
    clearMessage(authMessage);
    showMessage(authMessage, "از حساب خارج شدید.", "success");
  }
}

otpRequestForm.addEventListener("submit", requestOtp);
otpVerifyForm.addEventListener("submit", verifyOtp);
childForm.addEventListener("submit", createChild);
document.querySelector("#change-phone").addEventListener("click", () => {
  challengeId = null;
  otpVerifyForm.hidden = true;
  otpRequestForm.hidden = false;
  clearMessage(authMessage);
});
document.querySelector("#logout-button").addEventListener("click", logout);
document.querySelector("#refresh-children").addEventListener("click", loadChildren);
document.querySelector("#close-learning").addEventListener("click", () => {
  learningPanel.hidden = true;
});
