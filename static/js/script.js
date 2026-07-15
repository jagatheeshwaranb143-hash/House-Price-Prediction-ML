const form = document.getElementById("predict-form");
const predictBtn = document.getElementById("predict-btn");
const resetBtn = document.getElementById("reset-btn");
const resultBox = document.getElementById("result");
const resultValue = document.getElementById("result-value");
const serverErrorBox = document.getElementById("server-error");

const FEATURES = [
  "OverallQual",
  "GrLivArea",
  "GarageArea",
  "TotalBsmtSF",
  "1stFlrSF",
  "YearBuilt",
  "LotArea",
  "GarageCars",
  "FullBath",
];

function clearErrors() {
  FEATURES.forEach((feat) => {
    const errEl = document.querySelector(`[data-error-for="${feat}"]`);
    const inputEl = document.getElementById(feat);
    if (errEl) errEl.textContent = "";
    if (inputEl) inputEl.classList.remove("invalid");
  });
  serverErrorBox.hidden = true;
  serverErrorBox.textContent = "";
}

function setLoading(isLoading) {
  predictBtn.disabled = isLoading;
  predictBtn.querySelector(".btn-text").textContent = isLoading
    ? "Predicting..."
    : "Predict Sale Price";
  predictBtn.querySelector(".spinner").hidden = !isLoading;
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  clearErrors();
  resultBox.hidden = true;

  const payload = {};
  FEATURES.forEach((feat) => {
    payload[feat] = document.getElementById(feat).value;
  });

  setLoading(true);

  try {
    const res = await fetch("/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    const data = await res.json();

    if (!res.ok || !data.success) {
      if (data.errors) {
        Object.entries(data.errors).forEach(([feat, msg]) => {
          const errEl = document.querySelector(`[data-error-for="${feat}"]`);
          const inputEl = document.getElementById(feat);
          if (errEl) errEl.textContent = msg;
          if (inputEl) inputEl.classList.add("invalid");
        });
      } else {
        serverErrorBox.hidden = false;
        serverErrorBox.textContent = data.message || "Something went wrong. Please try again.";
      }
      return;
    }

    resultValue.textContent = data.formatted;
    resultBox.hidden = false;
    resultBox.scrollIntoView({ behavior: "smooth", block: "nearest" });
  } catch (err) {
    serverErrorBox.hidden = false;
    serverErrorBox.textContent = "Could not reach the server. Is the Flask app running?";
  } finally {
    setLoading(false);
  }
});

resetBtn.addEventListener("click", () => {
  form.reset();
  clearErrors();
  resultBox.hidden = true;
});
