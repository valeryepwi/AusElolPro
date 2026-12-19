const ELEMENTS = [
  { key: "c", label: "C", min: 0.001, max: 0.7, step: 0.005, val: 0.06 },
  { key: "mn", label: "Mn", min: 0, max: 5, step: 0.05, val: 1.60 },
  { key: "si", label: "Si", min: 0, max: 2, step: 0.05, val: 0.20 },
  { key: "cu", label: "Cu", min: 0, max: 2, step: 0.05, val: 0.0 },
  { key: "ni", label: "Ni", min: 0, max: 5, step: 0.05, val: 0.0 },
  { key: "mo", label: "Mo", min: 0, max: 2, step: 0.05, val: 0.20 },
  { key: "cr", label: "Cr", min: 0, max: 5, step: 0.05, val: 0.0 },
  { key: "al", label: "Al", min: 0, max: 0.1, step: 0.005, val: 0.0 },
  { key: "nb", label: "Nb", min: 0, max: 0.2, step: 0.005, val: 0.05 },
  { key: "v", label: "V", min: 0, max: 0.2, step: 0.005, val: 0.05 },
  { key: "ti", label: "Ti", min: 0, max: 0.2, step: 0.005, val: 0.01 },
  { key: "n", label: "N", min: 0, max: 0.1, step: 0.001, val: 0.005 },
  { key: "b", label: "B", min: 0, max: 0.01, step: 0.0005, val: 0.0 },
  { key: "s", label: "S", min: 0, max: 0.1, step: 0.001, val: 0.0 },
  { key: "p", label: "P", min: 0, max: 0.1, step: 0.001, val: 0.0 },
];

let currentMode = "cooling_rate";
let schedulePoints = [
  { time: 0, temp: 950 },
  { time: 50, temp: 700 },
  { time: 186, temp: 20 },
];
let lastResult = null;
let lastCctResult = null;
let lastCctContext = null;
let customCctRates = new Set();
let presetsList = [];
let previewChart = null;
let pieChart = null;
let kinChart = null;
let phaseTempChart = null;
let kcvChart = null;
let cctTimeChart = null;
let cctRateChart = null;
let realCctRows = null;
let realCctOriginalRows = null;
let realCctTimeChart = null;
let realCctRateChart = null;
let realPhaseTimeChart = null;
let realPhaseTempChart = null;
let realPhaseRateChart = null;
let realMechStrengthChart = null;
let realMechHardnessChart = null;
let realMechKcvChart = null;
let cmpCctTimeChart = null;
let cmpCctRateChart = null;
let cmpPhasesChart = null;
let cmpStrengthChart = null;
let cmpHardnessKcvChart = null;
let lastCalibration = null;
let jmpRows = [];
let jmpCctTimeChart = null;
let jmpCctRateChart = null;
let jmpHvChart = null;

const SAMPLE_JMATPRO_ROWS = [
  { rate: 0.01, temp_pf: 803, temp_pe: 666, temp_b: null, ms: null, ms50: null, ms90: null, hv: 104 },
  { rate: 0.03, temp_pf: 798, temp_pe: 651, temp_b: null, ms: null, ms50: null, ms90: null, hv: null },
  { rate: 0.1, temp_pf: 788, temp_pe: 626, temp_b: null, ms: null, ms50: null, ms90: null, hv: 113 },
  { rate: 0.2, temp_pf: 778, temp_pe: 602, temp_b: 545, ms: null, ms50: null, ms90: null, hv: null },
  { rate: 0.3, temp_pf: 772, temp_pe: 583, temp_b: 557, ms: null, ms50: null, ms90: null, hv: null },
  { rate: 0.5, temp_pf: 765, temp_pe: null, temp_b: 564, ms: null, ms50: null, ms90: null, hv: null },
  { rate: 1, temp_pf: 750, temp_pe: null, temp_b: 565, ms: null, ms50: null, ms90: null, hv: 185 },
  { rate: 2, temp_pf: 733, temp_pe: null, temp_b: 560, ms: null, ms50: null, ms90: null, hv: null },
  { rate: 3, temp_pf: 720, temp_pe: null, temp_b: 556, ms: null, ms50: null, ms90: null, hv: null },
  { rate: 5, temp_pf: 699, temp_pe: null, temp_b: 546, ms: 412, ms50: 380, ms90: 303, hv: null },
  { rate: 10, temp_pf: 662, temp_pe: null, temp_b: 530, ms: 420, ms50: 386, ms90: 310, hv: 371 },
  { rate: 20, temp_pf: 601, temp_pe: null, temp_b: 490, ms: 424, ms50: 391, ms90: 313, hv: null },
  { rate: 30, temp_pf: 523, temp_pe: null, temp_b: 428, ms: 425, ms50: 391, ms90: 317, hv: null },
  { rate: 50, temp_pf: null, temp_pe: null, temp_b: null, ms: 427, ms50: 391, ms90: 317, hv: null },
  { rate: 100, temp_pf: null, temp_pe: null, temp_b: null, ms: 427, ms50: 391, ms90: 317, hv: 403 },
];

const SAMPLE_REAL_CCT_TEXT = `Column 01;Column 02;New Column;New Column 07;New Column 02;Column 03;New Column 05;New Column 06;New Column 08;Column 04;Column 05;Column 06;Column 07;Column 08;Column 09;Column 10;New Column 03;New Column 04
;1 С/с;3 С/с;3.5 С/с;4 С/с;5 С/с;7 С/с;8 С/с;9 С/с;10 С/с;15 С/с;20 С/с;25 С/с;30 С/с;35 С/с;40 С/с;50 С/с;100 С/с
Тн_ф;731;685;678;671;658;627;603;;;;;;;;;;
Тн_пр;679;632;612;; ;;;;;;;;;;;;
Тн_б;;;;588;596;591;588;585;583;576;571;568;566;564;562;559;550
Тн_м;;;;;;;409;415;419;429;432;434;435;436;436;437;438
Тк;626;595;544;386;420;406;399;390;384;357;339;325;314;306;298;287;257
Д_пф;86.6;90.8;90.4;26.3;7.4;2.1;1.2;0.8;0.5;0.1;0;0;0;0;0;0;0
Д_п;13.4;9.2;9.6;0;0;0;0;0;0;0;0;0;0;0;0;0;0
Д_гб;0;0;0;12.3;35.1;33.8;31.1;28.1;25.6;17.2;12.8;10.1;8.3;7.0;6.1;4.8;2.2
Д_бр;0;0;0;69.4;57.0;63.1;66.3;69.4;71.7;78.3;80.6;81.0;80.4;79.4;78.1;75.2;60.8
Д_м;0;0;0;1;0.4;1.0;1.3;1.7;2.1;4.3;6.6;8.9;11.3;13.6;15.8;20.1;37.0
Д_ао;0;0;0;0;0;0;0;0;0;0;0;0;0;0;0;0;0
Разм_зерна;11.7;7.4;7.1;4.5;2.9;1.9;1.6;1.4;1.3;0.8;0.6;0.5;0.4;0.3;0.3;0.2;0.1
Разм_бб;-;0.1;25.3;7.8;8.9;6.9;6.2;5.8;5.4;4.7;4.5;4.4;4.3;4.3;4.2;4.1;3.8
Пред_тек;377;439;449;585;564;572;578;585;590;617;639;658;675;691;706;733;830
Пред_проч;476;497;504;680;660;675;684;692;700;736;754;789;812;832;851;886;1010
Отнош;0.793;0.884;0.892;0.86;0.854;0.848;0.846;0.844;0.843;0.838;0.836;0.834;0.832;0.831;0.830;0.828;0.821
Отн.удл А5;26.4;26.7;26.2;26.6;26.9;26.9;26.8;26.7;26.6;25.6;24.4;23.3;22.1;20.9;19.8;17.7;10.0
Тв_Брин;134;140;142;191;186;190;193;195;197;207;215;222;229;234;240;250;285
Тр_Викер;135;141;143;196;190;194;107;199;202;212;221;229;235;242;247;258;296
Тв_Рокв;64;66;66;81;79;80;81;81;82;84;86;87;89;90;91;92;98
Т в/х;-36;-39;-34;-28;-25;-23;-23;-22;-22;-22;-22;-23;-24;-25;-26;-29;-38
КСВ+20;122;133;131;97;90;85;83;81;80;74;68;63;58;53;48;40;25
КСВ+0;115;127;123;89;81;76;75;73;72;67;62;58;54;50;46;38;25
КСВ-20;98;109;102;72;64;60;58;57;56;52;50;47;45;42;40;35;25
КСВ-40;68;78;68;47;42;39;38;37;37;35;34;34;33;32;32;30;25`;

const AXIS_STYLE = {
  border: { width: 2, color: "#334155" },
  ticks: { font: { size: 13, weight: "600" }, color: "#1e293b" },
  grid: { color: "rgba(148,163,184,0.25)" },
};
function axisTitle(text) {
  return { display: true, text, font: { size: 14, weight: "700" }, color: "#0f172a" };
}

function initChemGrid() {
  const grid = document.getElementById("chemGrid");
  grid.innerHTML = "";
  for (const el of ELEMENTS) {
    const div = document.createElement("div");
    div.className = "chem-item";
    div.innerHTML = `
      <label for="el_${el.key}"><span>${el.label}</span><span class="muted">${el.min}..${el.max}</span></label>
      <input type="number" id="el_${el.key}" value="${el.val}" min="${el.min}" max="${el.max}" step="${el.step}" />
    `;
    const inp = div.querySelector("input");
    inp.addEventListener("input", () => {
      const v = parseFloat(inp.value);
      inp.classList.toggle("invalid", isNaN(v) || v < el.min || v > el.max);
      debouncedCritTemps();
    });
    grid.appendChild(div);
  }
}

function getChemObj() {
  const obj = {};
  for (const el of ELEMENTS) {
    obj[el.key] = parseFloat(document.getElementById(`el_${el.key}`).value) || 0;
  }
  return obj;
}

function setChemObj(obj) {
  for (const el of ELEMENTS) {
    const inp = document.getElementById(`el_${el.key}`);
    inp.value = obj[el.key] ?? 0;
    inp.classList.remove("invalid");
  }
  updateCritTemps();
}

let critTimer = null;
function debouncedCritTemps() {
  clearTimeout(critTimer);
  critTimer = setTimeout(updateCritTemps, 180);
}

async function updateCritTemps() {
  try {
    const res = await fetch("/api/critical-temps", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(getChemObj()),
    });
    if (!res.ok) return;
    const data = await res.json();
    document.getElementById("liveAe1").textContent = data.ae1;
    document.getElementById("liveAe3").textContent = data.ae3;
    document.getElementById("liveMs").textContent = data.ms;
  } catch {}
}

