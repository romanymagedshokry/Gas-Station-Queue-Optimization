﻿/* Gas Station Queue Optimization Simulator — Frontend Controller (S9) */
(() => {
  "use strict";

  const I18N = {
    en: {
      appTitle: "Gas Station Queue Optimization Simulator",
      appSubtitle: "Discrete-Event Simulation • Poisson Arrivals • Triangular Service • FCFS",
      presetLight: "Light (0.45/min)",
      presetBalanced: "Balanced (0.85/min)",
      presetRush: "Rush Hour (1.35/min)",
      exportCsv: "Export CSV",
      exportJson: "Export JSON",
      parametersTitle: "Simulation Parameters",
      unitMinutes: "All units: minutes",
      arrivalRateLabel: "Arrival Rate (λ, cars/min)",
      serviceDistTitle: "Fueling Service Time (Triangular)",
      minLabel: "Min (a)",
      modeLabel: "Mode (c)",
      maxLabel: "Max (b)",
      experimentSettingsTitle: "Experiment & SLA",
      durationLabel: "Duration (min)",
      replicationsLabel: "Replications",
      slaLabel: "Average Waiting Time Target (min)",
      seedLabel: "Random Seed",
      inspectPumpLabel: "Inspect Scenario Detail (1–8 Pumps)",
      runButton: "Run Simulation (1–8 Pumps)",
      resetButton: "Reset Defaults",
      kpiRecPumps: "Recommended Pumps",
      kpiAvgWait: "Avg Waiting Time",
      kpiUtilization: "Pump Utilization",
      kpiQueueServed: "Avg / Peak Queue & Served",
      chartWaitTitle: "Average Waiting Time by Pump Count (1–8)",
      chartWaitCaption: "Mean ± 95% CI with dashed SLA target line",
      chartTradeoffTitle: "Utilization vs. Queue Length (1–8)",
      chartTradeoffCaption: "Resource efficiency vs. customer congestion",
      tradeoffBadge: "Dual Axis",
      perPumpCaption: "Mean utilization across replications for selected pump count",
      timelineCaption: "Step trajectory of waiting vehicles over the simulation horizon",
      tableComparisonTitle: "Scenario Comparison Matrix (1 to 8 Pumps)",
      tableComparisonCaption: "Click any row to inspect its per-pump utilization, queue timeline, and event trace",
      colPumps: "Pumps",
      colAvgWait: "Avg Wait (min)",
      colStdWait: "Std Dev",
      colCiWait: "95% CI (±)",
      colUtil: "Utilization",
      colAvgQueue: "Avg Queue",
      colMaxQueue: "Max Queue (Mean)",
      colServed: "Cars Served",
      colStatus: "SLA Status",
      tabReplications: "Replication Results",
      tabEvents: "Discrete-Event Log (Rep #1)",
    },
    ar: {
      appTitle: "محاكي تحسين طابور محطة البنزين",
      appSubtitle: "محاكاة الأحداث المنفصلة • وصول بواسون • خدمة مثلثية • FCFS",
      presetLight: "طلب منخفض (0.45/دقيقة)",
      presetBalanced: "طلب متوسط (0.85/دقيقة)",
      presetRush: "ساعة الذروة (1.35/دقيقة)",
      exportCsv: "تصدير CSV",
      exportJson: "تصدير JSON",
      parametersTitle: "إعدادات المحاكاة",
      unitMinutes: "جميع الوحدات بالدقائق",
      arrivalRateLabel: "معدل الوصول (سيارة/دقيقة)",
      serviceDistTitle: "وقت التزود بالوقود (توزيع مثلثي)",
      minLabel: "الحد الأدنى (Min)",
      modeLabel: "الأكثر احتمالًا (Mode)",
      maxLabel: "الحد الأقصى (Max)",
      experimentSettingsTitle: "إعدادات التجربة وهدف الانتظار",
      durationLabel: "مدة المحاكاة (دقيقة)",
      replicationsLabel: "عدد التكرارات",
      slaLabel: "الحد المستهدف لمتوسط وقت الانتظار (دقيقة)",
      seedLabel: "البذرة العشوائية",
      inspectPumpLabel: "تفاصيل السيناريو (من 1 إلى 8 طلمبات)",
      runButton: "تشغيل المحاكاة (من 1 إلى 8 طلمبات)",
      resetButton: "إعادة ضبط الإعدادات",
      kpiRecPumps: "عدد الطلمبات الموصى به",
      kpiAvgWait: "متوسط وقت الانتظار",
      kpiUtilization: "معدل استغلال الطلمبات",
      kpiQueueServed: "متوسط / أقصى طابور والسيارات المخدومة",
      chartWaitTitle: "متوسط وقت الانتظار حسب عدد الطلمبات (1–8)",
      chartWaitCaption: "المتوسط ± فاصل الثقة 95% مع خط الهدف المحدد",
      chartTradeoffTitle: "معدل الاستغلال مقابل طول الطابور (1–8)",
      chartTradeoffCaption: "كفاءة استخدام الموارد مقابل ازدحام العملاء",
      tradeoffBadge: "محور مزدوج",
      perPumpCaption: "متوسط استغلال كل طلمبة عبر التكرارات للسيناريو المحدد",
      timelineCaption: "تغير عدد السيارات المنتظرة بمرور الوقت خلال المحاكاة",
      tableComparisonTitle: "جدول مقارنة السيناريوهات (من 1 إلى 8 طلمبات)",
      tableComparisonCaption: "اضغط على أي صف لعرض استغلال كل طلمبة، وتغير الطابور بمرور الوقت، وسجل الأحداث",
      colPumps: "الطلمبات",
      colAvgWait: "متوسط الانتظار (دقيقة)",
      colStdWait: "الانحراف المعياري",
      colCiWait: "فاصل الثقة 95% (±)",
      colUtil: "معدل الاستغلال",
      colAvgQueue: "متوسط الطابور",
      colMaxQueue: "أقصى طابور (متوسط)",
      colServed: "السيارات المخدومة",
      colStatus: "حالة الهدف",
      tabReplications: "نتائج التكرارات",
      tabEvents: "سجل الأحداث المنفصلة (التكرار الأول)",
    }
  };

  const PRESETS = {
    light: { arrival_rate: 0.45, min_service: 2.0, mode_service: 3.5, max_service: 5.5, sim_duration: 480, num_replications: 30, wait_threshold: 2.0, base_seed: 42 },
    balanced: { arrival_rate: 0.85, min_service: 2.0, mode_service: 3.5, max_service: 6.0, sim_duration: 480, num_replications: 30, wait_threshold: 2.0, base_seed: 42 },
    rush: { arrival_rate: 1.35, min_service: 2.0, mode_service: 3.8, max_service: 6.5, sim_duration: 480, num_replications: 30, wait_threshold: 2.0, base_seed: 42 },
  };

  const state = {
    lang: "en",
    theme: localStorage.getItem("gs_theme") || "light",
    selectedPumpMode: "auto",
    activeInspectPump: 4,
    lastReport: null,
  };

  const $ = (sel) => document.querySelector(sel);
  const $$ = (sel) => Array.from(document.querySelectorAll(sel));

  const els = {
    form: $("#simForm"),
    arrivalRate: $("#arrivalRate"),
    minService: $("#minService"),
    modeService: $("#modeService"),
    maxService: $("#maxService"),
    simDuration: $("#simDuration"),
    numReplications: $("#numReplications"),
    waitThreshold: $("#waitThreshold"),
    baseSeed: $("#baseSeed"),
    arrivalPerHourHint: $("#arrivalPerHourHint"),
    meanInterarrivalHint: $("#meanInterarrivalHint"),
    meanServiceHint: $("#meanServiceHint"),
    formError: $("#formError"),
    btnRunSim: $("#btnRunSim"),
    runSpinner: $("#runSpinner"),
    btnReset: $("#btnReset"),
    btnThemeToggle: $("#btnThemeToggle"),
    themeIcon: $("#themeIcon"),
    btnLangToggle: $("#btnLangToggle"),
    btnExportCsv: $("#btnExportCsv"),
    btnExportJson: $("#btnExportJson"),
    pumpPills: $("#pumpPills"),
    recBanner: $("#recommendationBanner"),
    recStatusPill: $("#recStatusPill"),
    recHeadline: $("#recHeadline"),
    recDescription: $("#recDescription"),
    feasibleBadges: $("#feasibleBadges"),
    kpiRecValue: $("#kpiRecValue"),
    kpiRecMeta: $("#kpiRecMeta"),
    kpiWaitValue: $("#kpiWaitValue"),
    kpiWaitMeta: $("#kpiWaitMeta"),
    kpiUtilValue: $("#kpiUtilValue"),
    kpiUtilMeta: $("#kpiUtilMeta"),
    kpiQueueValue: $("#kpiQueueValue"),
    kpiQueueMeta: $("#kpiQueueMeta"),
    waitChartBadge: $("#waitChartBadge"),
    focusPumpBadge: $("#focusPumpBadge"),
    timelinePeakBadge: $("#timelinePeakBadge"),
    tableRepsBadge: $("#tableRepsBadge"),
    detailTabPumpBadge: $("#detailTabPumpBadge"),
    perPumpBars: $("#perPumpBars"),
    comparisonBody: $("#comparisonTable tbody"),
    replicationsBody: $("#replicationsTable tbody"),
    eventsBody: $("#eventsTable tbody"),
    waitCanvas: $("#waitChart"),
    tradeoffCanvas: $("#tradeoffChart"),
    timelineCanvas: $("#timelineChart"),
    tooltip: $("#chartTooltip"),
  };

  function applyTheme(theme) {
    state.theme = theme;
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem("gs_theme", theme);
    els.themeIcon.textContent = theme === "dark" ? "☀️" : "🌙";
    if (state.lastReport) {
      renderCharts();
    }
  }

  function applyLanguage(lang) {
    state.lang = lang;
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
    const dict = I18N[lang];
    $$("[data-i18n]").forEach((node) => {
      const key = node.getAttribute("data-i18n");
      if (dict[key]) {
        node.textContent = dict[key];
      }
    });
    if (state.lastReport) {
      renderReport(state.lastReport);
    }
  }

  function updateDerivedHints() {
    const rate = parseFloat(els.arrivalRate.value) || 0;
    const minS = parseFloat(els.minService.value) || 0;
    const modeS = parseFloat(els.modeService.value) || 0;
    const maxS = parseFloat(els.maxService.value) || 0;
    const meanS = (minS + modeS + maxS) / 3;
    const carsHr = rate * 60;
    const inter = rate > 0 ? 1 / rate : 0;
    const minStable = Math.max(1, Math.ceil(rate * meanS));

    els.arrivalPerHourHint.textContent = `${carsHr.toFixed(1)} ${state.lang === "ar" ? "سيارة/ساعة" : "cars/hr"}`;
    els.meanInterarrivalHint.textContent =
      state.lang === "ar"
        ? `متوسط الفاصل الزمني: ${inter.toFixed(2)} دقيقة`
        : `Mean inter-arrival: ${inter.toFixed(2)} min`;
    els.meanServiceHint.textContent =
      state.lang === "ar"
        ? `متوسط وقت الخدمة المتوقع = ${meanS.toFixed(2)} دقيقة • الحد الأدنى النظري ≈ ${minStable} طلمبات`
        : `Expected E[S] = ${meanS.toFixed(2)} min • Min stable pumps ≈ ${minStable}`;
  }

  function collectPayload() {
    return {
      arrival_rate: parseFloat(els.arrivalRate.value),
      min_service: parseFloat(els.minService.value),
      mode_service: parseFloat(els.modeService.value),
      max_service: parseFloat(els.maxService.value),
      sim_duration: parseFloat(els.simDuration.value),
      num_replications: parseInt(els.numReplications.value, 10),
      wait_threshold: parseFloat(els.waitThreshold.value),
      base_seed: parseInt(els.baseSeed.value, 10),
      selected_pumps: state.selectedPumpMode === "auto" ? null : parseInt(state.selectedPumpMode, 10),
    };
  }

  function validatePayload(p) {
    if (!(p.arrival_rate > 0)) return "Arrival rate must be greater than 0.";
    if (!(p.min_service > 0)) return "Minimum service time must be greater than 0.";
    if (!(p.min_service <= p.mode_service && p.mode_service <= p.max_service)) {
      return "Service time must satisfy Min <= Mode <= Max.";
    }
    if (!(p.sim_duration > 0)) return "Simulation duration must be greater than 0.";
    if (!(p.num_replications >= 1 && p.num_replications <= 200)) {
      return "Replications must be between 1 and 200.";
    }
    if (!(p.wait_threshold > 0)) return "Average Waiting Time Target must be greater than 0.";
    return null;
  }

  async function readApiJson(response) {
    const contentType = (response.headers.get("content-type") || "").toLowerCase();
    const bodyText = await response.text();
    if (!bodyText.trim()) {
      if (!response.ok) throw new Error(`Server returned HTTP ${response.status} with an empty response.`);
      return {};
    }
    if (!contentType.includes("application/json")) {
      const kind = contentType.includes("text/html") || /^\s*<!doctype html|^\s*<html/i.test(bodyText)
        ? "HTML page"
        : (contentType || "unknown content type");
      throw new Error(`Expected JSON but the server returned ${kind} (HTTP ${response.status}). Check the API route and backend logs.`);
    }
    try {
      return JSON.parse(bodyText);
    } catch (_error) {
      throw new Error(`The server returned invalid JSON (HTTP ${response.status}). Check backend logs.`);
    }
  }

  function showError(msg) {
    if (!msg) {
      els.formError.classList.add("hidden");
      els.formError.textContent = "";
    } else {
      els.formError.textContent = msg;
      els.formError.classList.remove("hidden");
    }
  }

  function setLoading(isLoading) {
    els.btnRunSim.disabled = isLoading;
    els.runSpinner.classList.toggle("hidden", !isLoading);
  }

  async function runSimulation() {
    const payload = collectPayload();
    const err = validatePayload(payload);
    if (err) {
      showError(err);
      return;
    }
    showError(null);
    setLoading(true);
    try {
      const resp = await fetch("/api/simulate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const data = await readApiJson(resp);
      if (!resp.ok) {
        showError(data.error || `Simulation request failed (HTTP ${resp.status}).`);
        return;
      }
      state.lastReport = data;
      state.activeInspectPump =
        state.selectedPumpMode === "auto"
          ? data.default_detail_pump
          : parseInt(state.selectedPumpMode, 10);
      renderReport(data);
    } catch (e) {
      showError(`Network error: ${e.message}`);
    } finally {
      setLoading(false);
    }
  }

  function getThemeColors() {
    const style = getComputedStyle(document.documentElement);
    return {
      text: style.getPropertyValue("--text").trim(),
      muted: style.getPropertyValue("--text-muted").trim(),
      border: style.getPropertyValue("--border").trim(),
      primary: style.getPropertyValue("--primary").trim(),
      accent2: style.getPropertyValue("--accent-2").trim(),
      success: style.getPropertyValue("--success").trim(),
      danger: style.getPropertyValue("--danger").trim(),
      warning: style.getPropertyValue("--warning").trim(),
    };
  }

  function prepCanvas(canvas) {
    const rect = canvas.parentElement.getBoundingClientRect();
    const dpr = window.devicePixelRatio || 1;
    const width = Math.max(260, Math.floor(rect.width));
    const height = Math.max(220, Math.floor(rect.height));
    canvas.width = width * dpr;
    canvas.height = height * dpr;
    const ctx = canvas.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, width, height);
    return { ctx, width, height };
  }

  function attachCanvasTooltip(canvas, hitTester) {
    canvas.onmousemove = (ev) => {
      const rect = canvas.getBoundingClientRect();
      const mx = ev.clientX - rect.left;
      const my = ev.clientY - rect.top;
      const hit = hitTester(mx, my);
      if (hit) {
        els.tooltip.innerHTML = hit.html;
        els.tooltip.style.left = `${ev.clientX + 12}px`;
        els.tooltip.style.top = `${ev.clientY - 14}px`;
        els.tooltip.classList.remove("hidden");
      } else {
        els.tooltip.classList.add("hidden");
      }
    };
    canvas.onmouseleave = () => els.tooltip.classList.add("hidden");
  }

  function drawWaitChart(scenarios, threshold, recommended) {
    const { ctx, width, height } = prepCanvas(els.waitCanvas);
    const c = getThemeColors();
    const pad = { top: 24, right: 20, bottom: 38, left: 52 };
    const plotW = width - pad.left - pad.right;
    const plotH = height - pad.top - pad.bottom;

    const maxWait = Math.max(
      threshold * 1.4,
      ...scenarios.map((s) => s.avg_waiting_time + s.ci95_waiting_time)
    );
    const yMax = Math.ceil(maxWait * 1.1 * 10) / 10 || 1;
    const yPos = (val) => pad.top + plotH - (val / yMax) * plotH;

    // Grid lines
    ctx.font = "11px Inter, system-ui, sans-serif";
    ctx.textAlign = "right";
    ctx.textBaseline = "middle";
    const ticks = 5;
    for (let i = 0; i <= ticks; i++) {
      const val = (yMax / ticks) * i;
      const y = yPos(val);
      ctx.strokeStyle = c.border;
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(pad.left, y);
      ctx.lineTo(width - pad.right, y);
      ctx.stroke();
      ctx.fillStyle = c.muted;
      ctx.fillText(val.toFixed(val >= 10 ? 0 : 1), pad.left - 8, y);
    }

    const barSlot = plotW / scenarios.length;
    const barW = Math.min(38, barSlot * 0.56);
    const boxes = [];

    scenarios.forEach((s, idx) => {
      const cx = pad.left + barSlot * (idx + 0.5);
      const x = cx - barW / 2;
      const y = yPos(s.avg_waiting_time);
      const h = pad.top + plotH - y;
      const isOpt = s.num_pumps === recommended;
      const fill = s.meets_wait_target ? c.success : c.danger;

      ctx.fillStyle = isOpt ? c.primary : fill;
      ctx.beginPath();
      const r = Math.min(6, h / 2);
      ctx.roundRect(x, y, barW, Math.max(2, h), [r, r, 0, 0]);
      ctx.fill();

      // 95% CI whisker
      if (s.ci95_waiting_time > 0) {
        const yHi = yPos(Math.min(yMax, s.avg_waiting_time + s.ci95_waiting_time));
        const yLo = yPos(Math.max(0, s.avg_waiting_time - s.ci95_waiting_time));
        ctx.strokeStyle = c.text;
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(cx, yHi);
        ctx.lineTo(cx, yLo);
        ctx.moveTo(cx - 4, yHi);
        ctx.lineTo(cx + 4, yHi);
        ctx.moveTo(cx - 4, yLo);
        ctx.lineTo(cx + 4, yLo);
        ctx.stroke();
      }

      // Value label
      ctx.fillStyle = c.text;
      ctx.textAlign = "center";
      ctx.textBaseline = "bottom";
      ctx.font = isOpt ? "bold 11px Inter, sans-serif" : "10px Inter, sans-serif";
      ctx.fillText(s.avg_waiting_time.toFixed(1), cx, Math.max(pad.top + 10, y - 4));

      // X-axis label
      ctx.fillStyle = isOpt ? c.primary : c.muted;
      ctx.textBaseline = "top";
      ctx.font = isOpt ? "bold 11px Inter, sans-serif" : "11px Inter, sans-serif";
      ctx.fillText(`${s.num_pumps}P`, cx, pad.top + plotH + 8);

      boxes.push({ x: cx - barSlot / 2, w: barSlot, s });
    });

    // SLA Threshold Line
    const slaY = yPos(threshold);
    ctx.save();
    ctx.setLineDash([6, 4]);
    ctx.strokeStyle = c.warning;
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(pad.left, slaY);
    ctx.lineTo(width - pad.right, slaY);
    ctx.stroke();
    ctx.restore();

    ctx.fillStyle = c.warning;
    ctx.textAlign = "right";
    ctx.textBaseline = "bottom";
    ctx.font = "bold 11px Inter, sans-serif";
    ctx.fillText(`SLA ${threshold.toFixed(1)}m`, width - pad.right - 4, slaY - 4);

    attachCanvasTooltip(els.waitCanvas, (mx, my) => {
      if (my < pad.top || my > pad.top + plotH) return null;
      const found = boxes.find((b) => mx >= b.x && mx <= b.x + b.w);
      if (!found) return null;
      const s = found.s;
      return {
        html: `<strong>${s.num_pumps} Pump(s)</strong><br>Avg Wait: ${s.avg_waiting_time.toFixed(2)} ± ${s.ci95_waiting_time.toFixed(2)} min<br>Utilization: ${s.pump_utilization_pct.toFixed(1)}%<br>Status: ${s.meets_wait_target ? "Meets SLA" : "Exceeds SLA"}`,
      };
    });
  }

  function drawTradeoffChart(scenarios) {
    const { ctx, width, height } = prepCanvas(els.tradeoffCanvas);
    const c = getThemeColors();
    const pad = { top: 28, right: 48, bottom: 38, left: 48 };
    const plotW = width - pad.left - pad.right;
    const plotH = height - pad.top - pad.bottom;

    const maxQ = Math.max(2, ...scenarios.map((s) => s.avg_queue_length)) * 1.15;
    const xPos = (idx) => pad.left + (plotW / (scenarios.length - 1 || 1)) * idx;
    const yUtil = (pct) => pad.top + plotH - (pct / 100) * plotH;
    const yQueue = (q) => pad.top + plotH - (q / maxQ) * plotH;

    // Grid
    ctx.font = "11px Inter, sans-serif";
    for (let i = 0; i <= 4; i++) {
      const pct = i * 25;
      const y = yUtil(pct);
      ctx.strokeStyle = c.border;
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(pad.left, y);
      ctx.lineTo(width - pad.right, y);
      ctx.stroke();

      ctx.fillStyle = c.primary;
      ctx.textAlign = "right";
      ctx.textBaseline = "middle";
      ctx.fillText(`${pct}%`, pad.left - 8, y);

      const qVal = (maxQ / 4) * i;
      ctx.fillStyle = c.accent2;
      ctx.textAlign = "left";
      ctx.fillText(qVal.toFixed(qVal >= 10 ? 0 : 1), width - pad.right + 8, y);
    }

    // Legend
    ctx.font = "bold 11px Inter, sans-serif";
    ctx.fillStyle = c.primary;
    ctx.textAlign = "left";
    ctx.fillText("● Utilization (%)", pad.left, 12);
    ctx.fillStyle = c.accent2;
    ctx.textAlign = "right";
    ctx.fillText("● Avg Queue (cars)", width - pad.right, 12);

    // Draw Utilization Line
    ctx.strokeStyle = c.primary;
    ctx.lineWidth = 2.6;
    ctx.beginPath();
    scenarios.forEach((s, i) => {
      const x = xPos(i);
      const y = yUtil(s.pump_utilization_pct);
      if (i === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    });
    ctx.stroke();

    // Draw Queue Line
    ctx.strokeStyle = c.accent2;
    ctx.lineWidth = 2.6;
    ctx.beginPath();
    scenarios.forEach((s, i) => {
      const x = xPos(i);
      const y = yQueue(s.avg_queue_length);
      if (i === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    });
    ctx.stroke();

    const pts = [];
    scenarios.forEach((s, i) => {
      const x = xPos(i);
      const yu = yUtil(s.pump_utilization_pct);
      const yq = yQueue(s.avg_queue_length);

      ctx.fillStyle = c.primary;
      ctx.beginPath();
      ctx.arc(x, yu, 4.2, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = c.accent2;
      ctx.beginPath();
      ctx.arc(x, yq, 4.2, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = c.muted;
      ctx.textAlign = "center";
      ctx.textBaseline = "top";
      ctx.fillText(`${s.num_pumps}P`, x, pad.top + plotH + 8);
      pts.push({ x, s });
    });

    attachCanvasTooltip(els.tradeoffCanvas, (mx) => {
      let nearest = null;
      let bestDist = 26;
      pts.forEach((p) => {
        const d = Math.abs(mx - p.x);
        if (d < bestDist) {
          bestDist = d;
          nearest = p;
        }
      });
      if (!nearest) return null;
      const s = nearest.s;
      return {
        html: `<strong>${s.num_pumps} Pump(s)</strong><br>Utilization: ${s.pump_utilization_pct.toFixed(1)}%<br>Avg Queue: ${s.avg_queue_length.toFixed(2)} cars<br>Max Queue (mean): ${s.max_queue_length.toFixed(1)}`,
      };
    });
  }

  function drawTimelineChart(timeline, simDuration) {
    const { ctx, width, height } = prepCanvas(els.timelineCanvas);
    const c = getThemeColors();
    const pad = { top: 20, right: 18, bottom: 36, left: 46 };
    const plotW = width - pad.left - pad.right;
    const plotH = height - pad.top - pad.bottom;

    if (!timeline || timeline.length === 0) return;

    const maxQ = Math.max(3, ...timeline.map((pt) => pt.queue_length));
    const tMax = Math.max(simDuration || 1, timeline[timeline.length - 1].time || 1);
    const xPos = (t) => pad.left + (t / tMax) * plotW;
    const yPos = (q) => pad.top + plotH - (q / maxQ) * plotH;

    ctx.font = "11px Inter, sans-serif";
    const steps = 4;
    for (let i = 0; i <= steps; i++) {
      const q = (maxQ / steps) * i;
      const y = yPos(q);
      ctx.strokeStyle = c.border;
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(pad.left, y);
      ctx.lineTo(width - pad.right, y);
      ctx.stroke();
      ctx.fillStyle = c.muted;
      ctx.textAlign = "right";
      ctx.textBaseline = "middle";
      ctx.fillText(Math.round(q).toString(), pad.left - 8, y);
    }

    for (let i = 0; i <= 4; i++) {
      const t = (tMax / 4) * i;
      const x = xPos(t);
      ctx.fillStyle = c.muted;
      ctx.textAlign = "center";
      ctx.textBaseline = "top";
      ctx.fillText(`${Math.round(t)}m`, x, pad.top + plotH + 8);
    }

    // Step area fill
    ctx.beginPath();
    ctx.moveTo(xPos(timeline[0].time), yPos(0));
    timeline.forEach((pt, idx) => {
      const x = xPos(pt.time);
      const y = yPos(pt.queue_length);
      if (idx > 0) {
        ctx.lineTo(x, yPos(timeline[idx - 1].queue_length));
      }
      ctx.lineTo(x, y);
    });
    ctx.lineTo(xPos(timeline[timeline.length - 1].time), yPos(0));
    ctx.closePath();
    ctx.fillStyle = "rgba(99, 102, 241, 0.16)";
    ctx.fill();

    // Step stroke
    ctx.beginPath();
    timeline.forEach((pt, idx) => {
      const x = xPos(pt.time);
      const y = yPos(pt.queue_length);
      if (idx === 0) {
        ctx.moveTo(x, y);
      } else {
        ctx.lineTo(x, yPos(timeline[idx - 1].queue_length));
        ctx.lineTo(x, y);
      }
    });
    ctx.strokeStyle = c.primary;
    ctx.lineWidth = 2;
    ctx.stroke();

    attachCanvasTooltip(els.timelineCanvas, (mx, my) => {
      if (mx < pad.left || mx > width - pad.right || my < pad.top || my > pad.top + plotH) return null;
      const t = ((mx - pad.left) / plotW) * tMax;
      let active = timeline[0];
      for (const pt of timeline) {
        if (pt.time <= t) active = pt;
        else break;
      }
      return {
        html: `Time: ${t.toFixed(1)} min<br>Queue Length: <strong>${active.queue_length}</strong> cars`,
      };
    });
  }

  function renderPerPumpBars(scenario) {
    els.focusPumpBadge.textContent =
      state.lang === "ar" ? `${scenario.num_pumps} طلمبات` : `${scenario.num_pumps} Pump(s)`;
    els.perPumpBars.innerHTML = scenario.per_pump_utilization_pct
      .map(
        (pct, i) => `
      <div class="pump-meter">
        <span class="pump-meter-name">${state.lang === "ar" ? "طلمبة" : "Pump"} #${i + 1}</span>
        <div class="pump-meter-track">
          <div class="pump-meter-fill" style="width: ${Math.min(100, pct).toFixed(1)}%"></div>
        </div>
        <span class="pump-meter-val">${pct.toFixed(1)}%</span>
      </div>`
      )
      .join("");
  }

  function renderCharts() {
    const report = state.lastReport;
    if (!report) return;
    const focusScenario =
      report.scenarios.find((s) => s.num_pumps === state.activeInspectPump) ||
      report.scenarios[0];
    const trace = report.traces[String(focusScenario.num_pumps)] || { queue_timeline: [] };
    const peak = trace.queue_timeline.reduce((acc, pt) => Math.max(acc, pt.queue_length), 0);
    els.timelinePeakBadge.textContent =
      state.lang === "ar" ? `أقصى طابور: ${peak} سيارة` : `Peak: ${peak} cars`;

    drawWaitChart(
      report.scenarios,
      report.config.wait_threshold,
      report.recommendation.recommended_pumps
    );
    drawTradeoffChart(report.scenarios);
    drawTimelineChart(trace.queue_timeline, report.config.sim_duration);
  }

  function renderReport(report) {
    const rec = report.recommendation;
    const focusPump = state.activeInspectPump;
    const focusScenario =
      report.scenarios.find((s) => s.num_pumps === focusPump) || report.scenarios[0];

    // Banner
    els.recBanner.classList.toggle("warning", !rec.target_met);
    if (rec.target_met) {
      els.recStatusPill.textContent = state.lang === "ar" ? "تم تحديد العدد الأمثل" : "OPTIMAL CONFIGURATION";
      els.recHeadline.textContent =
        state.lang === "ar"
          ? `عدد الطلمبات الموصى به: ${rec.recommended_pumps}`
          : `Recommended Configuration: ${rec.recommended_pumps} Pump(s)`;
      els.recDescription.textContent = state.lang === "ar" ? rec.message_ar : rec.message_en;
    } else {
      els.recStatusPill.textContent = state.lang === "ar" ? "تحذير: تم تجاوز هدف وقت الانتظار" : "TARGET SLA EXCEEDED";
      els.recHeadline.textContent =
        state.lang === "ar"
          ? "لا تكفي 8 طلمبات لتحقيق الهدف"
          : "Exceeds 8-Pump Capacity Under Current Load";
      els.recDescription.textContent = state.lang === "ar" ? rec.message_ar : rec.message_en;
    }

    // Feasible scenario chips
    els.feasibleBadges.innerHTML = report.scenarios
      .map((s) => {
        const isOpt = s.num_pumps === rec.recommended_pumps;
        const cls = isOpt
          ? "scenario-chip optimal"
          : s.meets_wait_target
          ? "scenario-chip feasible"
          : "scenario-chip";
        return `<span class="${cls}">${s.num_pumps}P: ${s.avg_waiting_time.toFixed(2)}m</span>`;
      })
      .join("");

    // KPIs (reflect focused scenario or recommended)
    const displayScenario =
      state.selectedPumpMode === "auto" && rec.recommended_pumps
        ? report.scenarios.find((s) => s.num_pumps === rec.recommended_pumps)
        : focusScenario;

    els.kpiRecValue.textContent = rec.recommended_pumps
      ? `${rec.recommended_pumps} ${state.lang === "ar" ? "طلمبات" : "Pumps"}`
      : "> 8";
    els.kpiRecMeta.textContent =
      state.lang === "ar"
        ? `الهدف المحدد ≤ ${report.config.wait_threshold.toFixed(2)} دقيقة`
        : `SLA Target ≤ ${report.config.wait_threshold.toFixed(2)} min`;

    els.kpiWaitValue.textContent = `${displayScenario.avg_waiting_time.toFixed(2)} min`;
    els.kpiWaitMeta.textContent = `± ${displayScenario.std_waiting_time.toFixed(2)} std • ± ${displayScenario.ci95_waiting_time.toFixed(2)} 95% CI (${displayScenario.num_pumps}P)`;

    els.kpiUtilValue.textContent = `${displayScenario.pump_utilization_pct.toFixed(1)}%`;
    els.kpiUtilMeta.textContent = `± ${(displayScenario.std_pump_utilization * 100).toFixed(1)}% std (${displayScenario.num_pumps}P)`;

    els.kpiQueueValue.textContent = `${displayScenario.avg_queue_length.toFixed(2)} / ${displayScenario.max_queue_length.toFixed(1)}`;
    els.kpiQueueMeta.textContent =
      state.lang === "ar"
        ? `السيارات المخدومة: ${displayScenario.cars_served.toFixed(1)}`
        : `Mean cars served: ${displayScenario.cars_served.toFixed(1)} / ${displayScenario.cars_arrived_mean.toFixed(1)} arrived`;

    els.waitChartBadge.textContent = `SLA ≤ ${report.config.wait_threshold.toFixed(2)} min`;
    els.tableRepsBadge.textContent = `${report.config.num_replications} Replications`;
    els.detailTabPumpBadge.textContent =
      state.lang === "ar" ? `تفاصيل ${focusScenario.num_pumps} طلمبات` : `Inspecting ${focusScenario.num_pumps} Pump(s)`;

    renderPerPumpBars(focusScenario);
    renderCharts();

    // Comparison Table
    els.comparisonBody.innerHTML = report.scenarios
      .map((s) => {
        const isSelected = s.num_pumps === focusScenario.num_pumps;
        const isOpt = s.num_pumps === rec.recommended_pumps;
        const statusBadge = isOpt
          ? `<span class="badge badge-accent">★ Optimal</span>`
          : s.meets_wait_target
          ? `<span class="badge badge-success">Pass</span>`
          : `<span class="badge badge-danger">Fail</span>`;
        return `
          <tr data-pump-row="${s.num_pumps}" class="${isSelected ? "row-selected" : ""} ${isOpt ? "row-optimal" : ""}">
            <td>${s.num_pumps}</td>
            <td>${s.avg_waiting_time.toFixed(2)}</td>
            <td>${s.std_waiting_time.toFixed(2)}</td>
            <td>± ${s.ci95_waiting_time.toFixed(2)}</td>
            <td>${s.pump_utilization_pct.toFixed(1)}%</td>
            <td>${s.avg_queue_length.toFixed(2)}</td>
            <td>${s.max_queue_length.toFixed(1)} (peak ${s.max_queue_length_peak})</td>
            <td>${s.cars_served.toFixed(1)}</td>
            <td>${statusBadge}</td>
          </tr>`;
      })
      .join("");

    // Bind row clicks
    $$("#comparisonTable tbody tr").forEach((tr) => {
      tr.addEventListener("click", () => {
        const pump = parseInt(tr.getAttribute("data-pump-row"), 10);
        selectInspectPump(String(pump));
      });
    });

    // Replications Table
    const reps = report.replications[String(focusScenario.num_pumps)] || [];
    els.replicationsBody.innerHTML = reps
      .map(
        (r) => `
      <tr>
        <td>#${r.replication_index + 1}</td>
        <td>${r.seed}</td>
        <td>${r.cars_arrived}</td>
        <td>${r.cars_served}</td>
        <td>${r.avg_waiting_time.toFixed(2)}</td>
        <td>${r.max_waiting_time.toFixed(2)}</td>
        <td>${(r.pump_utilization * 100).toFixed(1)}%</td>
        <td>${r.avg_queue_length.toFixed(2)}</td>
        <td>${r.max_queue_length}</td>
      </tr>`
      )
      .join("");

    // Event Log Table
    const trace = report.traces[String(focusScenario.num_pumps)] || { sample_event_log: [] };
    els.eventsBody.innerHTML = trace.sample_event_log
      .map(
        (e) => `
      <tr>
        <td>${e.time.toFixed(2)}</td>
        <td>${e.event_type}</td>
        <td>Car #${e.car_id}</td>
        <td>${e.pump_id ? `Pump #${e.pump_id}` : "—"}</td>
        <td>${e.queue_length}</td>
        <td>${e.busy_pumps}</td>
        <td>${e.waiting_time !== null ? e.waiting_time.toFixed(2) : "—"}</td>
      </tr>`
      )
      .join("");
  }

  function selectInspectPump(mode) {
    state.selectedPumpMode = mode;
    $$(".pump-pill").forEach((btn) => {
      btn.classList.toggle("active", btn.getAttribute("data-pump") === mode);
    });
    if (state.lastReport) {
      state.activeInspectPump =
        mode === "auto" ? state.lastReport.default_detail_pump : parseInt(mode, 10);
      renderReport(state.lastReport);
    }
  }

  async function downloadCsv() {
    const payload = collectPayload();
    const err = validatePayload(payload);
    if (err) return showError(err);
    try {
      const resp = await fetch("/api/export/csv", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      if (!resp.ok) {
        const errorData = await readApiJson(resp);
        return showError(errorData.error || `Failed to export CSV (HTTP ${resp.status}).`);
      }
      const contentType = (resp.headers.get("content-type") || "").toLowerCase();
      if (!contentType.includes("text/csv")) {
        await readApiJson(resp);
        return showError("The server did not return a CSV file. Check the API route.");
      }
      const blob = await resp.blob();
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "gas_station_scenario_results.csv";
      a.click();
      URL.revokeObjectURL(url);
    } catch (e) {
      showError(`CSV export error: ${e.message}`);
    }
  }

  function downloadJson() {
    if (!state.lastReport) return;
    const blob = new Blob([JSON.stringify(state.lastReport, null, 2)], {
      type: "application/json",
    });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "gas_station_comparison_summary.json";
    a.click();
    URL.revokeObjectURL(url);
  }

  function applyPreset(name) {
    const p = PRESETS[name];
    if (!p) return;
    els.arrivalRate.value = p.arrival_rate;
    els.minService.value = p.min_service;
    els.modeService.value = p.mode_service;
    els.maxService.value = p.max_service;
    els.simDuration.value = p.sim_duration;
    els.numReplications.value = p.num_replications;
    els.waitThreshold.value = p.wait_threshold;
    els.baseSeed.value = p.base_seed;
    $$("[data-preset]").forEach((b) =>
      b.classList.toggle("active", b.getAttribute("data-preset") === name)
    );
    updateDerivedHints();
    runSimulation();
  }

  // Event Wiring
  [els.arrivalRate, els.minService, els.modeService, els.maxService].forEach((input) => {
    input.addEventListener("input", updateDerivedHints);
  });

  els.form.addEventListener("submit", (e) => {
    e.preventDefault();
    runSimulation();
  });

  els.btnReset.addEventListener("click", () => {
    state.selectedPumpMode = "auto";
    $$(".pump-pill").forEach((b) =>
      b.classList.toggle("active", b.getAttribute("data-pump") === "auto")
    );
    applyPreset("balanced");
  });

  $$("[data-preset]").forEach((btn) => {
    btn.addEventListener("click", () => applyPreset(btn.getAttribute("data-preset")));
  });

  $$(".pump-pill").forEach((btn) => {
    btn.addEventListener("click", () => selectInspectPump(btn.getAttribute("data-pump")));
  });

  $$(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.getAttribute("data-tab");
      $$(".tab-btn").forEach((b) => b.classList.toggle("active", b === btn));
      $("#tabReplications").classList.toggle("active", target === "replications");
      $("#tabEvents").classList.toggle("active", target === "events");
    });
  });

  els.btnThemeToggle.addEventListener("click", () => {
    applyTheme(state.theme === "dark" ? "light" : "dark");
  });

  els.btnLangToggle.addEventListener("click", () => {
    applyLanguage(state.lang === "en" ? "ar" : "en");
  });

  els.btnExportCsv.addEventListener("click", downloadCsv);
  els.btnExportJson.addEventListener("click", downloadJson);

  window.addEventListener("resize", () => {
    if (state.lastReport) renderCharts();
  });

  // Boot
  applyTheme(state.theme);
  updateDerivedHints();
  runSimulation();
})();


