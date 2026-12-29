(() => {
  "use strict";
  const form = document.getElementById("offer-form");
  const periodInput = document.getElementById("period");
  const result = document.getElementById("result-content");
  if (!form || !periodInput || !result) return;

  const money = new Intl.NumberFormat("de-DE", { style: "currency", currency: "EUR" });
  const numeric = (name) => {
    const field = form.elements.namedItem(name);
    const value = Number(field?.value ?? 0);
    return Number.isFinite(value) && value >= 0 ? value : NaN;
  };

  function showMessage(message, className = "result-empty") {
    result.replaceChildren();
    const p = document.createElement("p");
    p.className = className;
    p.textContent = message;
    result.appendChild(p);
  }

  function calculate(event) {
    if (event) event.preventDefault();
    if (!form.reportValidity()) return;
    const period = Number(periodInput.value);
    if (!Number.isInteger(period) || period < 1 || period > 60) {
      showMessage("Bitte einen Zeitraum zwischen 1 und 60 Monaten eingeben.", "result-error");
      return;
    }

    const offers = [];
    for (let i = 1; i <= 3; i += 1) {
      const name = String(form.elements.namedItem("name" + i).value || "").trim();
      const base = numeric("base" + i);
      const setup = numeric("setup" + i);
      const qty = numeric("qty" + i);
      const unit = numeric("unit" + i);
      const discount = numeric("discount" + i);

      if ([base, setup, qty, unit, discount].some(Number.isNaN)) {
        showMessage("Bitte nur gültige, nicht negative Zahlen eingeben.", "result-error");
        return;
      }
      if (!name && base === 0 && setup === 0 && qty === 0 && unit === 0 && discount === 0) continue;
      if (!name) {
        showMessage("Bitte gib jedem ausgefüllten Angebot eine Bezeichnung.", "result-error");
        return;
      }
      const total = Math.max(0, period * (base + qty * unit) + setup - discount);
      offers.push({ name, total, average: total / period, monthlyBase: base, setup, usage: qty * unit, discount });
    }

    if (offers.length < 2) {
      showMessage("Bitte mindestens zwei Angebote mit Bezeichnung eintragen.", "result-error");
      return;
    }
    offers.sort((a, b) => a.total - b.total);
    result.replaceChildren();

    const winner = document.createElement("div");
    winner.className = "winner-card";
    const eyebrow = document.createElement("p");
    eyebrow.className = "eyebrow";
    eyebrow.textContent = "NIEDRIGSTE EINGEGEBENE GESAMTKOSTEN";
    const winnerTitle = document.createElement("h3");
    winnerTitle.textContent = offers[0].name;
    const winnerPrice = document.createElement("strong");
    winnerPrice.textContent = money.format(offers[0].total);
    const winnerAvg = document.createElement("span");
    winnerAvg.textContent = money.format(offers[0].average) + " rechnerisch pro Monat";
    winner.append(eyebrow, winnerTitle, winnerPrice, winnerAvg);
    result.appendChild(winner);

    const list = document.createElement("ol");
    list.className = "result-list";
    offers.forEach((offer, index) => {
      const item = document.createElement("li");
      item.className = "result-row";
      const name = document.createElement("div");
      name.className = "result-name";
      const title = document.createElement("strong");
      title.textContent = (index + 1) + ". " + offer.name;
      const details = document.createElement("small");
      details.textContent = "Grundpreis + Verbrauch + Einmalkosten − Bonus";
      name.append(title, details);
      const price = document.createElement("div");
      price.className = "result-prices";
      const total = document.createElement("strong");
      total.textContent = money.format(offer.total);
      const avg = document.createElement("small");
      avg.textContent = money.format(offer.average) + " / Monat";
      price.append(total, avg);
      item.append(name, price);
      list.appendChild(item);
    });
    result.appendChild(list);

    const summary = document.createElement("p");
    summary.className = "notice";
    summary.textContent = "Berechnungszeitraum: " + period + " Monat(e). Das Ergebnis basiert ausschließlich auf deinen Eingaben und ist keine Anbieterempfehlung.";
    result.appendChild(summary);
  }

  form.addEventListener("submit", calculate);
  form.addEventListener("reset", () => {
    window.setTimeout(() => showMessage("Eingaben zurückgesetzt. Trage mindestens zwei Angebote ein."), 0);
  });
})();