function renderScheduleTable() {
  const tbody = document.querySelector("#schedTable tbody");
  tbody.innerHTML = "";
  schedulePoints.forEach((pt, idx) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td><input type="number" class="sched-input" value="${pt.time}" step="1" min="0" data-idx="${idx}" data-field="time" /></td>
      <td><input type="number" class="sched-input" value="${pt.temp}" step="5" min="-50" max="1500" data-idx="${idx}" data-field="temp" /></td>
      <td><button class="btn-del" data-idx="${idx}" title="Удалить">×</button></td>
    `;
    tbody.appendChild(tr);
  });
  tbody.querySelectorAll("input").forEach((inp) => {
    inp.addEventListener("input", () => {
      const i = parseInt(inp.dataset.idx);
      const f = inp.dataset.field;
      schedulePoints[i][f] = parseFloat(inp.value) || 0;
      renderSchedulePreview();
    });
  });
  tbody.querySelectorAll(".btn-del").forEach((btn) => {
    btn.addEventListener("click", () => {
      if (schedulePoints.length <= 2) return;
      schedulePoints.splice(parseInt(btn.dataset.idx), 1);
      renderScheduleTable();
      renderSchedulePreview();
    });
  });
}

function getPreviewPoints() {
  if (currentMode === "schedule") {
    return [...schedulePoints].sort((a, b) => a.time - b.time);
  }
  const sT = parseFloat(document.getElementById("inputStartT").value) || 950;
  const eT = parseFloat(document.getElementById("inputEndT").value) || 20;
  const cr = Math.max(parseFloat(document.getElementById("inputCR").value) || 5, 0.05);
  const dur = Math.max((sT - eT) / cr, 1);
  return [{ time: 0, temp: sT }, { time: Math.round(dur * 10) / 10, temp: eT }];
}

function renderSchedulePreview() {
  const pts = getPreviewPoints();
  const ctx = document.getElementById("schedulePreviewChart").getContext("2d");
  if (previewChart) previewChart.destroy();
  previewChart = new Chart(ctx, {
    type: "line",
    data: {
      datasets: [{
        label: "T(t), °C",
        data: pts.map((p) => ({ x: p.time, y: p.temp })),
        borderColor: "#2563eb",
        backgroundColor: "rgba(37,99,235,0.1)",
        fill: true,
        tension: 0,
        pointRadius: 3,
      }],
    },
    options: {
      animation: false,
      plugins: { legend: { display: false } },
      scales: {
        x: { type: "linear", title: { display: true, text: "Время, с", font: { size: 11 } } },
        y: { title: { display: true, text: "T, °C", font: { size: 11 } } },
      },
    },
  });
}

function buildPayload() {
  return {
    chem: getChemObj(),
    d_au: parseFloat(document.getElementById("inputDau").value) || 300,
    mode: currentMode,
    cooling_rate: parseFloat(document.getElementById("inputCR").value) || 5,
    start_temp: parseFloat(document.getElementById("inputStartT").value) || 950,
    end_temp: parseFloat(document.getElementById("inputEndT").value) || 20,
    schedule: currentMode === "schedule" ? schedulePoints : null,
  };
}

async function runSimulation() {
  const btn = document.getElementById("btnRun");
  const spinner = document.getElementById("runSpinner");
  const status = document.getElementById("statusBar");
  btn.disabled = true;
  spinner.classList.remove("hidden");
  status.classList.remove("error");
  const t0 = performance.now();
  status.textContent = "Выполняется моделирование фазовых превращений...";

  try {
    const res = await fetch("/api/simulate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(buildPayload()),
    });
    const data = await res.json();
    if (!res.ok) {
      throw new Error(data.detail || "Ошибка расчёта");
    }
    lastResult = data;
    const sec = ((performance.now() - t0) / 1000).toFixed(1);
    status.textContent = `Расчёт завершён за ${sec} с (${data.history.length} точек кинетики)`;
    document.getElementById("btnExportCsv").disabled = false;
    renderResults(data);
  } catch (err) {
    status.textContent = "Ошибка: " + err.message;
    status.classList.add("error");
  } finally {
    btn.disabled = false;
    spinner.classList.add("hidden");
  }
}

function renderResults(data) {
  document.getElementById("emptyState").classList.add("hidden");
  document.getElementById("resultsContent").classList.remove("hidden");

  const m = data.mechanical;
  const kpis = [
    { label: "Предел текучести σ0.2", val: m.yield_stress, unit: "МПа" },
    { label: "Временное сопротивление σB", val: m.tensile_stress, unit: "МПа" },
    { label: "Относит. удлинение A5", val: m.a5, unit: "%" },
    { label: "Твёрдость HB / HRC", val: `${m.hb} / ${m.hr}`, unit: "" },
    { label: "Хладноломкость FATT50", val: m.fatt, unit: "°C" },
  ];
  document.getElementById("kpiGrid").innerHTML = kpis
    .map((k) => `<div class="kpi-card"><div class="kpi-label">${k.label}</div><div class="kpi-val">${k.val} <span class="kpi-unit">${k.unit}</span></div></div>`)
    .join("");

  // Phase table & Pie chart
  const ms = data.microstructure;
  const phases = [
    { name: "Полигональный феррит (PF)", val: ms.pf, color: "#facc15" },
    { name: "Перлит (PE)", val: ms.pe, color: "#f97316" },
    { name: "Гранулярный бейнит (GB)", val: ms.gb, color: "#3b82f6" },
    { name: "Верхний / обычный бейнит (UB)", val: ms.ub, color: "#6366f1" },
    { name: "Игольчатый феррит (AF)", val: ms.af, color: "#14b8a6" },
    { name: "Мартенсит (M)", val: ms.m, color: "#ef4444" },
    { name: "Остаточный аустенит (AU)", val: ms.au, color: "#94a3b8" },
  ];
  document.querySelector("#phaseTable tbody").innerHTML = phases
    .map((p) => `<tr><td><span style="display:inline-block;width:10px;height:10px;border-radius:2px;background:${p.color};margin-right:6px;"></span>${p.name}</td><td><b>${p.val.toFixed(2)}</b></td></tr>`)
    .join("");

  const pieCtx = document.getElementById("phasePieChart").getContext("2d");
  if (pieChart) pieChart.destroy();
  const nonZero = phases.filter((p) => p.val > 0.05);
  pieChart = new Chart(pieCtx, {
    type: "doughnut",
    data: {
      labels: nonZero.map((p) => p.name),
      datasets: [{ data: nonZero.map((p) => p.val), backgroundColor: nonZero.map((p) => p.color) }],
    },
    options: { plugins: { legend: { position: "bottom", labels: { boxWidth: 12, font: { size: 11 } } } } },
  });

  // Temps table
  const ct = data.critical_temps;
  const fmtT = (v) => (v === null || v === undefined ? "—" : `${v} °C`);
  const tempsRows = [
    ["Ae1 (равновесная)", `${ct.ae1} °C`],
    ["Ae3 (равновесная)", `${ct.ae3} °C`],
    ["Ms (мартенситная точка)", `${ct.ms} °C`],
    ["Начало ферритного превращения (1%)", fmtT(ct.temp_pf)],
    ["Начало перлитного превращения (1%)", fmtT(ct.temp_pe)],
    ["Начало бейнитного превращения (1%)", fmtT(ct.temp_b)],
    ["Окончание превращения (99%)", fmtT(ct.temp_f)],
    ["Размер зерна феррита dα", ms.d_alpha ? `${ms.d_alpha} мкм` : "—"],
    ["Размер блока бейнита dB", ms.d_bainite ? `${ms.d_bainite} мкм` : "—"],
  ];
  document.querySelector("#tempsTable tbody").innerHTML = tempsRows
    .map(([k, v]) => `<tr><td>${k}</td><td><b>${v}</b></td></tr>`).join("");

  // Mech table
  const mechRows = [
    ["Предел текучести σ0.2", `${m.yield_stress} МПа`],
    ["Временное сопротивление σB", `${m.tensile_stress} МПа`],
    ["Отношение σ0.2 / σB", m.ys_ts],
    ["Относительное удлинение A4 / A5 / A10", `${m.a4} / ${m.a5} / ${m.a10} %`],
    ["Твёрдость по Бринеллю (HB)", m.hb],
    ["Твёрдость по Виккерсу (HV)", m.hv],
    ["Твёрдость по Роквеллу (HRC)", m.hr],
    ["Температура хладноломкости (FATT)", `${m.fatt} °C`],
  ];
  document.querySelector("#mechTable tbody").innerHTML = mechRows
    .map(([k, v]) => `<tr><td>${k}</td><td><b>${v}</b></td></tr>`).join("");

  renderKineticsChart();
  renderPhaseTempChart();
  renderKcvChartAndTable(m.kcv, m.fatt);
  initStepFilterDefaults(data.history);
  applyStepFilter();
}

function renderKineticsChart() {
  if (!lastResult) return;
  const h = lastResult.history;
  const xKey = document.getElementById("kinXAxis").value;
  const y2Key = document.getElementById("kinY2Axis").value;

  const series = [
    { key: "au", label: "Аустенит (%)", color: "#475569" },
    { key: "pf", label: "Феррит PF (%)", color: "#eab308" },
    { key: "pe", label: "Перлит PE (%)", color: "#f97316" },
    { key: "gb", label: "Гран. бейнит GB (%)", color: "#2563eb" },
    { key: "ub", label: "Верхн. бейнит UB (%)", color: "#7c3aed" },
    { key: "ba", label: "Игольч. феррит AF (%)", color: "#0d9488" },
    { key: "m", label: "Мартенсит M (%)", color: "#dc2626" },
  ];

  const datasets = series.map((s) => ({
    label: s.label,
    data: h.map((r) => ({ x: r[xKey], y: r[s.key] })),
    borderColor: s.color,
    borderWidth: 3.2,
    pointRadius: 0,
    yAxisID: "y",
  }));

  const scales = {
    x: {
      ...AXIS_STYLE,
      type: "linear",
      reverse: xKey === "temp_c",
      title: axisTitle(xKey === "t" ? "Время, с" : "Температура, °C"),
    },
    y: {
      ...AXIS_STYLE,
      min: 0,
      max: 100,
      title: axisTitle("Объёмная доля фазы, %"),
    },
  };

  if (y2Key !== "none") {
    datasets.push({
      label: y2Key === "temp_c" ? "Температура (°C)" : "C в аустените (%)",
      data: h.map((r) => ({ x: r[xKey], y: r[y2Key] })),
      borderColor: "#0f172a",
      borderDash: [6, 4],
      borderWidth: 2.5,
      pointRadius: 0,
      yAxisID: "y2",
    });
    scales.y2 = {
      ...AXIS_STYLE,
      position: "right",
      grid: { drawOnChartArea: false },
      title: axisTitle(y2Key === "temp_c" ? "Температура, °C" : "C в аустените, мас.%"),
    };
  }

  const ctx = document.getElementById("kineticsChart").getContext("2d");
  if (kinChart) kinChart.destroy();
  kinChart = new Chart(ctx, {
    type: "line",
    data: { datasets },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      interaction: { mode: "nearest", axis: "x", intersect: false },
      plugins: { legend: { position: "bottom", labels: { font: { size: 12, weight: "600" }, boxWidth: 16 } } },
      scales,
    },
  });
}

function renderPhaseTempChart() {
  if (!lastResult || !lastResult.history.length) return;
  const h = lastResult.history;

  // Resample to ~80 points ordered from highest T to lowest T and normalize sum = 100%
  const step = Math.max(1, Math.floor(h.length / 80));
  const pts = [];
  for (let i = 0; i < h.length; i += step) pts.push(h[i]);
  if (pts[pts.length - 1] !== h[h.length - 1]) pts.push(h[h.length - 1]);

  const keys = ["pf", "pe", "gb", "ub", "ba", "m", "au"];
  const normPts = pts.map((r) => {
    const sum = keys.reduce((acc, k) => acc + Math.max(0, r[k] || 0), 0) || 100;
    const out = { temp_c: Math.round(r.temp_c) };
    for (const k of keys) {
      out[k] = Number((((Math.max(0, r[k] || 0)) * 100.0) / sum).toFixed(2));
    }
    return out;
  });

  const series = [
    { key: "pf", label: "Феррит PF (%)", color: "#eab308", bg: "rgba(234,179,8,0.85)" },
    { key: "pe", label: "Перлит PE (%)", color: "#f97316", bg: "rgba(249,115,22,0.85)" },
    { key: "gb", label: "Гран. бейнит GB (%)", color: "#2563eb", bg: "rgba(37,99,235,0.85)" },
    { key: "ub", label: "Верхн. бейнит UB (%)", color: "#7c3aed", bg: "rgba(124,58,237,0.85)" },
    { key: "ba", label: "Игольч. феррит AF (%)", color: "#0d9488", bg: "rgba(13,148,136,0.85)" },
    { key: "m", label: "Мартенсит M (%)", color: "#dc2626", bg: "rgba(220,38,38,0.85)" },
    { key: "au", label: "Аустенит (%)", color: "#64748b", bg: "rgba(100,116,139,0.75)" },
  ];

  const datasets = series.map((s, idx) => ({
    label: s.label,
    data: normPts.map((r) => r[s.key]),
    borderColor: s.color,
    backgroundColor: s.bg,
    borderWidth: 1.5,
    pointRadius: 0,
    fill: idx === 0 ? "origin" : "-1",
    tension: 0.2,
  }));

  const ctx = document.getElementById("phaseTempChart").getContext("2d");
  if (phaseTempChart) phaseTempChart.destroy();
  phaseTempChart = new Chart(ctx, {
    type: "line",
    data: {
      labels: normPts.map((r) => r.temp_c),
      datasets,
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      interaction: { mode: "index", intersect: false },
      plugins: {
        legend: { position: "bottom", labels: { font: { size: 12, weight: "600" }, boxWidth: 16 } },
        tooltip: {
          callbacks: {
            title: (items) => `Температура: ${items[0].label} °C`,
          },
        },
      },
      scales: {
        x: {
          ...AXIS_STYLE,
          ticks: { ...AXIS_STYLE.ticks, maxTicksLimit: 14 },
          title: axisTitle("Температура, °C"),
        },
        y: {
          ...AXIS_STYLE,
          stacked: true,
          min: 0,
          max: 100,
          title: axisTitle("Нормированная доля фаз, % (100%)"),
        },
      },
    },
  });
}

function renderKcvChartAndTable(kcvList, fatt) {
  document.querySelector("#kcvTable tbody").innerHTML = kcvList
    .map((r) => `<tr><td>${r.temp} °C</td><td><b>${r.val}</b></td></tr>`).join("");

  const ctx = document.getElementById("kcvChart").getContext("2d");
  if (kcvChart) kcvChart.destroy();
  kcvChart = new Chart(ctx, {
    type: "line",
    data: {
      labels: kcvList.map((r) => r.temp),
      datasets: [{
        label: `KCV (Дж/см²)  |  FATT50 = ${fatt} °C`,
        data: kcvList.map((r) => r.val),
        borderColor: "#0f766e",
        backgroundColor: "rgba(15,118,110,0.12)",
        borderWidth: 3.2,
        fill: true,
        tension: 0.3,
        pointRadius: 5,
      }],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { labels: { font: { size: 12, weight: "600" } } } },
      scales: {
        x: { ...AXIS_STYLE, title: axisTitle("Температура испытания, °C") },
        y: { ...AXIS_STYLE, beginAtZero: true, title: axisTitle("Ударная вязкость KCV, Дж/см²") },
      },
    },
  });
}

function initStepFilterDefaults(history) {
  if (!history || !history.length) return;
  const temps = history.map((r) => r.temp_c);
  document.getElementById("stepTMax").value = Math.ceil(Math.max(...temps));
  document.getElementById("stepTMin").value = Math.floor(Math.min(...temps));
}

function applyStepFilter() {
  if (!lastResult || !lastResult.history.length) return;
  const h = lastResult.history;
  const tMax = parseFloat(document.getElementById("stepTMax").value);
  const tMin = parseFloat(document.getElementById("stepTMin").value);
  const nSteps = Math.max(2, parseInt(document.getElementById("stepCount").value) || 30);

  if (isNaN(tMax) || isNaN(tMin) || tMax <= tMin) {
    renderHistoryTable(h);
    return;
  }

  const sampled = [];
  for (let i = 0; i < nSteps; i++) {
    const targetT = tMax - ((tMax - tMin) * i) / (nSteps - 1);
    let best = h[0];
    let bestDist = Math.abs(h[0].temp_c - targetT);
    for (let j = 1; j < h.length; j++) {
      const d = Math.abs(h[j].temp_c - targetT);
      if (d < bestDist) {
        bestDist = d;
        best = h[j];
      }
    }
    if (!sampled.length || sampled[sampled.length - 1] !== best) {
      sampled.push(best);
    }
  }
  renderHistoryTable(sampled);
}

function renderHistoryTable(history) {
  document.getElementById("rowCount").textContent = `Показано строк: ${history.length} (всего в расчёте: ${lastResult ? lastResult.history.length : history.length})`;
  document.querySelector("#historyTable tbody").innerHTML = history
    .map((r) => `<tr>
      <td>${r.t}</td><td>${r.temp_c}</td><td>${r.au}</td><td>${r.pf}</td><td>${r.pe}</td>
      <td>${r.gb}</td><td>${r.ub}</td><td>${r.ba}</td><td>${r.m}</td><td>${r.c_au}</td>
    </tr>`).join("");
}

function getCctContextKey() {
  return JSON.stringify({
    chem: getChemObj(),
    d_au: parseFloat(document.getElementById("inputDau").value) || 50,
    start_temp: parseFloat(document.getElementById("inputStartT").value) || 950,
    end_temp: parseFloat(document.getElementById("inputEndT").value) || 20,
  });
}

function parseCctRates(raw) {
  return [...new Set(
    raw
      .split(/[\s,;]+/)
      .map((s) => Number(s.trim()))
      .filter((x) => !isNaN(x) && x >= 0.05 && x <= 500)
  )].sort((a, b) => a - b);
}

async function runCct() {
  const btn = document.getElementById("btnRunCct");
  const spinner = document.getElementById("cctSpinner");
  const status = document.getElementById("cctStatus");
  const rates = parseCctRates(document.getElementById("cctRatesInput").value);
  if (!rates.length) {
    status.textContent = "Ошибка: укажите скорости охлаждения (0.05–500 °C/с, например: 0.3, 1, 3, 5, 10, 20, 40, 80)";
    status.classList.add("error");
    return;
  }

  btn.disabled = true;
  document.getElementById("btnAddCctRate").disabled = true;
  spinner.classList.remove("hidden");
  status.classList.remove("error");
  const t0 = performance.now();
  status.textContent = `Параллельный расчёт ССТ диаграммы для ${rates.length} скоростей охлаждения...`;

  try {
    const ctxKey = getCctContextKey();
    const res = await fetch("/api/cct", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        chem: getChemObj(),
        d_au: parseFloat(document.getElementById("inputDau").value) || 50,
        start_temp: parseFloat(document.getElementById("inputStartT").value) || 950,
        end_temp: parseFloat(document.getElementById("inputEndT").value) || 20,
        rates,
      }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Ошибка расчёта ССТ");
    lastCctResult = data;
    lastCctContext = ctxKey;
    const sec = ((performance.now() - t0) / 1000).toFixed(1);
    status.textContent = `ССТ диаграмма построена за ${sec} с (Ae3=${data.ae3}°C, Ae1=${data.ae1}°C, Ms=${data.ms}°C)`;
    document.getElementById("cctResults").classList.remove("hidden");
    renderCctCharts();
    renderCctTable(data.rows);
  } catch (err) {
    status.textContent = "Ошибка: " + err.message;
    status.classList.add("error");
  } finally {
    btn.disabled = false;
    document.getElementById("btnAddCctRate").disabled = false;
    spinner.classList.add("hidden");
  }
}

async function addCustomCctRates() {
  const input = document.getElementById("cctAddRateInput");
  const btn = document.getElementById("btnAddCctRate");
  const btnRun = document.getElementById("btnRunCct");
  const spinner = document.getElementById("cctAddSpinner");
  const status = document.getElementById("cctStatus");

  const newRates = parseCctRates(input.value);
  if (!newRates.length) {
    status.textContent = "Ошибка: введите корректную скорость охлаждения от 0.05 до 500 °C/с (например: 2.5 или 0.5, 15)";
    status.classList.add("error");
    return;
  }

  newRates.forEach((r) => customCctRates.add(r));

  // If no diagram yet or composition/temp parameters changed, rebuild full CCT with added rates
  if (!lastCctResult || lastCctContext !== getCctContextKey()) {
    const existing = parseCctRates(document.getElementById("cctRatesInput").value);
    const merged = [...new Set([...existing, ...newRates])].sort((a, b) => a - b);
    document.getElementById("cctRatesInput").value = merged.join(", ");
    input.value = "";
    await runCct();
    return;
  }

  const existingRates = new Set(lastCctResult.rows.map((r) => r.rate));
  const toCompute = newRates.filter((r) => !existingRates.has(r));
  if (!toCompute.length) {
    status.classList.remove("error");
    status.textContent = `Скорость(и) ${newRates.join(", ")} °C/с уже присутствуют на диаграмме.`;
    input.value = "";
    renderCctCharts();
    renderCctTable(lastCctResult.rows);
    return;
  }

  btn.disabled = true;
  btnRun.disabled = true;
  spinner.classList.remove("hidden");
  status.classList.remove("error");
  const t0 = performance.now();
  status.textContent = `Расчёт и добавление скорости ${toCompute.join(", ")} °C/с на диаграмму...`;

  try {
    const res = await fetch("/api/cct", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        chem: getChemObj(),
        d_au: parseFloat(document.getElementById("inputDau").value) || 50,
        start_temp: parseFloat(document.getElementById("inputStartT").value) || 950,
        end_temp: parseFloat(document.getElementById("inputEndT").value) || 20,
        rates: toCompute,
      }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Ошибка расчёта ССТ");

    lastCctResult.rows = [...lastCctResult.rows, ...data.rows].sort((a, b) => a.rate - b.rate);
    document.getElementById("cctRatesInput").value = lastCctResult.rows.map((r) => r.rate).join(", ");
    input.value = "";

    const sec = ((performance.now() - t0) / 1000).toFixed(1);
    status.textContent = `Добавлена скорость ${toCompute.join(", ")} °C/с за ${sec} с (всего на диаграмме: ${lastCctResult.rows.length})`;
    document.getElementById("cctResults").classList.remove("hidden");
    renderCctCharts();
    renderCctTable(lastCctResult.rows);
  } catch (err) {
    status.textContent = "Ошибка: " + err.message;
    status.classList.add("error");
  } finally {
    btn.disabled = false;
    btnRun.disabled = false;
    spinner.classList.add("hidden");
  }
}

function removeCctRate(rate) {
  if (!lastCctResult) return;
  lastCctResult.rows = lastCctResult.rows.filter((r) => r.rate !== rate);
  customCctRates.delete(rate);
  document.getElementById("cctRatesInput").value = lastCctResult.rows.map((r) => r.rate).join(", ");
  if (!lastCctResult.rows.length) {
    document.getElementById("cctResults").classList.add("hidden");
    document.getElementById("cctStatus").textContent = "Все скорости удалены. Введите скорости и постройте диаграмму.";
    return;
  }
  renderCctCharts();
  renderCctTable(lastCctResult.rows);
  document.getElementById("cctStatus").textContent = `Скорость ${rate} °C/с удалена с диаграммы (осталось: ${lastCctResult.rows.length}).`;
}

function renderCctCharts() {
  if (!lastCctResult) return;
  const { start_temp, end_temp, ae1, ae3, ms, ms_50, ms_90, rows } = lastCctResult;
  const xScaleType = document.getElementById("cctXScale").value;

  const minLogT = 0.1;
  const validFinishTimes = rows.map((r) => r.time_f || r.dur).filter((x) => x > 0);
  const maxFinishT = validFinishTimes.length ? Math.max(...validFinishTimes) : 100;
  const maxPlotT = xScaleType === "linear"
    ? Math.max(maxFinishT * 1.12, ...rows.map((r) => Math.min(r.dur, (start_temp - Math.max(end_temp, 150)) / r.rate)))
    : Math.max(...rows.map((r) => r.dur));

  // 1. Temperature vs Time (CCT - JMatPro style)
  const timeDatasets = [];
  const refX0 = xScaleType === "logarithmic" ? minLogT : 0;
  const refX1 = xScaleType === "logarithmic" ? maxPlotT * 1.15 : maxPlotT * 1.04;

  // Ae3 & Ae1 horizontal lines
  timeDatasets.push(
    {
      label: `Ae3 = ${ae3} °C`,
      data: [{ x: refX0, y: ae3 }, { x: refX1, y: ae3 }],
      borderColor: "#1e293b",
      borderDash: [8, 5],
      borderWidth: 1.8,
      pointRadius: 0,
    },
    {
      label: `Ae1 = ${ae1} °C`,
      data: [{ x: refX0, y: ae1 }, { x: refX1, y: ae1 }],
      borderColor: "#475569",
      borderDash: [4, 4],
      borderWidth: 1.6,
      pointRadius: 0,
    }
  );

  // Cooling curves from T = start_temp
  for (const r of rows) {
    const tEnd = Math.min(r.dur, maxPlotT);
    const pts = [];
    const nPts = 36;
    if (xScaleType === "logarithmic") {
      const logMin = Math.log10(minLogT);
      const logMax = Math.log10(Math.max(tEnd, minLogT * 2));
      for (let i = 0; i <= nPts; i++) {
        const t = Math.pow(10, logMin + ((logMax - logMin) * i) / nPts);
        const T = start_temp - r.rate * t;
        if (T >= end_temp - 1) pts.push({ x: t, y: Math.max(end_temp, T) });
      }
    } else {
      for (let i = 0; i <= nPts; i++) {
        const t = (tEnd * i) / nPts;
        const T = start_temp - r.rate * t;
        if (T >= end_temp - 1) pts.push({ x: t, y: Math.max(end_temp, T) });
      }
    }
    if (pts.length >= 2) {
      const isCustom = customCctRates.has(r.rate);
      timeDatasets.push({
        label: isCustom ? `${r.rate} °C/с (своя)` : `${r.rate} °C/с`,
        _isCoolingCurve: true,
        _rate: r.rate,
        _hv: Math.round(r.hv),
        _isCustom: isCustom,
        data: pts,
        borderColor: isCustom ? "rgba(220,38,38,0.85)" : "rgba(100,116,139,0.55)",
        borderWidth: isCustom ? 2.4 : 1.5,
        borderDash: isCustom ? [6, 3] : undefined,
        pointRadius: 0,
        tension: 0.15,
      });
    }
  }

  // 1% Phase Start Lines
  const startLines = [
    { keyT: "temp_pf", keyX: "time_pf", label: "Феррит (1%)", color: "#eab308", style: "circle" },
    { keyT: "temp_pe", keyX: "time_pe", label: "Перлит (1%)", color: "#22c55e", style: "rect" },
    { keyT: "temp_b", keyX: "time_b", label: "Бейнит (1%)", color: "#2563eb", style: "rect" },
  ];
  for (const sl of startLines) {
    const pts = rows
      .filter((r) => r[sl.keyT] !== null && r[sl.keyX] !== null && r[sl.keyX] > 0)
      .sort((a, b) => b.rate - a.rate)
      .map((r) => ({ x: r[sl.keyX], y: r[sl.keyT] }));
    if (pts.length) {
      timeDatasets.push({
        label: sl.label,
        _field: sl.key,
        data: pts,
        borderColor: sl.color,
        backgroundColor: sl.color,
        borderWidth: 3.0,
        pointRadius: 5,
        pointStyle: sl.style,
        tension: 0.2,
      });
    }
  }

  // Horizontal Koistinen-Marburger lines for Martensite (Ms, M50%, M90%)
  const mRates = rows.filter((r) => r.m > 0.1 || r.temp_m !== null || r.au > 0.5);
  const mTimePts = (T_level) => {
    if (T_level < end_temp) return [];
    const list = (mRates.length ? mRates : rows)
      .map((r) => ({ x: Math.max(minLogT, (start_temp - T_level) / r.rate), y: T_level }))
      .sort((a, b) => a.x - b.x);
    return list;
  };
  const kmLines = [
    { T: ms, label: `Мартенсит старт Ms (${ms}°C)`, color: "#9333ea" },
    { T: ms_50, label: `Мартенсит 50% (${ms_50}°C)`, color: "#ec4899" },
    { T: ms_90, label: `Мартенсит 90% (${ms_90}°C)`, color: "#dc2626" },
  ];
  for (const km of kmLines) {
    const pts = mTimePts(km.T);
    if (pts.length) {
      timeDatasets.push({
        label: km.label,
        data: pts,
        borderColor: km.color,
        backgroundColor: km.color,
        borderWidth: 2.6,
        pointRadius: 3.5,
      });
    }
  }

  const cctCoolingAnnotationsPlugin = {
    id: "cctCoolingAnnotations",
    afterDatasetsDraw(chart) {
      const { ctx, chartArea, scales } = chart;
      if (!chartArea || !scales.y) return;
      const rateLabelT = Math.max(end_temp + 95, 115);
      const rateTargetY = Math.min(scales.y.getPixelForValue(rateLabelT), chartArea.bottom - 36);

      ctx.save();
      ctx.beginPath();
      ctx.rect(chartArea.left, chartArea.top, chartArea.right - chartArea.left, chartArea.bottom - chartArea.top);
      ctx.clip();

      chart.data.datasets.forEach((ds, idx) => {
        if (!ds._isCoolingCurve) return;
        const meta = chart.getDatasetMeta(idx);
        const pts = meta.data;
        if (!pts || pts.length < 2) return;

        // Cooling rate number at exact constant T_label along the curve
        const tLabel = (start_temp - rateLabelT) / ds._rate;
        if (tLabel > 0) {
          const rx = scales.x.getPixelForValue(tLabel);
          if (rx >= chartArea.left + 8 && rx <= chartArea.right - 8) {
            ctx.font = "700 11px system-ui, -apple-system, sans-serif";
            ctx.textAlign = "center";
            ctx.textBaseline = "middle";
            ctx.lineWidth = 4;
            ctx.strokeStyle = "#ffffff";
            ctx.strokeText(String(ds._rate), rx, rateTargetY);
            ctx.fillStyle = ds._isCustom ? "#b91c1c" : "#1e293b";
            ctx.fillText(String(ds._rate), rx, rateTargetY);
          }
        }

        // Vickers hardness (HV) in circle at the end of cooling curve
        const endPt = pts[pts.length - 1];
        const cx = Math.min(Math.max(endPt.x, chartArea.left + 14), chartArea.right - 14);
        const cy = Math.min(endPt.y, chartArea.bottom - 14);
        const rad = 12;
        ctx.beginPath();
        ctx.arc(cx, cy, rad, 0, Math.PI * 2);
        ctx.fillStyle = "#ffffff";
        ctx.fill();
        ctx.lineWidth = 1.6;
        ctx.strokeStyle = ds._isCustom ? "#dc2626" : "#334155";
        ctx.stroke();

        ctx.font = "700 10px system-ui, -apple-system, sans-serif";
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.fillStyle = ds._isCustom ? "#b91c1c" : "#0f172a";
        ctx.fillText(String(ds._hv), cx, cy + 0.5);
      });
      ctx.restore();
    },
  };

  const ctx1 = document.getElementById("cctTimeChart").getContext("2d");
  if (cctTimeChart) cctTimeChart.destroy();
  cctTimeChart = new Chart(ctx1, {
    type: "line",
    data: { datasets: timeDatasets },
    plugins: [cctCoolingAnnotationsPlugin],
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          position: "bottom",
          labels: {
            filter: (item) => !item.text.endsWith("°C/с"),
            font: { size: 12, weight: "600" },
          },
        },
      },
      scales: {
        x: {
          ...AXIS_STYLE,
          type: xScaleType,
          min: xScaleType === "logarithmic" ? minLogT : 0,
          max: xScaleType === "logarithmic" ? maxPlotT * 1.15 : Math.ceil(maxPlotT * 1.04),
          title: axisTitle(xScaleType === "logarithmic" ? "Время, с (log)" : "Время, с"),
        },
        y: {
          ...AXIS_STYLE,
          min: 0,
          max: Math.ceil(Math.max(start_temp, ae3 + 50) / 50) * 50,
          title: axisTitle("Температура, °C"),
        },
      },
    },
  });

  // 2. Temperature vs Cooling Rate (JMatPro style)
  const minRate = Math.min(...rows.map((r) => r.rate));
  const maxRate = Math.max(...rows.map((r) => r.rate));
  const maxRateY = Math.ceil(Math.max(start_temp, ae3 + 50) / 50) * 50;
  const rateDatasets = [
    {
      label: `Ae3 = ${ae3} °C`,
      data: [{ x: xScaleType === "logarithmic" ? minRate : 0, y: ae3 }, { x: maxRate, y: ae3 }],
      borderColor: "#1e293b",
      borderDash: [8, 5],
      borderWidth: 1.8,
      pointRadius: 0,
    },
    {
      label: `Ae1 = ${ae1} °C`,
      data: [{ x: xScaleType === "logarithmic" ? minRate : 0, y: ae1 }, { x: maxRate, y: ae1 }],
      borderColor: "#475569",
      borderDash: [4, 4],
      borderWidth: 1.6,
      pointRadius: 0,
    },
  ];

  for (const r of rows) {
    if (!customCctRates.has(r.rate)) continue;
    rateDatasets.push({
      label: `${r.rate} °C/с (своя)`,
      data: [{ x: r.rate, y: 0 }, { x: r.rate, y: maxRateY }],
      borderColor: "rgba(220,38,38,0.75)",
      borderDash: [6, 3],
      borderWidth: 2.0,
      pointRadius: 0,
    });
  }

  for (const sl of startLines) {
    const pts = rows
      .filter((r) => r[sl.keyT] !== null)
      .map((r) => ({ x: r.rate, y: r[sl.keyT] }))
      .sort((a, b) => a.x - b.x);
    if (pts.length) {
      rateDatasets.push({
        label: sl.label,
        data: pts,
        borderColor: sl.color,
        backgroundColor: sl.color,
        borderWidth: 3.0,
        pointRadius: 5,
        pointStyle: sl.style,
        tension: 0.2,
      });
    }
  }

  for (const km of kmLines) {
    if (km.T < end_temp) continue;
    const pts = (mRates.length ? mRates : rows)
      .map((r) => ({ x: r.rate, y: km.T }))
      .sort((a, b) => a.x - b.x);
    if (pts.length) {
      rateDatasets.push({
        label: km.label,
        data: pts,
        borderColor: km.color,
        backgroundColor: km.color,
        borderWidth: 2.6,
        pointRadius: 3.5,
      });
    }
  }

  const ctx2 = document.getElementById("cctRateChart").getContext("2d");
  if (cctRateChart) cctRateChart.destroy();
  cctRateChart = new Chart(ctx2, {
    type: "line",
    data: { datasets: rateDatasets },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { position: "bottom", labels: { font: { size: 12, weight: "600" } } } },
      scales: {
        x: {
          ...AXIS_STYLE,
          type: xScaleType,
          min: xScaleType === "logarithmic" ? undefined : 0,
          max: xScaleType === "logarithmic" ? undefined : Math.ceil(maxRate * 1.05),
          title: axisTitle(xScaleType === "logarithmic" ? "Скорость охлаждения, °C/с (log)" : "Скорость охлаждения, °C/с"),
        },
        y: {
          ...AXIS_STYLE,
          min: 0,
          max: Math.ceil(Math.max(start_temp, ae3 + 50) / 50) * 50,
          title: axisTitle("Температура превращения, °C"),
        },
      },
    },
  });
}

function renderCctTable(rows) {
  const f = (v) => (v === null || v === undefined ? "—" : v);
  const tbody = document.querySelector("#cctTable tbody");
  tbody.innerHTML = rows
    .map((r) => `<tr>
      <td><b>${r.rate}</b>${customCctRates.has(r.rate) ? '<span class="badge-custom">своя</span>' : ""}</td><td>${r.dur}</td>
      <td>${f(r.temp_pf)}</td><td>${f(r.temp_pe)}</td><td>${f(r.temp_b)}</td><td>${f(r.temp_m)}</td><td>${f(r.temp_f)}</td>
      <td>${r.pf}</td><td>${r.pe}</td><td>${r.gb}</td><td>${r.ub}</td><td>${r.m}</td>
      <td>${r.hv}</td><td>${r.yield_stress}</td><td>${r.tensile_stress}</td>
      <td class="no-print"><button class="btn-icon" data-remove-rate="${r.rate}" title="Удалить скорость с диаграммы">×</button></td>
    </tr>`).join("");
}

function parseRealCctText(text) {
  const lines = text.split(/\r?\n/).map((l) => l.trimEnd()).filter((l) => l.trim().length > 0);
  if (lines.length < 3) throw new Error("Файл слишком короткий");

  const sample = lines.slice(0, 3).join("\n");
  const sep = sample.includes(";") ? ";" : sample.includes("\t") ? "\t" : ",";
  const splitRow = (line) => line.split(sep).map((c) => c.trim());

  let rateRowIdx = -1;
  let rates = [];
  for (let i = 0; i < Math.min(5, lines.length); i++) {
    const cells = splitRow(lines[i]);
    if (/^column\s*\d+/i.test(cells[0])) continue;
    const parsed = cells.slice(1).map((c) => {
      const m = c.replace(",", ".").match(/[-+]?\d*\.?\d+/);
      return m ? parseFloat(m[0]) : NaN;
    });
    const valid = parsed.filter((x) => !isNaN(x) && x > 0);
    if (valid.length >= 2) {
      rateRowIdx = i;
      rates = parsed;
      break;
    }
  }
  if (rateRowIdx === -1) throw new Error("Не найдена строка со скоростями охлаждения (например: ;1 С/с;3 С/с;...)");

  const rows = rates
    .map((rate, idx) => (isNaN(rate) || rate <= 0 ? null : { _col: idx + 1, rate }))
    .filter(Boolean);

  const keyMap = [
    [/^тн[_\s]*ф/i, "t_pf"],
    [/^тн[_\s]*пр/i, "t_pe"],
    [/^тн[_\s]*б/i, "t_b"],
    [/^тн[_\s]*м/i, "t_m"],
    [/^тк$/i, "t_f"],
    [/^д[_\s]*пф/i, "pf"],
    [/^д[_\s]*п$/i, "pe"],
    [/^д[_\s]*гб/i, "gb"],
    [/^д[_\s]*бр/i, "ub"],
    [/^д[_\s]*м/i, "m"],
    [/^д[_\s]*ао/i, "au"],
    [/^разм[_\s]*зерн/i, "d_grain"],
    [/^разм[_\s]*бб/i, "d_bb"],
    [/^пред[_\s]*тек/i, "ys"],
    [/^пред[_\s]*проч/i, "ts"],
    [/^отнош/i, "ys_ts"],
    [/^отн\.?\s*удл/i, "a5"],
    [/^тв[_\s]*брин/i, "hb"],
    [/^т[рв][_\s]*викер/i, "hv"],
    [/^тв[_\s]*рокв/i, "hr"],
    [/^т\s*в\/?х/i, "t_vh"],
    [/^ксв\s*\+\s*20/i, "kcv20"],
    [/^ксв\s*\+\s*0/i, "kcv0"],
    [/^ксв\s*-\s*20/i, "kcv_20"],
    [/^ксв\s*-\s*40/i, "kcv_40"],
  ];

  for (let i = rateRowIdx + 1; i < lines.length; i++) {
    const cells = splitRow(lines[i]);
    const label = (cells[0] || "").trim();
    if (!label) continue;
    const match = keyMap.find(([re]) => re.test(label));
    if (!match) continue;
    const field = match[1];
    for (const r of rows) {
      const raw = (cells[r._col] ?? "").trim();
      if (!raw || raw === "-" || raw === "—") {
        r[field] = null;
      } else {
        const val = parseFloat(raw.replace(",", "."));
        r[field] = isNaN(val) ? null : val;
      }
    }
  }

  rows.sort((a, b) => a.rate - b.rate);
  return rows;
}

function loadRealCctFromText(text, sourceLabel) {
  const status = document.getElementById("realCctStatus");
  try {
    realCctRows = parseRealCctText(text);
    realCctOriginalRows = JSON.parse(JSON.stringify(realCctRows));
    document.getElementById("btnResetRealCctPoints").classList.add("hidden");
    status.classList.remove("error");
    status.textContent = `Загружено (${sourceLabel}): ${realCctRows.length} скоростей охлаждения (${realCctRows[0].rate} – ${realCctRows[realCctRows.length - 1].rate} °C/с).`;
    document.getElementById("realCctResults").classList.remove("hidden");
    renderRealCctCharts();
    renderRealCctTable();
  } catch (err) {
    status.classList.add("error");
    status.textContent = "Ошибка загрузки: " + err.message;
  }
}

function removeRealCctPoint(rate, field, label) {
  if (!realCctRows) return;
  const row = realCctRows.find((r) => Math.abs(r.rate - rate) < 1e-6);
  if (!row || row[field] === null || row[field] === undefined) return;
  const oldVal = row[field];
  row[field] = null;
  document.getElementById("btnResetRealCctPoints").classList.remove("hidden");
  const status = document.getElementById("realCctStatus");
  status.classList.remove("error");
  status.textContent = `Удалена точка «${label || field}» = ${oldVal} при v = ${rate} °C/с.`;
  renderRealCctCharts();
  renderRealCctTable();
  renderCompareAll();
}

function removeRealCctRow(rate) {
  if (!realCctRows) return;
  realCctRows = realCctRows.filter((r) => Math.abs(r.rate - rate) >= 1e-6);
  document.getElementById("btnResetRealCctPoints").classList.remove("hidden");
  const status = document.getElementById("realCctStatus");
  status.classList.remove("error");
  status.textContent = `Удалена вся строка для скорости v = ${rate} °C/с (осталось: ${realCctRows.length}).`;
  renderRealCctCharts();
  renderRealCctTable();
  renderCompareAll();
}

function resetRealCctPoints() {
  if (!realCctOriginalRows) return;
  realCctRows = JSON.parse(JSON.stringify(realCctOriginalRows));
  document.getElementById("btnResetRealCctPoints").classList.add("hidden");
  const status = document.getElementById("realCctStatus");
  status.classList.remove("error");
  status.textContent = `Все исходные точки восстановлены (${realCctRows.length} скоростей).`;
  renderRealCctCharts();
  renderRealCctTable();
  renderCompareAll();
}

function handleRealChartPointClick(evt, _elements, chart) {
  const hits = chart.getElementsAtEventForMode(evt, "nearest", { intersect: true }, true);
  if (!hits.length) return;
  const hit = hits[0];
  const ds = chart.data.datasets[hit.datasetIndex];
  const pt = ds.data[hit.index];
  if (ds._field && pt && pt.rate !== undefined) {
    removeRealCctPoint(pt.rate, ds._field, ds.label);
  }
}

function renderRealCctCharts() {
  if (!realCctRows || !realCctRows.length) return;
  const rows = realCctRows;
  const startTemp = parseFloat(document.getElementById("realCctStartT").value) || 950;
  const endTemp = 20;
  const xScaleType = document.getElementById("realCctXScale").value;
  const minLogT = 0.1;

  const timeOf = (T, rate) => (T !== null && T !== undefined ? (startTemp - T) / rate : null);
  const finishTimes = rows
    .map((r) => timeOf(r.t_f, r.rate))
    .filter((x) => x !== null && x > 0);
  const maxFinishT = finishTimes.length ? Math.max(...finishTimes) : 100;
  const maxPlotT = xScaleType === "linear"
    ? maxFinishT * 1.12
    : Math.max(...rows.map((r) => (startTemp - endTemp) / r.rate));

  const ae3 = parseFloat(document.getElementById("liveAe3")?.textContent);
  const ae1 = parseFloat(document.getElementById("liveAe1")?.textContent);
  const refX0 = xScaleType === "logarithmic" ? minLogT : 0;
  const refX1 = xScaleType === "logarithmic" ? maxPlotT * 1.15 : maxPlotT * 1.04;

  // 1. Real CCT: Temperature vs Time
  const timeDatasets = [];
  if (!isNaN(ae3)) {
    timeDatasets.push({
      label: `Ae3 = ${ae3} °C`,
      data: [{ x: refX0, y: ae3 }, { x: refX1, y: ae3 }],
      borderColor: "#1e293b", borderDash: [8, 5], borderWidth: 1.8, pointRadius: 0,
    });
  }
  if (!isNaN(ae1)) {
    timeDatasets.push({
      label: `Ae1 = ${ae1} °C`,
      data: [{ x: refX0, y: ae1 }, { x: refX1, y: ae1 }],
      borderColor: "#475569", borderDash: [4, 4], borderWidth: 1.6, pointRadius: 0,
    });
  }

  for (const r of rows) {
    const dur = (startTemp - endTemp) / r.rate;
    const tEnd = Math.min(dur, maxPlotT);
    const pts = [];
    const nPts = 36;
    if (xScaleType === "logarithmic") {
      const logMin = Math.log10(minLogT);
      const logMax = Math.log10(Math.max(tEnd, minLogT * 2));
      for (let i = 0; i <= nPts; i++) {
        const t = Math.pow(10, logMin + ((logMax - logMin) * i) / nPts);
        const T = startTemp - r.rate * t;
        if (T >= endTemp - 1) pts.push({ x: t, y: Math.max(endTemp, T) });
      }
    } else {
      for (let i = 0; i <= nPts; i++) {
        const t = (tEnd * i) / nPts;
        const T = startTemp - r.rate * t;
        if (T >= endTemp - 1) pts.push({ x: t, y: Math.max(endTemp, T) });
      }
    }
    if (pts.length >= 2) {
      timeDatasets.push({
        label: `${r.rate} °C/с`,
        data: pts,
        borderColor: "rgba(100,116,139,0.45)",
        borderWidth: 1.4,
        pointRadius: 0,
        tension: 0.15,
      });
    }
  }

  const realStartLines = [
    { key: "t_pf", label: "Тн_ф (Феррит)", color: "#eab308", style: "circle" },
    { key: "t_pe", label: "Тн_пр (Перлит)", color: "#22c55e", style: "rect" },
    { key: "t_b", label: "Тн_б (Бейнит)", color: "#2563eb", style: "rect" },
    { key: "t_m", label: "Тн_м (Мартенсит)", color: "#9333ea", style: "triangle" },
    { key: "t_f", label: "Тк (Конец превращения)", color: "#0f766e", style: "circle" },
  ];

  for (const sl of realStartLines) {
    const pts = rows
      .filter((r) => r[sl.key] !== null && r[sl.key] !== undefined)
      .sort((a, b) => b.rate - a.rate)
      .map((r) => ({ x: Math.max(minLogT, timeOf(r[sl.key], r.rate)), y: r[sl.key], rate: r.rate }))
      .filter((p) => p.x > 0);
    if (pts.length) {
      timeDatasets.push({
        label: sl.label,
        _field: sl.key,
        data: pts,
        borderColor: sl.color,
        backgroundColor: sl.color,
        borderWidth: 3.0,
        pointRadius: 5,
        pointStyle: sl.style,
        tension: 0.2,
      });
    }
  }

  const maxY = Math.ceil(Math.max(startTemp, isNaN(ae3) ? 0 : ae3 + 50) / 50) * 50;
  if (realCctTimeChart) realCctTimeChart.destroy();
  realCctTimeChart = new Chart(document.getElementById("realCctTimeChart").getContext("2d"), {
    type: "line",
    data: { datasets: timeDatasets },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      onClick: handleRealChartPointClick,
      plugins: {
        legend: {
          position: "bottom",
          labels: { filter: (item) => !item.text.endsWith("°C/с"), font: { size: 12, weight: "600" } },
        },
      },
      scales: {
        x: {
          ...AXIS_STYLE,
          type: xScaleType,
          min: xScaleType === "logarithmic" ? minLogT : 0,
          max: xScaleType === "logarithmic" ? maxPlotT * 1.15 : Math.ceil(maxPlotT * 1.04),
          title: axisTitle(xScaleType === "logarithmic" ? "Время, с (log)" : "Время, с"),
        },
        y: { ...AXIS_STYLE, min: 0, max: maxY, title: axisTitle("Температура, °C") },
      },
    },
  });

  // 2. Real CCT: Temperature vs Cooling Rate
  const minRate = Math.min(...rows.map((r) => r.rate));
  const maxRate = Math.max(...rows.map((r) => r.rate));
  const rateDatasets = [];
  if (!isNaN(ae3)) {
    rateDatasets.push({
      label: `Ae3 = ${ae3} °C`,
      data: [{ x: xScaleType === "logarithmic" ? minRate : 0, y: ae3 }, { x: maxRate, y: ae3 }],
      borderColor: "#1e293b", borderDash: [8, 5], borderWidth: 1.8, pointRadius: 0,
    });
  }
  if (!isNaN(ae1)) {
    rateDatasets.push({
      label: `Ae1 = ${ae1} °C`,
      data: [{ x: xScaleType === "logarithmic" ? minRate : 0, y: ae1 }, { x: maxRate, y: ae1 }],
      borderColor: "#475569", borderDash: [4, 4], borderWidth: 1.6, pointRadius: 0,
    });
  }
  for (const sl of realStartLines) {
    const pts = rows
      .filter((r) => r[sl.key] !== null && r[sl.key] !== undefined)
      .sort((a, b) => a.rate - b.rate)
      .map((r) => ({ x: r.rate, y: r[sl.key], rate: r.rate }));
    if (pts.length) {
      rateDatasets.push({
        label: sl.label,
        _field: sl.key,
        data: pts,
        borderColor: sl.color,
        backgroundColor: sl.color,
        borderWidth: 3.0,
        pointRadius: 5,
        pointStyle: sl.style,
        tension: 0.2,
      });
    }
  }

  if (realCctRateChart) realCctRateChart.destroy();
  realCctRateChart = new Chart(document.getElementById("realCctRateChart").getContext("2d"), {
    type: "line",
    data: { datasets: rateDatasets },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      onClick: handleRealChartPointClick,
      plugins: { legend: { position: "bottom", labels: { font: { size: 12, weight: "600" } } } },
      scales: {
        x: {
          ...AXIS_STYLE,
          type: xScaleType,
          min: xScaleType === "logarithmic" ? undefined : 0,
          max: xScaleType === "logarithmic" ? undefined : Math.ceil(maxRate * 1.05),
          title: axisTitle(xScaleType === "logarithmic" ? "Скорость охлаждения, °C/с (log)" : "Скорость охлаждения, °C/с"),
        },
        y: { ...AXIS_STYLE, min: 0, max: maxY, title: axisTitle("Температура превращения, °C") },
      },
    },
  });

  // 3. Phase composition (100% stacked area) vs Time (t_f) and vs Temperature (T_f)
  const phaseSpecs = [
    { key: "pf", label: "ПФ (%)", color: "#eab308", bg: "rgba(234,179,8,0.78)" },
    { key: "pe", label: "П (%)", color: "#22c55e", bg: "rgba(34,197,94,0.78)" },
    { key: "gb", label: "ГБ (%)", color: "#0284c7", bg: "rgba(2,132,199,0.78)" },
    { key: "ub", label: "БР (%)", color: "#2563eb", bg: "rgba(37,99,235,0.78)" },
    { key: "m", label: "М (%)", color: "#dc2626", bg: "rgba(220,38,38,0.78)" },
    { key: "au", label: "АО (%)", color: "#64748b", bg: "rgba(100,116,139,0.78)" },
  ];
  const buildStackedPhaseDatasets = (orderedRows, getX) => {
    const normRows = orderedRows.map((r) => {
      const sum = phaseSpecs.reduce((acc, p) => acc + Math.max(0, r[p.key] || 0), 0) || 1;
      const obj = { x: getX(r), rate: r.rate, t_f: r.t_f, tk: timeOf(r.t_f, r.rate) };
      for (const p of phaseSpecs) obj[p.key] = +((Math.max(0, r[p.key] || 0) / sum) * 100).toFixed(2);
      return obj;
    });
    return phaseSpecs.map((p, idx) => ({
      label: p.label,
      data: normRows.map((nr) => ({ x: nr.x, y: nr[p.key], rate: nr.rate, t_f: nr.t_f, tk: nr.tk })),
      borderColor: p.color,
      backgroundColor: p.bg,
      borderWidth: 2,
      pointRadius: 2.5,
      fill: idx === 0 ? "origin" : "-1",
      tension: 0.15,
    }));
  };

  const rowsByRate = [...rows].sort((a, b) => a.rate - b.rate);
  if (realPhaseRateChart) realPhaseRateChart.destroy();
  realPhaseRateChart = new Chart(document.getElementById("realPhaseRateChart").getContext("2d"), {
    type: "line",
    data: { datasets: buildStackedPhaseDatasets(rowsByRate, (r) => r.rate) },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      interaction: { mode: "index", intersect: false },
      plugins: {
        legend: { position: "bottom", labels: { font: { size: 12, weight: "600" } } },
        tooltip: {
          callbacks: {
            title: (items) => {
              const raw = items[0]?.raw;
              return raw ? `v = ${raw.x} °C/с (T_к = ${raw.t_f ?? "—"} °C)` : "";
            },
          },
        },
      },
      scales: {
        x: {
          ...AXIS_STYLE,
          type: xScaleType,
          min: xScaleType === "logarithmic" ? undefined : 0,
          title: axisTitle(xScaleType === "logarithmic" ? "Скорость охлаждения, °C/с (log)" : "Скорость охлаждения, °C/с"),
        },
        y: { ...AXIS_STYLE, stacked: true, min: 0, max: 100, title: axisTitle("Доля фаз (норм.), %") },
      },
    },
  });

  const rowsByTime = rows
    .filter((r) => r.t_f !== null && timeOf(r.t_f, r.rate) > 0)
    .sort((a, b) => timeOf(a.t_f, a.rate) - timeOf(b.t_f, b.rate));
  if (realPhaseTimeChart) realPhaseTimeChart.destroy();
  realPhaseTimeChart = new Chart(document.getElementById("realPhaseTimeChart").getContext("2d"), {
    type: "line",
    data: { datasets: buildStackedPhaseDatasets(rowsByTime, (r) => +timeOf(r.t_f, r.rate).toFixed(2)) },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      interaction: { mode: "index", intersect: false },
      plugins: {
        legend: { position: "bottom", labels: { font: { size: 12, weight: "600" } } },
        tooltip: {
          callbacks: {
            title: (items) => {
              const raw = items[0]?.raw;
              return raw ? `t_к = ${raw.x} с (v = ${raw.rate} °C/с, T_к = ${raw.t_f} °C)` : "";
            },
          },
        },
      },
      scales: {
        x: {
          ...AXIS_STYLE,
          type: xScaleType,
          title: axisTitle(xScaleType === "logarithmic" ? "Время окончания t_к, с (log)" : "Время окончания t_к, с"),
        },
        y: { ...AXIS_STYLE, stacked: true, min: 0, max: 100, title: axisTitle("Доля фаз (норм.), %") },
      },
    },
  });

  const rowsByTemp = rows
    .filter((r) => r.t_f !== null)
    .sort((a, b) => a.t_f - b.t_f);
  if (realPhaseTempChart) realPhaseTempChart.destroy();
  realPhaseTempChart = new Chart(document.getElementById("realPhaseTempChart").getContext("2d"), {
    type: "line",
    data: { datasets: buildStackedPhaseDatasets(rowsByTemp, (r) => r.t_f) },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      interaction: { mode: "index", intersect: false },
      plugins: {
        legend: { position: "bottom", labels: { font: { size: 12, weight: "600" } } },
        tooltip: {
          callbacks: {
            title: (items) => {
              const raw = items[0]?.raw;
              return raw ? `T_к = ${raw.x} °C (v = ${raw.rate} °C/с)` : "";
            },
          },
        },
      },
      scales: {
        x: { ...AXIS_STYLE, type: "linear", title: axisTitle("Температура окончания T_к, °C") },
        y: { ...AXIS_STYLE, stacked: true, min: 0, max: 100, title: axisTitle("Доля фаз (норм.), %") },
      },
    },
  });

  // 4. Mechanical properties: Strength & Elongation
  const mechRateOpts = (yTitle, y2Title) => ({
    responsive: true,
    maintainAspectRatio: false,
    onClick: handleRealChartPointClick,
    interaction: { mode: "index", intersect: false },
    plugins: { legend: { position: "bottom", labels: { font: { size: 12, weight: "600" } } } },
    scales: {
      x: {
        ...AXIS_STYLE,
        type: xScaleType,
        min: xScaleType === "logarithmic" ? undefined : 0,
        title: axisTitle(xScaleType === "logarithmic" ? "Скорость охлаждения, °C/с (log)" : "Скорость охлаждения, °C/с"),
      },
      y: { ...AXIS_STYLE, position: "left", title: axisTitle(yTitle) },
      ...(y2Title ? {
        y2: { ...AXIS_STYLE, position: "right", grid: { drawOnChartArea: false }, title: axisTitle(y2Title) },
      } : {}),
    },
  });

  const ptsByRate = (field) => rows
    .filter((r) => r[field] !== null && r[field] !== undefined)
    .map((r) => ({ x: r.rate, y: r[field], rate: r.rate }));

  if (realMechStrengthChart) realMechStrengthChart.destroy();
  realMechStrengthChart = new Chart(document.getElementById("realMechStrengthChart").getContext("2d"), {
    type: "line",
    data: {
      datasets: [
        { label: "Предел прочности σ_B, МПа", _field: "ts", data: ptsByRate("ts"), borderColor: "#dc2626", backgroundColor: "#dc2626", borderWidth: 3.0, pointRadius: 4, tension: 0.2, yAxisID: "y" },
        { label: "Предел текучести σ_0.2, МПа", _field: "ys", data: ptsByRate("ys"), borderColor: "#2563eb", backgroundColor: "#2563eb", borderWidth: 3.0, pointRadius: 4, tension: 0.2, yAxisID: "y" },
        { label: "Отн. удлинение A5, %", _field: "a5", data: ptsByRate("a5"), borderColor: "#16a34a", backgroundColor: "#16a34a", borderWidth: 2.8, borderDash: [6, 4], pointRadius: 4, tension: 0.2, yAxisID: "y2" },
      ],
    },
    options: mechRateOpts("Напряжение, МПа", "Удлинение A5, %"),
  });

  // 5. Hardness (HB, HV, HR)
  if (realMechHardnessChart) realMechHardnessChart.destroy();
  realMechHardnessChart = new Chart(document.getElementById("realMechHardnessChart").getContext("2d"), {
    type: "line",
    data: {
      datasets: [
        { label: "HV (Виккерс)", _field: "hv", data: ptsByRate("hv"), borderColor: "#2563eb", backgroundColor: "#2563eb", borderWidth: 2.8, pointRadius: 4, tension: 0.2 },
        { label: "HB (Бринелль)", _field: "hb", data: ptsByRate("hb"), borderColor: "#f59e0b", backgroundColor: "#f59e0b", borderWidth: 2.8, pointRadius: 4, tension: 0.2 },
        { label: "HR (Роквелл)", _field: "hr", data: ptsByRate("hr"), borderColor: "#9333ea", backgroundColor: "#9333ea", borderWidth: 2.6, borderDash: [5, 4], pointRadius: 4, tension: 0.2 },
      ],
    },
    options: mechRateOpts("Твёрдость (HB / HV / HR)", null),
  });

  // 6. Impact toughness (KCV) & T_vh
  if (realMechKcvChart) realMechKcvChart.destroy();
  realMechKcvChart = new Chart(document.getElementById("realMechKcvChart").getContext("2d"), {
    type: "line",
    data: {
      datasets: [
        { label: "KCV +20°C", _field: "kcv20", data: ptsByRate("kcv20"), borderColor: "#16a34a", backgroundColor: "#16a34a", borderWidth: 2.6, pointRadius: 3.5, tension: 0.2, yAxisID: "y" },
        { label: "KCV 0°C", _field: "kcv0", data: ptsByRate("kcv0"), borderColor: "#0284c7", backgroundColor: "#0284c7", borderWidth: 2.6, pointRadius: 3.5, tension: 0.2, yAxisID: "y" },
        { label: "KCV -20°C", _field: "kcv_20", data: ptsByRate("kcv_20"), borderColor: "#2563eb", backgroundColor: "#2563eb", borderWidth: 2.6, pointRadius: 3.5, tension: 0.2, yAxisID: "y" },
        { label: "KCV -40°C", _field: "kcv_40", data: ptsByRate("kcv_40"), borderColor: "#7c3aed", backgroundColor: "#7c3aed", borderWidth: 2.6, pointRadius: 3.5, tension: 0.2, yAxisID: "y" },
        { label: "T в/х, °C", _field: "t_vh", data: ptsByRate("t_vh"), borderColor: "#dc2626", backgroundColor: "#dc2626", borderWidth: 2.6, borderDash: [6, 4], pointRadius: 4, tension: 0.2, yAxisID: "y2" },
      ],
    },
    options: mechRateOpts("Ударная вязкость KCV, Дж/см²", "Порог T в/х, °C"),
  });
}

function renderRealCctTable() {
  if (!realCctRows) return;
  const startTemp = parseFloat(document.getElementById("realCctStartT").value) || 950;
  const c = (r, field) => {
    const v = r[field];
    if (v === null || v === undefined) return "<td>—</td>";
    return `<td class="cell-removable" data-rate="${r.rate}" data-field="${field}" title="Кликните, чтобы удалить выброс">${v}</td>`;
  };
  document.querySelector("#realCctTable tbody").innerHTML = realCctRows
    .map((r) => {
      const tk = r.t_f !== null && r.t_f !== undefined ? ((startTemp - r.t_f) / r.rate).toFixed(1) : "—";
      return `<tr>
        <td><b>${r.rate}</b></td><td>${tk}</td>
        ${c(r, "t_pf")}${c(r, "t_pe")}${c(r, "t_b")}${c(r, "t_m")}${c(r, "t_f")}
        ${c(r, "pf")}${c(r, "pe")}${c(r, "gb")}${c(r, "ub")}${c(r, "m")}${c(r, "au")}
        ${c(r, "d_grain")}${c(r, "d_bb")}
        ${c(r, "ys")}${c(r, "ts")}${c(r, "ys_ts")}${c(r, "a5")}
        ${c(r, "hb")}${c(r, "hv")}${c(r, "hr")}
        ${c(r, "t_vh")}${c(r, "kcv20")}${c(r, "kcv0")}${c(r, "kcv_20")}${c(r, "kcv_40")}
        <td class="no-print"><button class="btn-icon" data-remove-real-rate="${r.rate}" title="Удалить всю строку скорости">×</button></td>
      </tr>`;
    }).join("");
}

function fitLinearCalibration(pairs) {
  const n = pairs.length;
  if (!n) return null;
  let sumDiff = 0, sumAbs = 0, sumSq = 0;
  let sumX = 0, sumY = 0;
  for (const [x, y] of pairs) {
    const d = x - y;
    sumDiff += d;
    sumAbs += Math.abs(d);
    sumSq += d * d;
    sumX += x;
    sumY += y;
  }
  const mx = sumX / n;
  const my = sumY / n;
  let num = 0, den = 0;
  for (const [x, y] of pairs) {
    num += (x - mx) * (y - my);
    den += (x - mx) * (x - mx);
  }
  let a = 1.0;
  let b = my - mx;
  if (n >= 3 && den > 1e-6) {
    const slope = num / den;
    if (slope >= 0.25 && slope <= 2.5) {
      a = slope;
      b = my - a * mx;
    }
  }
  let sumAbsAfter = 0;
  for (const [x, y] of pairs) {
    sumAbsAfter += Math.abs(a * x + b - y);
  }
  return {
    n,
    bias: sumDiff / n,
    mae: sumAbs / n,
    rmse: Math.sqrt(sumSq / n),
    a,
    b,
    maeAfter: sumAbsAfter / n,
  };
}

function computeCalibrationSuite(matched) {
  const specs = [
    { id: "temp_pf", label: "Тн_ф (Феррит), °C", getC: (c) => c.temp_pf, getR: (r) => r.t_pf },
    { id: "temp_pe", label: "Тн_пр (Перлит), °C", getC: (c) => c.temp_pe, getR: (r) => r.t_pe },
    { id: "temp_b", label: "Тн_б (Бейнит), °C", getC: (c) => c.temp_b, getR: (r) => r.t_b },
    { id: "temp_m", label: "Тн_м (Мартенсит), °C", getC: (c) => c.temp_m, getR: (r) => r.t_m },
    { id: "temp_f", label: "Тк (Конец превр.), °C", getC: (c) => c.temp_f, getR: (r) => r.t_f },
    { id: "pf", label: "Доля ПФ, %", getC: (c) => c.pf, getR: (r) => r.pf },
    { id: "pe", label: "Доля П, %", getC: (c) => c.pe, getR: (r) => r.pe },
    { id: "b_sum", label: "Доля Б (ГБ+БР), %", getC: (c) => (c.gb || 0) + (c.ub || 0), getR: (r) => (r.gb || 0) + (r.ub || 0) },
    { id: "m", label: "Доля М, %", getC: (c) => c.m, getR: (r) => r.m },
    { id: "yield_stress", label: "Предел текучести σ₀.₂, МПа", getC: (c) => c.yield_stress, getR: (r) => r.ys },
    { id: "tensile_stress", label: "Предел прочности σ_B, МПа", getC: (c) => c.tensile_stress, getR: (r) => r.ts },
    { id: "hv", label: "Твёрдость HV", getC: (c) => c.hv, getR: (r) => r.hv },
    { id: "kcv20", label: "KCV +20°C, Дж/см²", getC: (c) => c.kcv20, getR: (r) => r.kcv20 },
    { id: "kcv_20", label: "KCV -20°C, Дж/см²", getC: (c) => c.kcv_20, getR: (r) => r.kcv_20 },
    { id: "fatt", label: "Порог T в/х, °C", getC: (c) => c.fatt, getR: (r) => r.t_vh },
  ];
  const map = {};
  const list = [];
  for (const sp of specs) {
    const pairs = [];
    for (const { calc, real } of matched) {
      const cv = sp.getC(calc);
      const rv = sp.getR(real);
      if (cv !== null && cv !== undefined && !isNaN(cv) && rv !== null && rv !== undefined && !isNaN(rv)) {
        pairs.push([cv, rv]);
      }
    }
    const fit = fitLinearCalibration(pairs);
    if (fit) {
      map[sp.id] = fit;
      list.push({ id: sp.id, label: sp.label, ...fit });
    }
  }
  lastCalibration = { map, list };
  return lastCalibration;
}

async function runCompareCalculation() {
  const status = document.getElementById("compareStatus");
  if (!realCctRows || !realCctRows.length) {
    status.classList.add("error");
    status.textContent = "Сначала загрузите реальные данные во вкладке «Реальное ССТ» или нажмите «Загрузить данные стали (пример)».";
    return;
  }

  const realRates = realCctRows.map((r) => r.rate).filter((r) => r >= 0.05 && r <= 500);
  const ctxKey = getCctContextKey();
  let toCompute = realRates;
  if (lastCctResult && lastCctContext === ctxKey) {
    const have = new Set(lastCctResult.rows.map((r) => r.rate));
    toCompute = realRates.filter((r) => !have.has(r));
  }

  if (!toCompute.length) {
    renderCompareAll();
    return;
  }

  const btn = document.getElementById("btnRunCompareCalc");
  const spinner = document.getElementById("compareSpinner");
  btn.disabled = true;
  spinner.classList.remove("hidden");
  status.classList.remove("error");
  const t0 = performance.now();
  status.textContent = `Расчёт AusEvol для ${toCompute.length} скоростей охлаждения из реального ССТ...`;

  try {
    const res = await fetch("/api/cct", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        chem: getChemObj(),
        d_au: parseFloat(document.getElementById("inputDau").value) || 50,
        start_temp: parseFloat(document.getElementById("inputStartT").value) || 950,
        end_temp: parseFloat(document.getElementById("inputEndT").value) || 20,
        rates: toCompute,
      }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Ошибка расчёта ССТ");

    if (lastCctResult && lastCctContext === ctxKey) {
      lastCctResult.rows = [...lastCctResult.rows, ...data.rows].sort((a, b) => a.rate - b.rate);
    } else {
      lastCctResult = data;
      lastCctContext = ctxKey;
    }
    document.getElementById("cctRatesInput").value = lastCctResult.rows.map((r) => r.rate).join(", ");

    const sec = ((performance.now() - t0) / 1000).toFixed(1);
    status.textContent = `Сравнение готово (расчёт выполнен за ${sec} с).`;
    renderCompareAll();
  } catch (err) {
    status.classList.add("error");
    status.textContent = "Ошибка: " + err.message;
  } finally {
    btn.disabled = false;
    spinner.classList.add("hidden");
  }
}

function renderCompareAll() {
  const status = document.getElementById("compareStatus");
  const resultsBox = document.getElementById("compareResults");
  if (!realCctRows || !realCctRows.length || !lastCctResult || !lastCctResult.rows.length) {
    resultsBox.classList.add("hidden");
    return;
  }

  const matched = [];
  for (const r of realCctRows) {
    const c = lastCctResult.rows.find((x) => Math.abs(x.rate - r.rate) < 1e-4);
    if (c) matched.push({ rate: r.rate, calc: c, real: r });
  }
  if (!matched.length) {
    resultsBox.classList.add("hidden");
    status.textContent = "Нажмите «Рассчитать AusEvol по реальным скоростям», чтобы построить сравнение.";
    return;
  }

  const calSuite = computeCalibrationSuite(matched);
  const useCal = document.getElementById("chkApplyCalibration").checked;
  const applyCal = (id, val) => {
    if (val === null || val === undefined) return null;
    if (!useCal || !calSuite.map[id]) return val;
    const { a, b } = calSuite.map[id];
    return +(a * val + b).toFixed(2);
  };

  resultsBox.classList.remove("hidden");
  status.classList.remove("error");
  status.textContent = `Сопоставлено скоростей: ${matched.length} (${matched[0].rate} – ${matched[matched.length - 1].rate} °C/с)${useCal ? " • Применена линейная калибровка" : ""}.`;

  const xScaleType = document.getElementById("compareXScale").value;
  const startTemp = parseFloat(document.getElementById("realCctStartT").value) || lastCctResult.start_temp || 950;
  const endTemp = 20;
  const minLogT = 0.1;

  const timeOf = (T, rate) => (T !== null && T !== undefined ? Math.max(minLogT, (startTemp - T) / rate) : null);
  const finishTimes = matched
    .flatMap(({ rate, calc, real }) => [timeOf(applyCal("temp_f", calc.temp_f), rate), timeOf(real.t_f, rate)])
    .filter((x) => x !== null && x > 0);
  const maxFinishT = finishTimes.length ? Math.max(...finishTimes) : 100;
  const maxPlotT = xScaleType === "linear"
    ? maxFinishT * 1.12
    : Math.max(...matched.map((m) => (startTemp - endTemp) / m.rate));
  const maxY = Math.ceil(Math.max(startTemp, (lastCctResult.ae3 || 850) + 50) / 50) * 50;

  // 1. Overlay CCT: Temperature vs Time
  const timeDatasets = [];
  for (const { rate } of matched) {
    const dur = (startTemp - endTemp) / rate;
    const tEnd = Math.min(dur, maxPlotT);
    const pts = [];
    const nPts = 30;
    if (xScaleType === "logarithmic") {
      const logMin = Math.log10(minLogT);
      const logMax = Math.log10(Math.max(tEnd, minLogT * 2));
      for (let i = 0; i <= nPts; i++) {
        const t = Math.pow(10, logMin + ((logMax - logMin) * i) / nPts);
        const T = startTemp - rate * t;
        if (T >= endTemp - 1) pts.push({ x: t, y: Math.max(endTemp, T) });
      }
    } else {
      for (let i = 0; i <= nPts; i++) {
        const t = (tEnd * i) / nPts;
        const T = startTemp - rate * t;
        if (T >= endTemp - 1) pts.push({ x: t, y: Math.max(endTemp, T) });
      }
    }
    if (pts.length >= 2) {
      timeDatasets.push({
        label: `${rate} °C/с`,
        data: pts,
        borderColor: "rgba(148,163,184,0.35)",
        borderWidth: 1.2,
        pointRadius: 0,
        tension: 0.15,
      });
    }
  }

  const cmpLineSpecs = [
    { id: "temp_pf", calcKey: "temp_pf", realKey: "t_pf", name: "Тн_ф (Феррит)", color: "#eab308", style: "circle" },
    { id: "temp_pe", calcKey: "temp_pe", realKey: "t_pe", name: "Тн_пр (Перлит)", color: "#22c55e", style: "rect" },
    { id: "temp_b", calcKey: "temp_b", realKey: "t_b", name: "Тн_б (Бейнит)", color: "#2563eb", style: "rect" },
    { id: "temp_m", calcKey: "temp_m", realKey: "t_m", name: "Тн_м (Мартенсит)", color: "#9333ea", style: "triangle" },
    { id: "temp_f", calcKey: "temp_f", realKey: "t_f", name: "Тк (Конец превр.)", color: "#0f766e", style: "circle" },
  ];

  for (const sp of cmpLineSpecs) {
    const calcPts = matched
      .filter((m) => m.calc[sp.calcKey] !== null && m.calc[sp.calcKey] !== undefined)
      .sort((a, b) => b.rate - a.rate)
      .map((m) => {
        const y = applyCal(sp.id, m.calc[sp.calcKey]);
        return { x: timeOf(y, m.rate), y };
      });
    if (calcPts.length) {
      timeDatasets.push({
        label: `${sp.name} — AusEvol`,
        data: calcPts,
        borderColor: sp.color,
        backgroundColor: sp.color,
        borderWidth: 3.0,
        pointRadius: 3,
        tension: 0.2,
      });
    }
    const realPts = matched
      .filter((m) => m.real[sp.realKey] !== null && m.real[sp.realKey] !== undefined)
      .sort((a, b) => b.rate - a.rate)
      .map((m) => ({ x: timeOf(m.real[sp.realKey], m.rate), y: m.real[sp.realKey] }));
    if (realPts.length) {
      timeDatasets.push({
        label: `${sp.name} — Реал`,
        data: realPts,
        borderColor: sp.color,
        backgroundColor: "#ffffff",
        borderWidth: 2.0,
        borderDash: [5, 4],
        pointRadius: 6,
        pointBorderWidth: 2.5,
        pointStyle: sp.style,
        tension: 0.2,
      });
    }
  }

  if (cmpCctTimeChart) cmpCctTimeChart.destroy();
  cmpCctTimeChart = new Chart(document.getElementById("cmpCctTimeChart").getContext("2d"), {
    type: "line",
    data: { datasets: timeDatasets },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          position: "bottom",
          labels: { filter: (item) => !item.text.endsWith("°C/с"), font: { size: 11, weight: "600" } },
        },
      },
      scales: {
        x: {
          ...AXIS_STYLE,
          type: xScaleType,
          min: xScaleType === "logarithmic" ? minLogT : 0,
          max: xScaleType === "logarithmic" ? maxPlotT * 1.15 : Math.ceil(maxPlotT * 1.04),
          title: axisTitle(xScaleType === "logarithmic" ? "Время, с (log)" : "Время, с"),
        },
        y: { ...AXIS_STYLE, min: 0, max: maxY, title: axisTitle("Температура, °C") },
      },
    },
  });

  // 2. Overlay CCT: Temperature vs Cooling Rate
  const rateDatasets = [];
  for (const sp of cmpLineSpecs) {
    const calcPts = matched
      .filter((m) => m.calc[sp.calcKey] !== null && m.calc[sp.calcKey] !== undefined)
      .map((m) => ({ x: m.rate, y: applyCal(sp.id, m.calc[sp.calcKey]) }));
    if (calcPts.length) {
      rateDatasets.push({
        label: `${sp.name} — AusEvol`,
        data: calcPts,
        borderColor: sp.color,
        backgroundColor: sp.color,
        borderWidth: 3.0,
        pointRadius: 3,
        tension: 0.2,
      });
    }
    const realPts = matched
      .filter((m) => m.real[sp.realKey] !== null && m.real[sp.realKey] !== undefined)
      .map((m) => ({ x: m.rate, y: m.real[sp.realKey] }));
    if (realPts.length) {
      rateDatasets.push({
        label: `${sp.name} — Реал`,
        data: realPts,
        borderColor: sp.color,
        backgroundColor: "#ffffff",
        borderWidth: 2.0,
        borderDash: [5, 4],
        pointRadius: 6,
        pointBorderWidth: 2.5,
        pointStyle: sp.style,
        tension: 0.2,
      });
    }
  }

  const cmpRateOpts = (yTitle, y2Title) => ({
    responsive: true,
    maintainAspectRatio: false,
    interaction: { mode: "index", intersect: false },
    plugins: { legend: { position: "bottom", labels: { font: { size: 11, weight: "600" } } } },
    scales: {
      x: {
        ...AXIS_STYLE,
        type: xScaleType,
        min: xScaleType === "logarithmic" ? undefined : 0,
        title: axisTitle(xScaleType === "logarithmic" ? "Скорость охлаждения, °C/с (log)" : "Скорость охлаждения, °C/с"),
      },
      y: { ...AXIS_STYLE, position: "left", title: axisTitle(yTitle) },
      ...(y2Title ? { y2: { ...AXIS_STYLE, position: "right", grid: { drawOnChartArea: false }, title: axisTitle(y2Title) } } : {}),
    },
  });

  if (cmpCctRateChart) cmpCctRateChart.destroy();
  cmpCctRateChart = new Chart(document.getElementById("cmpCctRateChart").getContext("2d"), {
    type: "line",
    data: { datasets: rateDatasets },
    options: {
      ...cmpRateOpts("Температура превращения, °C", null),
      scales: {
        x: {
          ...AXIS_STYLE,
          type: xScaleType,
          min: xScaleType === "logarithmic" ? undefined : 0,
          title: axisTitle(xScaleType === "logarithmic" ? "Скорость охлаждения, °C/с (log)" : "Скорость охлаждения, °C/с"),
        },
        y: { ...AXIS_STYLE, min: 0, max: maxY, title: axisTitle("Температура превращения, °C") },
      },
    },
  });

  // 3. Phase fractions comparison
  const phaseMode = document.getElementById("cmpPhaseSelect").value;
  const phaseSeries = phaseMode === "main"
    ? [
        { id: "pf", label: "ПФ", color: "#eab308", getC: (c) => c.pf, getR: (r) => r.pf },
        { id: "pe", label: "П", color: "#22c55e", getC: (c) => c.pe, getR: (r) => r.pe },
        { id: "b_sum", label: "Б (ГБ+БР)", color: "#2563eb", getC: (c) => (c.gb || 0) + (c.ub || 0), getR: (r) => (r.gb || 0) + (r.ub || 0) },
        { id: "m", label: "М", color: "#dc2626", getC: (c) => c.m, getR: (r) => r.m },
      ]
    : [{
        id: phaseMode,
        label: phaseMode.toUpperCase(),
        color: "#2563eb",
        getC: (c) => c[phaseMode],
        getR: (r) => r[phaseMode],
      }];

  const phaseDatasets = [];
  for (const ps of phaseSeries) {
    phaseDatasets.push({
      label: `${ps.label} — AusEvol`,
      data: matched.map((m) => ({ x: m.rate, y: Math.max(0, Math.min(100, applyCal(ps.id, ps.getC(m.calc)) ?? 0)) })),
      borderColor: ps.color,
      backgroundColor: ps.color,
      borderWidth: 3.0,
      pointRadius: 3,
      tension: 0.2,
    });
    phaseDatasets.push({
      label: `${ps.label} — Реал`,
      data: matched.filter((m) => ps.getR(m.real) !== null).map((m) => ({ x: m.rate, y: ps.getR(m.real) })),
      borderColor: ps.color,
      backgroundColor: "#ffffff",
      borderWidth: 2.0,
      borderDash: [5, 4],
      pointRadius: 5.5,
      pointBorderWidth: 2.5,
      tension: 0.2,
    });
  }
  if (cmpPhasesChart) cmpPhasesChart.destroy();
  cmpPhasesChart = new Chart(document.getElementById("cmpPhasesChart").getContext("2d"), {
    type: "line",
    data: { datasets: phaseDatasets },
    options: cmpRateOpts("Доля фазы, %", null),
  });

  // 4. Strength comparison (YS, TS)
  if (cmpStrengthChart) cmpStrengthChart.destroy();
  cmpStrengthChart = new Chart(document.getElementById("cmpStrengthChart").getContext("2d"), {
    type: "line",
    data: {
      datasets: [
        { label: "σ_B — AusEvol", data: matched.map((m) => ({ x: m.rate, y: applyCal("tensile_stress", m.calc.tensile_stress) })), borderColor: "#dc2626", backgroundColor: "#dc2626", borderWidth: 3.0, pointRadius: 3, tension: 0.2 },
        { label: "σ_B — Реал", data: matched.filter((m) => m.real.ts !== null).map((m) => ({ x: m.rate, y: m.real.ts })), borderColor: "#dc2626", backgroundColor: "#fff", borderWidth: 2.0, borderDash: [5, 4], pointRadius: 5.5, pointBorderWidth: 2.5, tension: 0.2 },
        { label: "σ_0.2 — AusEvol", data: matched.map((m) => ({ x: m.rate, y: applyCal("yield_stress", m.calc.yield_stress) })), borderColor: "#2563eb", backgroundColor: "#2563eb", borderWidth: 3.0, pointRadius: 3, tension: 0.2 },
        { label: "σ_0.2 — Реал", data: matched.filter((m) => m.real.ys !== null).map((m) => ({ x: m.rate, y: m.real.ys })), borderColor: "#2563eb", backgroundColor: "#fff", borderWidth: 2.0, borderDash: [5, 4], pointRadius: 5.5, pointBorderWidth: 2.5, tension: 0.2 },
      ],
    },
    options: cmpRateOpts("Напряжение, МПа", null),
  });

  // 5. Hardness (HV) & KCV (+20, -20) comparison
  if (cmpHardnessKcvChart) cmpHardnessKcvChart.destroy();
  cmpHardnessKcvChart = new Chart(document.getElementById("cmpHardnessKcvChart").getContext("2d"), {
    type: "line",
    data: {
      datasets: [
        { label: "HV — AusEvol", data: matched.map((m) => ({ x: m.rate, y: applyCal("hv", m.calc.hv) })), borderColor: "#2563eb", backgroundColor: "#2563eb", borderWidth: 3.0, pointRadius: 3, tension: 0.2, yAxisID: "y" },
        { label: "HV — Реал", data: matched.filter((m) => m.real.hv !== null).map((m) => ({ x: m.rate, y: m.real.hv })), borderColor: "#2563eb", backgroundColor: "#fff", borderWidth: 2.0, borderDash: [5, 4], pointRadius: 5.5, pointBorderWidth: 2.5, tension: 0.2, yAxisID: "y" },
        { label: "KCV+20 — AusEvol", data: matched.map((m) => ({ x: m.rate, y: applyCal("kcv20", m.calc.kcv20) })), borderColor: "#16a34a", backgroundColor: "#16a34a", borderWidth: 2.6, pointRadius: 3, tension: 0.2, yAxisID: "y2" },
        { label: "KCV+20 — Реал", data: matched.filter((m) => m.real.kcv20 !== null).map((m) => ({ x: m.rate, y: m.real.kcv20 })), borderColor: "#16a34a", backgroundColor: "#fff", borderWidth: 2.0, borderDash: [5, 4], pointRadius: 5, pointBorderWidth: 2, tension: 0.2, yAxisID: "y2" },
        { label: "KCV-20 — AusEvol", data: matched.map((m) => ({ x: m.rate, y: applyCal("kcv_20", m.calc.kcv_20) })), borderColor: "#9333ea", backgroundColor: "#9333ea", borderWidth: 2.6, pointRadius: 3, tension: 0.2, yAxisID: "y2" },
        { label: "KCV-20 — Реал", data: matched.filter((m) => m.real.kcv_20 !== null).map((m) => ({ x: m.rate, y: m.real.kcv_20 })), borderColor: "#9333ea", backgroundColor: "#fff", borderWidth: 2.0, borderDash: [5, 4], pointRadius: 5, pointBorderWidth: 2, tension: 0.2, yAxisID: "y2" },
      ],
    },
    options: cmpRateOpts("Твёрдость HV", "Ударная вязкость KCV, Дж/см²"),
  });

  // 6. Metrics & Calibration table
  document.querySelector("#cmpMetricsTable tbody").innerHTML = calSuite.list
    .map((m) => {
      const sign = m.b >= 0 ? "+" : "−";
      const biasSign = m.bias >= 0 ? "+" : "";
      return `<tr>
        <td><b>${m.label}</b></td>
        <td>${m.n}</td>
        <td>${biasSign}${m.bias.toFixed(1)}</td>
        <td>${m.mae.toFixed(1)}</td>
        <td>${m.rmse.toFixed(1)}</td>
        <td><code>${m.a.toFixed(3)}·y ${sign} ${Math.abs(m.b).toFixed(1)}</code></td>
        <td><b>${m.maeAfter.toFixed(1)}</b></td>
      </tr>`;
    }).join("");

  // 7. Per-rate detail table (Calc / Real)
  const pair = (cVal, rVal) => {
    const cs = cVal === null || cVal === undefined ? "—" : cVal;
    const rs = rVal === null || rVal === undefined ? "—" : rVal;
    return `${cs} / <b>${rs}</b>`;
  };
  document.querySelector("#cmpDetailTable tbody").innerHTML = matched
    .map(({ rate, calc, real }) => `<tr>
      <td><b>${rate}</b></td>
      <td>${pair(applyCal("temp_pf", calc.temp_pf), real.t_pf)}</td>
      <td>${pair(applyCal("temp_pe", calc.temp_pe), real.t_pe)}</td>
      <td>${pair(applyCal("temp_b", calc.temp_b), real.t_b)}</td>
      <td>${pair(applyCal("temp_m", calc.temp_m), real.t_m)}</td>
      <td>${pair(applyCal("temp_f", calc.temp_f), real.t_f)}</td>
      <td>${pair(calc.pf, real.pf)}</td>
      <td>${pair(+((calc.gb || 0) + (calc.ub || 0)).toFixed(1), +((real.gb || 0) + (real.ub || 0)).toFixed(1))}</td>
      <td>${pair(calc.m, real.m)}</td>
      <td>${pair(applyCal("yield_stress", calc.yield_stress), real.ys)}</td>
      <td>${pair(applyCal("tensile_stress", calc.tensile_stress), real.ts)}</td>
      <td>${pair(applyCal("hv", calc.hv), real.hv)}</td>
      <td>${pair(applyCal("kcv20", calc.kcv20), real.kcv20)}</td>
      <td>${pair(applyCal("kcv_20", calc.kcv_20), real.kcv_20)}</td>
    </tr>`).join("");
}

const USER_PRESETS_KEY = "ausevol_user_presets";
let serverPresets = [];
let userPresets = [];

function loadUserPresets() {
  try {
    const raw = localStorage.getItem(USER_PRESETS_KEY);
    userPresets = raw ? JSON.parse(raw) : [];
    if (!Array.isArray(userPresets)) userPresets = [];
  } catch {
    userPresets = [];
  }
}

function saveUserPresetsToStorage() {
  localStorage.setItem(USER_PRESETS_KEY, JSON.stringify(userPresets));
}

function renderPresetOptions(selectedId = "") {
  const sel = document.getElementById("presetSelect");
  sel.innerHTML = '<option value="">— Загрузить пресет стали —</option>';

  if (userPresets.length) {
    const grpUser = document.createElement("optgroup");
    grpUser.label = "Мои пресеты";
    for (const p of userPresets) {
      const opt = document.createElement("option");
      opt.value = p.id;
      opt.textContent = p.name;
      grpUser.appendChild(opt);
    }
    sel.appendChild(grpUser);
  }

  if (serverPresets.length) {
    const grpStd = document.createElement("optgroup");
    grpStd.label = "Стандартные пресеты";
    for (const p of serverPresets) {
      const opt = document.createElement("option");
      opt.value = p.id;
      opt.textContent = p.name;
      grpStd.appendChild(opt);
    }
    sel.appendChild(grpStd);
  }

  presetsList = [...userPresets, ...serverPresets];
  if (selectedId) sel.value = selectedId;
  const active = presetsList.find((x) => x.id === sel.value);
  document.getElementById("btnDeletePreset").classList.toggle("hidden", !(active && active.isUser));
}

function parseJmpCsvText(text) {
  const lines = text.split(/\r?\n/).map((l) => l.trim()).filter(Boolean);
  if (lines.length < 2) throw new Error("Файл слишком короткий");
  const sep = lines[0].includes(";") ? ";" : lines[0].includes("\t") ? "\t" : ",";
  const split = (l) => l.split(sep).map((c) => c.trim());
  const headers = split(lines[0]).map((h) => h.toLowerCase());

  const findCol = (patterns) => headers.findIndex((h) => patterns.some((p) => p.test(h)));
  const colRate = findCol([/rate/, /^v\b/, /скорост/, /cool/]);
  if (colRate === -1) throw new Error("Не найден столбец скорости охлаждения (Rate / Cooling rate / v)");

  const colPf = findCol([/ferrite/, /феррит/, /^pf/]);
  const colPe = findCol([/pearlite/, /перлит/, /^pe/]);
  const colB = findCol([/bainite/, /бейнит/, /^b\(/, /^b$/]);
  const colMs = findCol([/martensite\s*start/, /^ms\b/, /мартенсит.*старт/]);
  const colM50 = findCol([/50%/, /m50/]);
  const colM90 = findCol([/90%/, /m90/]);
  const colHv = findCol([/hardness/, /\bhv\b/, /тверд/]);

  const numOrNull = (s) => {
    if (s === undefined || s === null || s === "" || s === "-" || s === "—") return null;
    const v = parseFloat(String(s).replace(",", "."));
    return isNaN(v) ? null : v;
  };

  const out = [];
  for (let i = 1; i < lines.length; i++) {
    const cells = split(lines[i]);
    const rate = numOrNull(cells[colRate]);
    if (rate === null || rate <= 0) continue;
    out.push({
      rate,
      temp_pf: colPf >= 0 ? numOrNull(cells[colPf]) : null,
      temp_pe: colPe >= 0 ? numOrNull(cells[colPe]) : null,
      temp_b: colB >= 0 ? numOrNull(cells[colB]) : null,
      ms: colMs >= 0 ? numOrNull(cells[colMs]) : null,
      ms50: colM50 >= 0 ? numOrNull(cells[colM50]) : null,
      ms90: colM90 >= 0 ? numOrNull(cells[colM90]) : null,
      hv: colHv >= 0 ? numOrNull(cells[colHv]) : null,
    });
  }
  if (!out.length) throw new Error("Не удалось прочитать строки со скоростями охлаждения");
  out.sort((a, b) => a.rate - b.rate);
  return out;
}

function renderJmpInputTable() {
  const tbody = document.querySelector("#jmpInputTable tbody");
  const fields = ["rate", "temp_pf", "temp_pe", "temp_b", "ms", "ms50", "ms90", "hv"];
  tbody.innerHTML = jmpRows.map((r, idx) => `<tr>
    ${fields.map((f) => `<td><input type="number" step="any" class="sched-input" style="width:68px;" data-jmp-idx="${idx}" data-jmp-field="${f}" value="${r[f] ?? ""}" /></td>`).join("")}
    <td class="no-print"><button class="btn-icon" data-jmp-del="${idx}" title="Удалить строку">×</button></td>
  </tr>`).join("");
}

async function runJmpCompare() {
  const status = document.getElementById("jmpStatus");
  if (!jmpRows.length) {
    status.classList.add("error");
    status.textContent = "Добавьте или загрузите данные JMatPro перед сравнением.";
    return;
  }

  const validRates = [...new Set(jmpRows.map((r) => r.rate).filter((r) => r >= 0.05 && r <= 500))].sort((a, b) => a - b);
  if (!validRates.length) {
    status.classList.add("error");
    status.textContent = "Для расчёта Antigravity нужна хотя бы одна скорость от 0.05 до 500 °C/с.";
    return;
  }

  const ctxKey = getCctContextKey();
  let toCompute = validRates;
  if (lastCctResult && lastCctContext === ctxKey) {
    const have = new Set(lastCctResult.rows.map((r) => r.rate));
    toCompute = validRates.filter((r) => !have.has(r));
  }

  if (toCompute.length) {
    const btn = document.getElementById("btnRunJmpCompare");
    const spinner = document.getElementById("jmpSpinner");
    btn.disabled = true;
    spinner.classList.remove("hidden");
    status.classList.remove("error");
    const t0 = performance.now();
    status.textContent = `Расчёт Antigravity (AusEvol) для ${toCompute.length} скоростей JMatPro...`;
    try {
      const res = await fetch("/api/cct", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          chem: getChemObj(),
          d_au: parseFloat(document.getElementById("inputDau").value) || 50,
          start_temp: parseFloat(document.getElementById("inputStartT").value) || 950,
          end_temp: parseFloat(document.getElementById("inputEndT").value) || 20,
          rates: toCompute,
        }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Ошибка расчёта");
      if (lastCctResult && lastCctContext === ctxKey) {
        lastCctResult.rows = [...lastCctResult.rows, ...data.rows].sort((a, b) => a.rate - b.rate);
      } else {
        lastCctResult = data;
        lastCctContext = ctxKey;
      }
      document.getElementById("cctRatesInput").value = lastCctResult.rows.map((r) => r.rate).join(", ");
      const sec = ((performance.now() - t0) / 1000).toFixed(1);
      status.textContent = `Сравнение с JMatPro готово (расчёт за ${sec} с).`;
    } catch (err) {
      status.classList.add("error");
      status.textContent = "Ошибка: " + err.message;
      btn.disabled = false;
      spinner.classList.add("hidden");
      return;
    } finally {
      btn.disabled = false;
      spinner.classList.add("hidden");
    }
  }
  renderJmpCompareCharts();
}

function renderJmpCompareCharts() {
  const resultsBox = document.getElementById("jmpResults");
  if (!jmpRows.length || !lastCctResult || !lastCctResult.rows.length) {
    resultsBox.classList.add("hidden");
    return;
  }
  resultsBox.classList.remove("hidden");

  const xScaleType = document.getElementById("jmpXScale").value;
  const agStartT = lastCctResult.start_temp || 950;
  const jmpStartT = parseFloat(document.getElementById("jmpStartT").value) || agStartT;
  const jmpAe3 = parseFloat(document.getElementById("jmpAe3").value);
  const jmpAe1 = parseFloat(document.getElementById("jmpAe1").value);
  const agRows = lastCctResult.rows;
  const jSorted = [...jmpRows].sort((a, b) => a.rate - b.rate);
  const minLogT = 0.1;

  const lineSpecs = [
    { agKey: "temp_pf", jKey: "temp_pf", name: "Ferrite (1%)", color: "#eab308", style: "circle" },
    { agKey: "temp_pe", jKey: "temp_pe", name: "Pearlite (1%)", color: "#22c55e", style: "rect" },
    { agKey: "temp_b", jKey: "temp_b", name: "Bainite (1%)", color: "#2563eb", style: "rect" },
    { agKey: null, jKey: "ms", agConst: lastCctResult.ms, name: "Ms (Мартенсит старт)", color: "#9333ea", style: "triangle" },
  ];

  // 1. T vs Time
  const timeDatasets = [];
  const maxPlotT = Math.max(
    ...agRows.map((r) => r.dur || 100),
    ...jSorted.map((r) => (jmpStartT - 20) / r.rate)
  );
  const refX0 = xScaleType === "logarithmic" ? minLogT : 0;
  const refX1 = xScaleType === "logarithmic" ? maxPlotT * 1.1 : maxPlotT * 1.04;

  timeDatasets.push(
    { label: `Ae3 Antigravity = ${lastCctResult.ae3}°C`, data: [{ x: refX0, y: lastCctResult.ae3 }, { x: refX1, y: lastCctResult.ae3 }], borderColor: "#1e293b", borderWidth: 1.8, pointRadius: 0 },
    { label: `Ae1 Antigravity = ${lastCctResult.ae1}°C`, data: [{ x: refX0, y: lastCctResult.ae1 }, { x: refX1, y: lastCctResult.ae1 }], borderColor: "#64748b", borderWidth: 1.5, pointRadius: 0 }
  );
  if (!isNaN(jmpAe3)) {
    timeDatasets.push({ label: `A3 JMatPro = ${jmpAe3}°C`, data: [{ x: refX0, y: jmpAe3 }, { x: refX1, y: jmpAe3 }], borderColor: "#dc2626", borderDash: [6, 4], borderWidth: 1.8, pointRadius: 0 });
  }
  if (!isNaN(jmpAe1)) {
    timeDatasets.push({ label: `A1 JMatPro = ${jmpAe1}°C`, data: [{ x: refX0, y: jmpAe1 }, { x: refX1, y: jmpAe1 }], borderColor: "#ea580c", borderDash: [4, 4], borderWidth: 1.5, pointRadius: 0 });
  }

  for (const sp of lineSpecs) {
    if (sp.agKey) {
      const agPts = agRows
        .filter((r) => r[sp.agKey] !== null)
        .sort((a, b) => b.rate - a.rate)
        .map((r) => ({ x: Math.max(minLogT, (agStartT - r[sp.agKey]) / r.rate), y: r[sp.agKey] }));
      if (agPts.length) {
        timeDatasets.push({ label: `${sp.name} — Antigravity`, data: agPts, borderColor: sp.color, backgroundColor: sp.color, borderWidth: 3.0, pointRadius: 3.5, tension: 0.2 });
      }
    } else if (sp.agConst !== undefined) {
      const mRates = agRows.filter((r) => r.m > 0.1 || r.temp_m !== null || r.au > 0.5);
      const agPts = (mRates.length ? mRates : agRows)
        .sort((a, b) => b.rate - a.rate)
        .map((r) => ({ x: Math.max(minLogT, (agStartT - sp.agConst) / r.rate), y: sp.agConst }));
      if (agPts.length) {
        timeDatasets.push({ label: `${sp.name} — Antigravity`, data: agPts, borderColor: sp.color, backgroundColor: sp.color, borderWidth: 2.8, pointRadius: 3 });
      }
    }
    const jPts = jSorted
      .filter((r) => r[sp.jKey] !== null)
      .sort((a, b) => b.rate - a.rate)
      .map((r) => ({ x: Math.max(minLogT, (jmpStartT - r[sp.jKey]) / r.rate), y: r[sp.jKey] }));
    if (jPts.length) {
      timeDatasets.push({ label: `${sp.name} — JMatPro`, data: jPts, borderColor: sp.color, backgroundColor: "#ffffff", borderWidth: 2.2, borderDash: [5, 4], pointRadius: 5.5, pointBorderWidth: 2.4, pointStyle: sp.style, tension: 0.2 });
    }
  }

  const maxY = Math.ceil(Math.max(agStartT, jmpStartT, (lastCctResult.ae3 || 850) + 50) / 50) * 50;
  if (jmpCctTimeChart) jmpCctTimeChart.destroy();
  jmpCctTimeChart = new Chart(document.getElementById("jmpCctTimeChart").getContext("2d"), {
    type: "line",
    data: { datasets: timeDatasets },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: { legend: { position: "bottom", labels: { font: { size: 11, weight: "600" } } } },
      scales: {
        x: { ...AXIS_STYLE, type: xScaleType, min: xScaleType === "logarithmic" ? minLogT : 0, title: axisTitle(xScaleType === "logarithmic" ? "Время, с (log)" : "Время, с") },
        y: { ...AXIS_STYLE, min: 0, max: maxY, title: axisTitle("Температура, °C") },
      },
    },
  });

  // 2. T vs Cooling Rate
  const minRate = Math.min(...agRows.map((r) => r.rate), ...jSorted.map((r) => r.rate));
  const maxRate = Math.max(...agRows.map((r) => r.rate), ...jSorted.map((r) => r.rate));
  const rateDatasets = [
    { label: `Ae3 Antigravity = ${lastCctResult.ae3}°C`, data: [{ x: xScaleType === "logarithmic" ? minRate : 0, y: lastCctResult.ae3 }, { x: maxRate, y: lastCctResult.ae3 }], borderColor: "#1e293b", borderWidth: 1.8, pointRadius: 0 },
    { label: `Ae1 Antigravity = ${lastCctResult.ae1}°C`, data: [{ x: xScaleType === "logarithmic" ? minRate : 0, y: lastCctResult.ae1 }, { x: maxRate, y: lastCctResult.ae1 }], borderColor: "#64748b", borderWidth: 1.5, pointRadius: 0 },
  ];
  if (!isNaN(jmpAe3)) {
    rateDatasets.push({ label: `A3 JMatPro = ${jmpAe3}°C`, data: [{ x: xScaleType === "logarithmic" ? minRate : 0, y: jmpAe3 }, { x: maxRate, y: jmpAe3 }], borderColor: "#dc2626", borderDash: [6, 4], borderWidth: 1.8, pointRadius: 0 });
  }
  if (!isNaN(jmpAe1)) {
    rateDatasets.push({ label: `A1 JMatPro = ${jmpAe1}°C`, data: [{ x: xScaleType === "logarithmic" ? minRate : 0, y: jmpAe1 }, { x: maxRate, y: jmpAe1 }], borderColor: "#ea580c", borderDash: [4, 4], borderWidth: 1.5, pointRadius: 0 });
  }
  for (const sp of lineSpecs) {
    if (sp.agKey) {
      const agPts = agRows.filter((r) => r[sp.agKey] !== null).map((r) => ({ x: r.rate, y: r[sp.agKey] }));
      if (agPts.length) rateDatasets.push({ label: `${sp.name} — Antigravity`, data: agPts, borderColor: sp.color, backgroundColor: sp.color, borderWidth: 3.0, pointRadius: 3.5, tension: 0.2 });
    } else if (sp.agConst !== undefined) {
      const mRates = agRows.filter((r) => r.m > 0.1 || r.temp_m !== null || r.au > 0.5);
      const agPts = (mRates.length ? mRates : agRows).map((r) => ({ x: r.rate, y: sp.agConst }));
      if (agPts.length) rateDatasets.push({ label: `${sp.name} — Antigravity`, data: agPts, borderColor: sp.color, backgroundColor: sp.color, borderWidth: 2.8, pointRadius: 3 });
    }
    const jPts = jSorted.filter((r) => r[sp.jKey] !== null).map((r) => ({ x: r.rate, y: r[sp.jKey] }));
    if (jPts.length) rateDatasets.push({ label: `${sp.name} — JMatPro`, data: jPts, borderColor: sp.color, backgroundColor: "#ffffff", borderWidth: 2.2, borderDash: [5, 4], pointRadius: 5.5, pointBorderWidth: 2.4, pointStyle: sp.style, tension: 0.2 });
  }

  if (jmpCctRateChart) jmpCctRateChart.destroy();
  jmpCctRateChart = new Chart(document.getElementById("jmpCctRateChart").getContext("2d"), {
    type: "line",
    data: { datasets: rateDatasets },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: { legend: { position: "bottom", labels: { font: { size: 11, weight: "600" } } } },
      scales: {
        x: { ...AXIS_STYLE, type: xScaleType, min: xScaleType === "logarithmic" ? undefined : 0, title: axisTitle(xScaleType === "logarithmic" ? "Скорость охлаждения, °C/с (log)" : "Скорость охлаждения, °C/с") },
        y: { ...AXIS_STYLE, min: 0, max: maxY, title: axisTitle("Температура превращения, °C") },
      },
    },
  });

  // 3. HV Comparison
  if (jmpHvChart) jmpHvChart.destroy();
  jmpHvChart = new Chart(document.getElementById("jmpHvChart").getContext("2d"), {
    type: "line",
    data: {
      datasets: [
        { label: "HV — Antigravity (AusEvol)", data: agRows.map((r) => ({ x: r.rate, y: r.hv })), borderColor: "#2563eb", backgroundColor: "#2563eb", borderWidth: 3.0, pointRadius: 4, tension: 0.2 },
        { label: "HV — JMatPro", data: jSorted.filter((r) => r.hv !== null).map((r) => ({ x: r.rate, y: r.hv })), borderColor: "#dc2626", backgroundColor: "#ffffff", borderWidth: 2.2, borderDash: [5, 4], pointRadius: 6, pointBorderWidth: 2.5, tension: 0.2 },
      ],
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: { legend: { position: "bottom", labels: { font: { size: 12, weight: "600" } } } },
      scales: {
        x: { ...AXIS_STYLE, type: xScaleType, min: xScaleType === "logarithmic" ? undefined : 0, title: axisTitle(xScaleType === "logarithmic" ? "Скорость охлаждения, °C/с (log)" : "Скорость охлаждения, °C/с") },
        y: { ...AXIS_STYLE, title: axisTitle("Твёрдость по Виккерсу, HV") },
      },
    },
  });

  // 4. Metrics & Detail Table
  const matched = [];
  for (const jr of jSorted) {
    const ar = agRows.find((x) => Math.abs(x.rate - jr.rate) < 1e-4);
    if (ar) matched.push({ rate: jr.rate, ag: ar, jmp: jr });
  }

  const metricSpecs = [
    { label: "Ferrite (1%), °C", getA: (a) => a.temp_pf, getJ: (j) => j.temp_pf },
    { label: "Pearlite (1%), °C", getA: (a) => a.temp_pe, getJ: (j) => j.temp_pe },
    { label: "Bainite (1%), °C", getA: (a) => a.temp_b, getJ: (j) => j.temp_b },
    { label: "Ms (Мартенсит старт), °C", getA: () => lastCctResult.ms, getJ: (j) => j.ms },
    { label: "Твёрдость HV", getA: (a) => a.hv, getJ: (j) => j.hv },
  ];
  document.querySelector("#jmpMetricsTable tbody").innerHTML = metricSpecs.map((ms) => {
    const pairs = [];
    for (const m of matched) {
      const av = ms.getA(m.ag);
      const jv = ms.getJ(m.jmp);
      if (av !== null && av !== undefined && jv !== null && jv !== undefined) pairs.push([av, jv]);
    }
    const fit = fitLinearCalibration(pairs);
    if (!fit) return `<tr><td><b>${ms.label}</b></td><td>0</td><td>—</td><td>—</td><td>—</td></tr>`;
    const sign = fit.bias >= 0 ? "+" : "";
    return `<tr><td><b>${ms.label}</b></td><td>${fit.n}</td><td>${sign}${fit.bias.toFixed(1)}</td><td>${fit.mae.toFixed(1)}</td><td>${fit.rmse.toFixed(1)}</td></tr>`;
  }).join("");

  const pair = (aVal, jVal) => `${aVal ?? "—"} / <b>${jVal ?? "—"}</b>`;
  document.querySelector("#jmpDetailTable tbody").innerHTML = matched.map(({ rate, ag, jmp }) => `<tr>
    <td><b>${rate}</b></td>
    <td>${pair(ag.temp_pf, jmp.temp_pf)}</td>
    <td>${pair(ag.temp_pe, jmp.temp_pe)}</td>
    <td>${pair(ag.temp_b, jmp.temp_b)}</td>
    <td>${pair(jmp.ms !== null ? lastCctResult.ms : null, jmp.ms)}</td>
    <td>${pair(ag.hv, jmp.hv)}</td>
  </tr>`).join("");
}

async function loadPresets() {
  loadUserPresets();
  const res = await fetch("/api/presets");
  serverPresets = await res.json();
  renderPresetOptions();

  const sel = document.getElementById("presetSelect");
  sel.addEventListener("change", () => {
    const p = presetsList.find((x) => x.id === sel.value);
    document.getElementById("btnDeletePreset").classList.toggle("hidden", !(p && p.isUser));
    if (!p) return;
    setChemObj(p.chem);
    if (p.d_au !== undefined) document.getElementById("inputDau").value = p.d_au;
    if (p.cooling_rate !== undefined) document.getElementById("inputCR").value = p.cooling_rate;
    if (p.start_temp !== undefined) document.getElementById("inputStartT").value = p.start_temp;
    if (p.end_temp !== undefined) document.getElementById("inputEndT").value = p.end_temp;
    switchMode("cooling_rate");
    renderSchedulePreview();
  });

  document.getElementById("btnSavePreset").addEventListener("click", () => {
    const curSel = presetsList.find((x) => x.id === sel.value);
    const defaultName = curSel && curSel.isUser ? curSel.name : "Моя сталь";
    const name = prompt("Название пресета (сохранится в браузере):", defaultName);
    if (!name || !name.trim()) return;
    const cleanName = name.trim();
    const existingIdx = userPresets.findIndex((p) => p.name === cleanName);
    const presetObj = {
      id: existingIdx >= 0 ? userPresets[existingIdx].id : `user_${Date.now()}`,
      isUser: true,
      name: cleanName,
      chem: getChemObj(),
      d_au: parseFloat(document.getElementById("inputDau").value) || 50,
      cooling_rate: parseFloat(document.getElementById("inputCR").value) || 5,
      start_temp: parseFloat(document.getElementById("inputStartT").value) || 950,
      end_temp: parseFloat(document.getElementById("inputEndT").value) || 20,
    };
    if (existingIdx >= 0) userPresets[existingIdx] = presetObj;
    else userPresets.unshift(presetObj);
    saveUserPresetsToStorage();
    renderPresetOptions(presetObj.id);
  });

  document.getElementById("btnDeletePreset").addEventListener("click", () => {
    const cur = presetsList.find((x) => x.id === sel.value);
    if (!cur || !cur.isUser) return;
    userPresets = userPresets.filter((p) => p.id !== cur.id);
    saveUserPresetsToStorage();
    renderPresetOptions("");
  });
}

function switchMode(mode) {
  currentMode = mode;
  document.querySelectorAll(".mode-btn").forEach((b) => b.classList.toggle("active", b.dataset.mode === mode));
  document.getElementById("modeCoolingRate").classList.toggle("hidden", mode !== "cooling_rate");
  document.getElementById("modeSchedule").classList.toggle("hidden", mode !== "schedule");
  renderSchedulePreview();
}

document.addEventListener("DOMContentLoaded", () => {
  initChemGrid();
  updateCritTemps();
  renderScheduleTable();
  renderSchedulePreview();
  loadPresets();

  document.querySelectorAll(".mode-btn").forEach((btn) => {
    btn.addEventListener("click", () => switchMode(btn.dataset.mode));
  });

  ["inputStartT", "inputEndT", "inputCR"].forEach((id) => {
    document.getElementById(id).addEventListener("input", renderSchedulePreview);
  });

  document.getElementById("btnAddPoint").addEventListener("click", () => {
    const last = schedulePoints[schedulePoints.length - 1] || { time: 0, temp: 20 };
    schedulePoints.push({ time: last.time + 20, temp: Math.max(20, last.temp - 50) });
    renderScheduleTable();
    renderSchedulePreview();
  });

  document.getElementById("btnLoadTxt").addEventListener("click", () => document.getElementById("fileTxtInput").click());
  document.getElementById("fileTxtInput").addEventListener("change", async (e) => {
    const f = e.target.files[0];
    if (!f) return;
    const text = await f.text();
    const pts = [];
    for (const line of text.split(/\r?\n/)) {
      const parts = line.trim().split(/[\s,;]+/).map(Number);
      if (parts.length >= 2 && !isNaN(parts[0]) && !isNaN(parts[1])) {
        pts.push({ time: parts[0], temp: parts[1] });
      }
    }
    if (pts.length >= 2) {
      schedulePoints = pts;
      renderScheduleTable();
      renderSchedulePreview();
    }
  });

  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      const target = btn.dataset.tab;
      document.querySelectorAll(".tab-pane").forEach((p) => p.classList.add("hidden"));
      document.getElementById(target).classList.remove("hidden");
      if (target === "tabCct" || target === "tabRealCct" || target === "tabCompare" || target === "tabJmatPro") {
        document.getElementById("emptyState").classList.add("hidden");
        document.getElementById("resultsContent").classList.add("hidden");
        if (target === "tabCompare") renderCompareAll();
        if (target === "tabJmatPro") renderJmpCompareCharts();
      } else {
        document.getElementById("emptyState").classList.toggle("hidden", !!lastResult);
        document.getElementById("resultsContent").classList.toggle("hidden", !lastResult);
      }
    });
  });

  document.getElementById("kinXAxis").addEventListener("change", renderKineticsChart);
  document.getElementById("kinY2Axis").addEventListener("change", renderKineticsChart);
  document.getElementById("btnApplySteps").addEventListener("click", applyStepFilter);
  document.getElementById("btnAllSteps").addEventListener("click", () => {
    if (lastResult) renderHistoryTable(lastResult.history);
  });
  document.getElementById("btnRunCct").addEventListener("click", runCct);
  document.getElementById("btnAddCctRate").addEventListener("click", addCustomCctRates);
  document.getElementById("cctAddRateInput").addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
      e.preventDefault();
      addCustomCctRates();
    }
  });
  document.querySelector("#cctTable tbody").addEventListener("click", (e) => {
    const btn = e.target.closest("[data-remove-rate]");
    if (btn) removeCctRate(Number(btn.dataset.removeRate));
  });
  document.getElementById("cctXScale").addEventListener("change", renderCctCharts);
  document.getElementById("btnLoadRealCct").addEventListener("click", () => document.getElementById("fileRealCctInput").click());
  document.getElementById("fileRealCctInput").addEventListener("change", async (e) => {
    const f = e.target.files[0];
    if (!f) return;
    loadRealCctFromText(await f.text(), f.name);
    e.target.value = "";
  });
  document.getElementById("btnLoadSampleRealCct").addEventListener("click", () => {
    loadRealCctFromText(SAMPLE_REAL_CCT_TEXT, "данные стали");
  });
  document.getElementById("btnResetRealCctPoints").addEventListener("click", resetRealCctPoints);
  document.querySelector("#realCctTable tbody").addEventListener("click", (e) => {
    const rowBtn = e.target.closest("[data-remove-real-rate]");
    if (rowBtn) {
      removeRealCctRow(Number(rowBtn.dataset.removeRealRate));
      return;
    }
    const cell = e.target.closest("[data-field]");
    if (cell) {
      removeRealCctPoint(Number(cell.dataset.rate), cell.dataset.field, cell.dataset.field);
    }
  });
  document.getElementById("realCctXScale").addEventListener("change", renderRealCctCharts);
  document.getElementById("realCctStartT").addEventListener("change", () => {
    renderRealCctCharts();
    renderRealCctTable();
    renderCompareAll();
  });
  document.getElementById("btnRunCompareCalc").addEventListener("click", runCompareCalculation);
  document.getElementById("btnCompareLoadSample").addEventListener("click", () => {
    loadRealCctFromText(SAMPLE_REAL_CCT_TEXT, "данные стали");
    renderCompareAll();
  });
  document.getElementById("compareXScale").addEventListener("change", renderCompareAll);
  document.getElementById("cmpPhaseSelect").addEventListener("change", renderCompareAll);
  document.getElementById("chkApplyCalibration").addEventListener("change", renderCompareAll);
  document.getElementById("btnExportCalibration").addEventListener("click", () => {
    if (!lastCalibration) return;
    const blob = new Blob([JSON.stringify(lastCalibration, null, 2)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "ausevol_calibration.json";
    a.click();
  });
  document.getElementById("btnLoadJmpImage").addEventListener("click", () => document.getElementById("fileJmpImageInput").click());
  document.getElementById("fileJmpImageInput").addEventListener("change", async (e) => {
    const f = e.target.files[0];
    if (!f) return;
    const status = document.getElementById("jmpStatus");
    status.classList.remove("error");
    status.textContent = `Оцифровка графика JMatPro (${f.name})...`;
    try {
      const b64 = await new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(reader.result);
        reader.onerror = reject;
        reader.readAsDataURL(f);
      });
      const rates = document.getElementById("jmpImgRates").value
        .split(/[\s,;]+/)
        .map(Number)
        .filter((x) => !isNaN(x) && x > 0);
      const res = await fetch("/api/jmatpro/digitize", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          image_b64: b64,
          t_min: parseFloat(document.getElementById("jmpImgTmin").value) || 0,
          t_max: parseFloat(document.getElementById("jmpImgTmax").value) || 900,
          r_min: parseFloat(document.getElementById("jmpImgRmin").value) || 0.001,
          r_max: parseFloat(document.getElementById("jmpImgRmax").value) || 1000,
          rates: rates.length ? rates : [0.01, 0.03, 0.1, 0.2, 0.3, 0.5, 1, 2, 3, 5, 10, 20, 30, 50, 100],
        }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Ошибка оцифровки");
      jmpRows = data.rows;
      if (data.ae3 !== null) document.getElementById("jmpAe3").value = data.ae3;
      if (data.ae1 !== null) document.getElementById("jmpAe1").value = data.ae1;
      renderJmpInputTable();
      status.textContent = `Авто-оцифровано (${f.name}): ${jmpRows.length} скоростей`
        + (data.ae3 !== null ? `, Ae3≈${data.ae3}°C` : "")
        + (data.ae1 !== null ? `, Ae1≈${data.ae1}°C` : "")
        + ". При необходимости уточните HV в таблице и нажмите «Рассчитать Antigravity и сравнить».";
    } catch (err) {
      status.classList.add("error");
      status.textContent = "Ошибка оцифровки: " + err.message;
    }
    e.target.value = "";
  });
  document.getElementById("btnLoadJmpFile").addEventListener("click", () => document.getElementById("fileJmpInput").click());
  document.getElementById("fileJmpInput").addEventListener("change", async (e) => {
    const f = e.target.files[0];
    if (!f) return;
    try {
      jmpRows = parseJmpCsvText(await f.text());
      renderJmpInputTable();
      document.getElementById("jmpStatus").classList.remove("error");
      document.getElementById("jmpStatus").textContent = `Загружен файл ${f.name}: ${jmpRows.length} скоростей JMatPro. Нажмите «Рассчитать Antigravity и сравнить».`;
    } catch (err) {
      document.getElementById("jmpStatus").classList.add("error");
      document.getElementById("jmpStatus").textContent = "Ошибка чтения файла JMatPro: " + err.message;
    }
    e.target.value = "";
  });
  document.getElementById("btnLoadJmpSample").addEventListener("click", () => {
    jmpRows = JSON.parse(JSON.stringify(SAMPLE_JMATPRO_ROWS));
    renderJmpInputTable();
    document.getElementById("jmpStatus").classList.remove("error");
    document.getElementById("jmpStatus").textContent = `Загружен пример с графика JMatPro (${jmpRows.length} скоростей, 0.01–100 °C/с). Нажмите «Рассчитать Antigravity и сравнить».`;
  });
  document.getElementById("btnAddJmpRow").addEventListener("click", () => {
    const lastRate = jmpRows.length ? jmpRows[jmpRows.length - 1].rate : 1;
    jmpRows.push({ rate: +(lastRate * 2).toFixed(2), temp_pf: null, temp_pe: null, temp_b: null, ms: null, ms50: null, ms90: null, hv: null });
    renderJmpInputTable();
  });
  document.querySelector("#jmpInputTable tbody").addEventListener("input", (e) => {
    const idx = e.target.dataset.jmpIdx;
    const field = e.target.dataset.jmpField;
    if (idx === undefined || !field) return;
    const v = e.target.value.trim();
    jmpRows[Number(idx)][field] = v === "" ? null : parseFloat(v);
  });
  document.querySelector("#jmpInputTable tbody").addEventListener("click", (e) => {
    const del = e.target.closest("[data-jmp-del]");
    if (del) {
      jmpRows.splice(Number(del.dataset.jmpDel), 1);
      renderJmpInputTable();
    }
  });
  document.getElementById("btnRunJmpCompare").addEventListener("click", runJmpCompare);
  ["jmpXScale", "jmpAe3", "jmpAe1", "jmpStartT"].forEach((id) => {
    document.getElementById(id).addEventListener("change", renderJmpCompareCharts);
  });
  document.getElementById("btnRun").addEventListener("click", runSimulation);
  document.getElementById("btnPrint").addEventListener("click", () => window.print());

  document.getElementById("btnSaveJson").addEventListener("click", () => {
    const blob = new Blob([JSON.stringify(buildPayload(), null, 2)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "ausevol_project.json";
    a.click();
  });

  document.getElementById("btnLoadJson").addEventListener("click", () => document.getElementById("fileJsonInput").click());
  document.getElementById("fileJsonInput").addEventListener("change", async (e) => {
    const f = e.target.files[0];
    if (!f) return;
    const data = JSON.parse(await f.text());
    if (data.chem) setChemObj(data.chem);
    if (data.d_au) document.getElementById("inputDau").value = data.d_au;
    if (data.cooling_rate) document.getElementById("inputCR").value = data.cooling_rate;
    if (data.start_temp) document.getElementById("inputStartT").value = data.start_temp;
    if (data.end_temp) document.getElementById("inputEndT").value = data.end_temp;
    if (data.schedule) {
      schedulePoints = data.schedule;
      renderScheduleTable();
    }
    switchMode(data.mode || "cooling_rate");
  });

  document.getElementById("btnExportCsv").addEventListener("click", async () => {
    const res = await fetch("/api/export/csv", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(buildPayload()),
    });
    const blob = await res.blob();
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "ausevol_kinetics.csv";
    a.click();
  });
});
