import { calculateBasic, evaluateExpression, evaluateScientific } from "./engine.js";

const modeButtons = [...document.querySelectorAll(".mode-button")];
const forms = [...document.querySelectorAll(".mode-form")];
const resultEl = document.getElementById("result");
const detailsEl = document.getElementById("details");
const errorEl = document.getElementById("error");
const historyListEl = document.getElementById("history-list");
const clearHistoryButton = document.getElementById("clear-history");

const historyItems = JSON.parse(localStorage.getItem("calculator-history") || "[]");

function renderHistory() {
  historyListEl.innerHTML = historyItems
    .slice(0, 10)
    .map((item) => `<li>${item}</li>`)
    .join("");
}

function setMode(mode) {
  modeButtons.forEach((button) => {
    button.classList.toggle("is-active", button.dataset.mode === mode);
  });

  forms.forEach((form) => {
    form.classList.toggle("is-active", form.dataset.form === mode);
  });

  clearFeedback();
}

function clearFeedback() {
  resultEl.textContent = "Choose a mode and run a calculation.";
  detailsEl.textContent = "";
  errorEl.textContent = "";
}

function addHistoryItem(text) {
  historyItems.unshift(text);
  const nextItems = historyItems.slice(0, 10);
  historyItems.length = 0;
  historyItems.push(...nextItems);
  localStorage.setItem("calculator-history", JSON.stringify(historyItems));
  renderHistory();
}

function handleSuccess(data, historyText) {
  resultEl.textContent = data.result;
  detailsEl.textContent = data.details || "";
  errorEl.textContent = "";
  addHistoryItem(historyText);
}

function handleError(error) {
  resultEl.textContent = "No result.";
  detailsEl.textContent = "";
  errorEl.textContent = error.message;
}

function handleBasicSubmit(event) {
  event.preventDefault();
  const formData = new FormData(event.currentTarget);

  try {
    const data = calculateBasic(
      formData.get("first"),
      formData.get("second"),
      formData.get("operation")
    );
    handleSuccess(data, data.result);
  } catch (error) {
    handleError(error);
  }
}

function handleExpressionSubmit(event) {
  event.preventDefault();
  const formData = new FormData(event.currentTarget);

  try {
    const data = evaluateExpression(formData.get("expression"));
    handleSuccess(data, `${data.result}${data.details ? ` | approx: ${data.details}` : ""}`);
  } catch (error) {
    handleError(error);
  }
}

function handleScientificSubmit(event) {
  event.preventDefault();
  const formData = new FormData(event.currentTarget);

  try {
    const data = evaluateScientific(
      formData.get("task"),
      formData.get("expression"),
      formData.get("start"),
      formData.get("end")
    );
    handleSuccess(data, `${data.result}${data.details ? ` | ${data.details}` : ""}`);
  } catch (error) {
    handleError(error);
  }
}

modeButtons.forEach((button) => {
  button.addEventListener("click", () => setMode(button.dataset.mode));
});

forms.find((form) => form.dataset.form === "basic").addEventListener("submit", handleBasicSubmit);
forms.find((form) => form.dataset.form === "expression").addEventListener("submit", handleExpressionSubmit);
forms.find((form) => form.dataset.form === "scientific").addEventListener("submit", handleScientificSubmit);

document.querySelectorAll(".token-button").forEach((button) => {
  button.addEventListener("click", () => {
    const form = forms.find((item) => item.classList.contains("is-active"));
    const input = form.querySelector('input[name="expression"]');
    if (!input) {
      return;
    }
    input.value += button.dataset.token;
    input.focus();
  });
});

clearHistoryButton.addEventListener("click", () => {
  historyItems.length = 0;
  localStorage.removeItem("calculator-history");
  historyListEl.innerHTML = "";
});

if ("serviceWorker" in navigator) {
  window.addEventListener("load", () => {
    navigator.serviceWorker.register("./service-worker.js").catch(() => {});
  });
}

renderHistory();
setMode("basic");
