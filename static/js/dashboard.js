/**
 * DataViz Dashboard – client-side controller
 * Handles: initial render, live refresh, file upload, chart-tab toggling
 */

// ── Constants ──────────────────────────────────────────────────────────────
const CHART_IDS = ["line", "bar", "pie", "scatter"];
const AUTO_REFRESH_MS = 60_000; // 60 s auto-refresh
const plotlyConfig = { responsive: true, displayModeBar: false };

// ── Render helpers ─────────────────────────────────────────────────────────

/**
 * Parse a Plotly JSON object (may already be parsed or still a string).
 */
function parseFig(raw) {
  return typeof raw === "string" ? JSON.parse(raw) : raw;
}

/**
 * Render / re-render a single Plotly chart.
 */
function renderChart(chartId, figData) {
  const el = document.getElementById(`chart-${chartId}`);
  if (!el) return;
  const fig = parseFig(figData);
  Plotly.react(el, fig.data, fig.layout, plotlyConfig);
}

/**
 * Render all four charts from a charts map.
 */
function renderAll(charts) {
  CHART_IDS.forEach((id) => charts[id] && renderChart(id, charts[id]));
}

// ── KPI helpers ────────────────────────────────────────────────────────────

function updateKpis(kpis) {
  const fmt = (v) => (typeof v === "number" ? v.toLocaleString() : v);
  document.getElementById("kpi-sales").textContent   = fmt(kpis.total_sales);
  document.getElementById("kpi-revenue").textContent = fmt(kpis.avg_revenue);
  document.getElementById("kpi-users").textContent   = fmt(kpis.peak_users);
  document.getElementById("kpi-points").textContent  = fmt(kpis.data_points);
}

function updateTimestamp() {
  document.getElementById("last-updated").textContent =
    "Updated at " + new Date().toLocaleTimeString();
}

// ── Upload banner ──────────────────────────────────────────────────────────

function showBanner(message, type) {
  const banner = document.getElementById("upload-banner");
  banner.textContent = message;
  banner.className = `upload-banner ${type}`;
  clearTimeout(banner._timer);
  banner._timer = setTimeout(() => {
    banner.className = "upload-banner hidden";
  }, 5000);
}

// ── Loading state ──────────────────────────────────────────────────────────

function setLoading(on) {
  document.querySelector(".main").classList.toggle("loading", on);
}

// ── Refresh ────────────────────────────────────────────────────────────────

async function refresh() {
  setLoading(true);
  try {
    const res = await fetch("/api/refresh");
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const { kpis, charts } = await res.json();
    renderAll(charts);
    updateKpis(kpis);
    updateTimestamp();
  } catch (err) {
    console.error("Refresh failed:", err);
    showBanner("Refresh failed – " + err.message, "error");
  } finally {
    setLoading(false);
  }
}

// ── File upload ────────────────────────────────────────────────────────────

async function uploadFile(file) {
  const formData = new FormData();
  formData.append("file", file);
  setLoading(true);

  try {
    const res = await fetch("/api/upload", { method: "POST", body: formData });
    const data = await res.json();

    if (!res.ok) {
      showBanner("Upload error: " + (data.error || "unknown"), "error");
      return;
    }

    renderAll(data.charts);
    updateKpis(data.kpis);
    updateTimestamp();

    const cols = data.columns;
    const msg = cols
      ? `Loaded "${file.name}" — Sales: ${cols.sales} | Revenue: ${cols.revenue} | Users: ${cols.users}`
      : `Loaded "${file.name}" successfully.`;
    showBanner(msg, "success");
  } catch (err) {
    showBanner("Upload failed – " + err.message, "error");
  } finally {
    setLoading(false);
  }
}

// ── Chart tab filtering ────────────────────────────────────────────────────

function initChartTabs() {
  const tabs = document.querySelectorAll(".chart-tab");
  const cards = {
    line:    document.querySelector(".chart-card:has(#chart-line)"),
    bar:     document.querySelector(".chart-card:has(#chart-bar)"),
    pie:     document.querySelector(".chart-card:has(#chart-pie)"),
    scatter: document.querySelector(".chart-card:has(#chart-scatter)"),
  };

  tabs.forEach((tab) => {
    tab.addEventListener("click", () => {
      tabs.forEach((t) => t.classList.remove("active"));
      tab.classList.add("active");

      const selected = tab.dataset.chart;

      Object.entries(cards).forEach(([id, card]) => {
        if (!card) return;
        if (selected === "all" || id === selected) {
          card.style.display = "";
          // Trigger Plotly resize so chart fills the card correctly
          const el = document.getElementById(`chart-${id}`);
          if (el) Plotly.Plots.resize(el);
        } else {
          card.style.display = "none";
        }
      });
    });
  });
}

// ── Init ───────────────────────────────────────────────────────────────────

function init() {
  // Render initial charts injected by Flask
  renderAll(window.CHARTS);
  updateTimestamp();

  // Refresh button
  document.getElementById("refresh-btn").addEventListener("click", refresh);

  // File input
  document.getElementById("file-input").addEventListener("change", (e) => {
    const file = e.target.files[0];
    if (file) uploadFile(file);
    // Reset so the same file can be re-uploaded
    e.target.value = "";
  });

  // Chart tabs
  initChartTabs();

  // Auto-refresh every 60 s
  setInterval(refresh, AUTO_REFRESH_MS);

  // Sidebar nav – visual active state only
  document.querySelectorAll(".nav-item").forEach((item) => {
    item.addEventListener("click", (e) => {
      e.preventDefault();
      document.querySelectorAll(".nav-item").forEach((i) =>
        i.classList.remove("active")
      );
      item.classList.add("active");
    });
  });

  // Resize all charts when the window is resized
  window.addEventListener("resize", () => {
    CHART_IDS.forEach((id) => {
      const el = document.getElementById(`chart-${id}`);
      if (el) Plotly.Plots.resize(el);
    });
  });
}

document.addEventListener("DOMContentLoaded", init);
