/* Tendance 4H — dashboard (vanilla JS, no dependencies).
 *
 * Reads trend4h-paper.json (written by scanner/trend4h.py every 15 min) and
 * shows the simulated capital, one card per crypto and the trade history.
 */
"use strict";

const DATA_INTERVAL_MS = 60_000;
const TZ = "Europe/Paris";
const $ = (id) => document.getElementById(id);
// JSON fields are untrusted whenever they are inserted into HTML.
const escapeHtml = (value) => String(value ?? "").replace(/[&<>\"']/g,
  c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const fmtTime = (ms) => ms ? new Date(ms).toLocaleString("fr-FR", {
  timeZone: TZ, hour12: false, day: "2-digit", month: "short",
  hour: "2-digit", minute: "2-digit" }) : "—";
const fmtPrice = (v) => v == null || !Number.isFinite(Number(v)) ? "—"
  : Number(v).toLocaleString("fr-FR", { maximumFractionDigits: Number(v) < 10 ? 4 : 2 });
const fmtAgo = (ms) => {
  if (!ms) return "—";
  const s = Math.max(0, (Date.now() - ms) / 1000);
  if (s < 90) return `il y a ${Math.round(s)} s`;
  if (s < 5400) return `il y a ${Math.round(s / 60)} min`;
  return `il y a ${(s / 3600).toFixed(1)} h`;
};
const fmtDur = (ms) => {
  if (!Number.isFinite(ms)) return "—";
  const h = Math.round(ms / 3_600_000);
  return h < 48 ? `${h} h` : `${Math.floor(h / 24)} j ${h % 24} h`;
};
const fmtEur = (v) => v == null || !Number.isFinite(Number(v)) ? "—"
  : Number(v).toLocaleString("fr-FR", { style: "currency", currency: "EUR", maximumFractionDigits: 2 });
const fmtSigned = (v, digits = 2, suffix = "") => v == null || !Number.isFinite(Number(v)) ? "—"
  : `${Number(v) > 0 ? "+" : ""}${Number(v).toFixed(digits)}${suffix}`;
const fmtLev = (v) => v == null || !Number.isFinite(Number(v)) ? "—" : `${Number(v).toFixed(2)}×`;
const pctFrom = (a, b) => Number(b) ? 100 * (Number(a) - Number(b)) / Number(b) : null;
const sideClass = (side) => side === "LONG" ? "dir-l" : "dir-s";
const sideWord = (side) => side === "LONG" ? "ACHAT" : "VENTE";
const EXIT_LABELS = { STOP: "Stop touché", TRAIL: "Sortie suiveuse" };
const shadowCell = (sh) => {
  if (!sh || typeof sh !== "object") return "—";
  if (sh.status === "closed") {
    const r = Number(sh.rNet);
    return `<b class="${r > 0 ? "dir-l" : "dir-s"}">${fmtSigned(r)}R</b> <span class="muted small">${escapeHtml(EXIT_LABELS[sh.exitReason] || sh.exitReason)}</span>`;
  }
  if (sh.status === "open") return `en cours ${fmtSigned(sh.markR)}R`;
  return "entrée à l’ouverture suivante";
};

const state = { trend: null, embeddedLoaded: false };

/* ------------------------------------------------------------------ data */
// Data is read from the repo so the static host need not redeploy on every scan commit.
const DATA_SOURCES = [document.querySelector('meta[name="data-source"]')?.content, "data/"]
  .filter(Boolean);

async function loadJSON(name) {
  let lastErr;
  for (const base of DATA_SOURCES) {
    try {
      const res = await fetch(`${base}${name}?t=${Date.now()}`, { cache: "no-store" });
      if (res.ok) return await res.json();
      lastErr = new Error(`${name}: HTTP ${res.status}`);
    } catch (err) { lastErr = err; }
  }
  throw lastErr;
}

async function refreshData() {
  try {
    state.trend = await loadJSON("trend4h-paper.json");
    state.embeddedLoaded = false;
    $("preview-notice").classList.add("hidden");
  } catch (err) {
    // Offline file:// open or blocked network: fall back to the snapshot embedded at build time.
    if (window.__EMBEDDED_DATA__ && !state.embeddedLoaded) {
      state.trend = window.__EMBEDDED_DATA__.trend || null;
      state.embeddedLoaded = true;
    }
    console.warn("data refresh failed:", err);
    $("preview-notice").classList.remove("hidden");
  }
  renderTrend();
  renderAI();
}

/* ------------------------------------------------------------- rendering */
const SCAN_EVERY_MS = 15 * 60_000;
const H4_MS = 4 * 3_600_000;
const LATE_AFTER_MS = 45 * 60_000;
const OFFLINE_AFTER_MS = 3 * 3_600_000;
const fmtClock = (ms) => new Date(ms).toLocaleTimeString("fr-FR", { timeZone: TZ, hour: "2-digit", minute: "2-digit" });
const fmtIn = (ms) => {
  const m = Math.max(0, Math.round(ms / 60_000));
  return m < 60 ? `dans ${m} min` : `dans ${Math.floor(m / 60)} h ${String(m % 60).padStart(2, "0")}`;
};

function renderSystem(t) {
  const now = Date.now();
  const run = t?.lastRun || {};
  const at = Number(run.at) || 0;
  const age = at ? now - at : Infinity;
  const errors = Array.isArray(run.errors) ? run.errors.length : 0;
  const [label, cls, sub] = !at ? ["En attente", "warn", "aucun passage enregistré"]
    : age > OFFLINE_AFTER_MS ? ["Hors ligne", "bad", "aucun passage depuis plus de 3 h"]
    : age > LATE_AFTER_MS ? ["En retard", "warn", "au moins 3 passages manqués"]
    : run.status !== "ok" ? ["Dégradé", "warn", `${errors} erreur(s) de données`]
    : ["OK", "ok", "données Binance reçues"];
  $("sy-health").textContent = label;
  $("sy-health").className = `stat-value ${cls}`;
  $("sy-health-sub").textContent = sub;
  $("sy-last").textContent = at ? fmtClock(at) : "—";
  $("sy-last-sub").textContent = at ? fmtAgo(at) : "—";
  const next = Math.max(Math.floor(now / SCAN_EVERY_MS) + 1, at ? Math.floor(at / SCAN_EVERY_MS) + 1 : 0) * SCAN_EVERY_MS;
  $("sy-next").textContent = `~${fmtClock(next)}`;
  const bar = (Math.floor(now / H4_MS) + 1) * H4_MS;
  $("sy-bar").textContent = fmtClock(bar);
  $("sy-bar-sub").textContent = `${fmtIn(bar - now)} · décisions à chaque clôture`;
}

// Last 4H candles with the levels that matter for this crypto (all values are coerced to numbers).
function miniChart(w, pos, p, marketOnly = false) {
  const rows = (Array.isArray(w?.candles) ? w.candles : [])
    .map(r => Array.isArray(r) ? r.slice(0, 5).map(Number) : [])
    .filter(r => r.length === 5 && r.every(Number.isFinite));
  if (rows.length < 2) return "";
  const W = 360, H = 150, PAD = 6, n = rows.length;
  const step = (W - 2 * PAD) / n;
  const channel = Math.min(n, Number(p.channelBars) + 1 || n);
  const entryIdx = pos ? Math.max(0, rows.findIndex(r => r[0] >= Number(pos.entryTime))) : 0;
  const levels = (marketOnly ? [] : pos
    ? [[pos.entryPrice, "lvl-entry", entryIdx], [pos.stop, "lvl-stop", entryIdx], [pos.trailLevel, "lvl-trail", entryIdx], [pos.target, "lvl-target", entryIdx]]
    : [[w.channelHigh, "lvl-trail", n - channel], [w.channelLow, "lvl-stop", n - channel]])
    .map(([v, cls, from]) => [Number(v), cls, from]).filter(([v]) => v != null && Number.isFinite(v) && v > 0);
  const vals = rows.flatMap(r => [r[2], r[3]]).concat(levels.map(l => l[0]));
  const lo = Math.min(...vals), hi = Math.max(...vals), span = hi - lo || 1;
  const y = v => (PAD + (hi - v) / span * (H - 2 * PAD)).toFixed(1);
  const x = i => PAD + i * step + step / 2;
  const bodyW = Math.max(1, step * 0.6).toFixed(1);
  const candles = rows.map(([, o, h, l, c], i) => {
    const cls = c >= o ? "candle-up" : "candle-down";
    const top = y(Math.max(o, c)), bot = y(Math.min(o, c));
    return `<line class="${cls}" x1="${x(i).toFixed(1)}" x2="${x(i).toFixed(1)}" y1="${y(h)}" y2="${y(l)}"/>`
      + `<rect class="${cls}" x="${(x(i) - bodyW / 2).toFixed(1)}" y="${top}" width="${bodyW}" height="${Math.max(1, bot - top).toFixed(1)}"/>`;
  }).join("");
  const lines = levels.map(([v, cls, from]) =>
    `<line class="${cls}" x1="${(PAD + from * step).toFixed(1)}" x2="${W - PAD}" y1="${y(v)}" y2="${y(v)}"/>`).join("");
  const legend = marketOnly ? "" : pos
    ? `<span class="lg-entry">entrée</span><span class="lg-stop">stop</span>${pos.trailLevel != null ? '<span class="lg-trail">sortie suiveuse</span>' : ''}${pos.target != null ? '<span class="lg-target">objectif</span>' : ''}`
    : `<span class="lg-trail">seuil d’achat</span><span class="lg-stop">seuil de vente</span>`;
  return `<svg class="mini-chart" viewBox="0 0 ${W} ${H}" preserveAspectRatio="none" role="img" aria-label="Bougies 4H">${candles}${lines}</svg>
    <div class="mini-legend">${n} bougies 4H${legend ? ` · ${legend}` : ""}</div>`;
}
const levelNote = (level, price, dir, allowed) => {
  if (!allowed) return "bloqué par le filtre tendance";
  const gap = pctFrom(level, price);
  if (gap == null) return "—";
  return dir * gap <= 0 ? "cours déjà au-delà : à confirmer à la clôture" : `${fmtSigned(gap, 2, " %")} du cours`;
};

function trendCard(sym, t, p) {
  const w = (t.watch && typeof t.watch === "object" ? t.watch[sym] : null) || null;
  const pos = (Array.isArray(t.positions) ? t.positions : []).find(x => x.symbol === sym);
  const pend = (Array.isArray(t.pending) ? t.pending : []).find(x => x.symbol === sym);
  const lastEval = (Array.isArray(t.evaluations) ? t.evaluations : []).filter(e => e.symbol === sym).slice(-1)[0];
  const equity = Number(t.equity);
  const name = escapeHtml(String(sym).replace(/USDT$/, ""));
  const price = pos ? pos.markPrice : w?.price;
  let badge, badgeCls, body;
  if (pos) {
    const side = pos.side === "LONG" ? 1 : -1;
    const pnl = Number(pos.stake) * Number(pos.unrealizedR) - Number(pos.fundingPaid || 0);
    badge = `${sideWord(pos.side)} en cours`;
    badgeCls = side > 0 ? "long" : "short";
    body = `<div class="trade-levels">
        <div class="trade-level entry"><span>Entrée</span><strong>${fmtPrice(pos.entryPrice)}</strong>
          <small>${fmtTime(pos.entryTime)} · cours ${fmtPrice(pos.markPrice)} (${fmtSigned(side * pctFrom(pos.markPrice, pos.entryPrice), 2, " %")})</small></div>
        <div class="trade-level sl"><span>Stop loss</span><strong>${fmtPrice(pos.stop)}</strong>
          <small>${fmtSigned(pctFrom(pos.stop, pos.entryPrice), 2, " %")} depuis l’entrée</small></div>
        <div class="trade-level tp"><span>Sortie suiveuse (pas de TP fixe)</span><strong>${fmtPrice(pos.trailLevel)}</strong>
          <small>${pos.trailLevel == null ? "calculée à la prochaine clôture" : `si clôture 4H ${side > 0 ? "sous" : "au-dessus de"} ce niveau`}</small></div>
      </div>
      <div class="setup-foot"><span>Risque si stop</span><strong>${fmtEur(pos.stake)} (${Number(p.riskPct)} %)</strong></div>
      <div class="setup-foot"><span>Taille · levier</span><strong>${fmtEur(pos.notional)} · ${fmtLev(equity > 0 ? Number(pos.notional) / equity : null)}</strong></div>
      <div class="setup-foot"><span>Résultat latent</span><strong>${fmtSigned(pos.unrealizedR)}R · ${fmtEur(pnl)}</strong></div>
      <p class="setup-explanation">Financement payé : ${fmtEur(pos.fundingPaid)}. Le trade reste ouvert tant que la tendance tient ; il n’y a pas d’objectif fixe.</p>`;
  } else if (pend) {
    badge = `${sideWord(pend.side)} à l’ouverture`;
    badgeCls = "wait";
    body = `<p class="setup-explanation">Cassure ${pend.side === "LONG" ? "haussière" : "baissière"} validée à la clôture de
      ${fmtTime(Number(pend.signalClose) + 1)} : entrée à l’ouverture de la bougie suivante, stop à ${fmtPrice(pend.riskPerUnit)} du prix d’entrée,
      risque ${fmtEur(pend.stake)}.</p>`;
  } else if (!w) {
    badge = "En attente"; badgeCls = "";
    body = `<p class="setup-explanation">Données disponibles au prochain passage du moteur.</p>`;
  } else {
    badge = "Pas de trade"; badgeCls = "";
    const longOk = w.trendSide !== "SHORT", shortOk = w.trendSide !== "LONG";
    const why = [`Aucune cassure exploitable : il faut une clôture 4H hors du canal des ${Number(p.channelBars)} dernières bougies.`];
    if (w.trendSide) {
      why.push(`${escapeHtml(p.trendSymbol)} est ${w.trendSide === "LONG" ? "au-dessus" : "en dessous"} de sa moyenne ${Number(p.trendEma)} : ${w.trendSide === "LONG" ? "seuls les achats sont autorisés" : "seules les ventes sont autorisées"}.`);
    }
    if (w.relVolume != null) {
      why.push(`Il faudra aussi un volume supérieur à ${Number(p.volumeMultiple)}× la moyenne (dernière bougie : ${Number(w.relVolume).toFixed(2)}×).`);
    }
    const rate = Number(w.fundingRate);
    if (w.fundingRate != null && Math.abs(rate) >= Number(p.maxFundingRate)) {
      why.push(`Financement déjà saturé côté ${rate > 0 ? "achat" : "vente"}.`);
    }
    if (Number(t.stats?.openPositions ?? 0) + (Array.isArray(t.pending) ? t.pending.length : 0) >= Number(p.maxPositions)) {
      why.push("Nombre maximal de positions atteint.");
    }
    if (lastEval) {
      const reasons = Array.isArray(lastEval.reasons) ? lastEval.reasons : [];
      why.push(`Dernière cassure (${sideWord(lastEval.side)}, ${fmtTime(lastEval.barClose)}) ${lastEval.taken ? "prise" : `écartée : ${escapeHtml(reasons.join(", "))}`}.`);
    }
    const stopPct = w.stopDistance && w.price ? 100 * Number(w.stopDistance) / Number(w.price) : null;
    body = `<div class="trade-levels">
        <div class="trade-level tp"><span>Achat si clôture 4H &gt;</span><strong>${fmtPrice(w.channelHigh)}</strong>
          <small>${levelNote(w.channelHigh, w.price, 1, longOk)}</small></div>
        <div class="trade-level sl"><span>Vente si clôture 4H &lt;</span><strong>${fmtPrice(w.channelLow)}</strong>
          <small>${levelNote(w.channelLow, w.price, -1, shortOk)}</small></div>
      </div>
      <div class="setup-foot"><span>Si trade maintenant : stop</span><strong>${stopPct == null ? "—" : `±${stopPct.toFixed(2)} %`}</strong></div>
      <div class="setup-foot"><span>Risque · taille · levier</span><strong>${fmtEur(w.plannedStake)} · ${fmtEur(w.plannedNotional)} · ${fmtLev(w.plannedLeverage)}</strong></div>
      <p class="setup-explanation">${why.join(" ")}</p>`;
  }
  return `<article class="card setup-card">
      <div class="setup-title-row"><h3>${name} <span class="muted small">${fmtPrice(price)}</span></h3>
        <span class="setup-state ${badgeCls}">${escapeHtml(badge)}</span></div>
      ${miniChart(w, pos, p)}
      ${body}
    </article>`;
}

function renderTrend() {
  const t = state.trend;
  const notice = $("trend-notice");
  renderSystem(t);
  if (!t || !t.version) {
    notice.textContent = "La simulation démarrera au prochain scan : aucune donnée pour le moment.";
    notice.classList.remove("hidden");
    return;
  }
  const p = t.params || {};
  const s = t.stats || {};
  const run = t.lastRun || {};
  const errors = Array.isArray(run.errors) ? run.errors : [];
  notice.textContent = errors.length ? `Dernier passage dégradé : ${errors.join(" · ")}` : "";
  notice.classList.toggle("hidden", !errors.length);
  $("trend-updated").textContent = `mis à jour ${fmtAgo(t.generatedAt)}`;
  $("trend-subtitle").textContent = `Capital fictif de départ ${fmtEur(t.startCapital)} · risque ${Number(p.riskPct)} % par trade · aucun ordre réel n’est passé.`;
  $("tr-equity").textContent = fmtEur(s.equityMarked);
  $("tr-equity-sub").textContent = `${fmtSigned(s.returnPct, 2, " %")} · réalisé ${fmtEur(t.equity)}`;
  $("tr-open").textContent = `${Number(s.openPositions ?? 0)} / ${Number(p.maxPositions ?? 0)}`;
  $("tr-open-sub").textContent = s.exposure != null ? `exposition ${Number(s.exposure).toFixed(2)}× le capital` : "—";
  $("tr-trades").textContent = String(Number(s.trades ?? 0));
  $("tr-trades-sub").textContent = s.trades
    ? `${Math.round(100 * Number(s.winRate))} % gagnants · ${fmtSigned(s.avgR)}R en moyenne` : "aucun pour le moment";
  $("tr-dd").textContent = `${Number(s.maxDrawdownPct ?? 0).toFixed(1)} %`;
  $("tr-started").textContent = `démarrée le ${fmtTime(t.startedAt)}`;

  const symbols = Array.isArray(p.symbols) ? p.symbols : [];
  $("trend-cryptos-grid").innerHTML = symbols.map(sym => trendCard(sym, t, p)).join("");

  const trades = (Array.isArray(t.trades) ? t.trades : []).slice().reverse();
  $("trend-trades-empty").classList.toggle("hidden", trades.length > 0);
  document.querySelector("#trend-trades-table tbody").innerHTML = trades.slice(0, 300).map(tr => `<tr>
      <td>${fmtTime(tr.exitTime)}</td>
      <td><b>${escapeHtml(tr.symbol)}</b></td>
      <td class="${sideClass(tr.side)}">${escapeHtml(sideWord(tr.side))}</td>
      <td>${fmtPrice(tr.entryPrice)}</td>
      <td>${fmtPrice(tr.exitPrice)}</td>
      <td>${escapeHtml(EXIT_LABELS[tr.exitReason] || tr.exitReason)}</td>
      <td>${fmtDur(Number(tr.exitTime) - Number(tr.entryTime))}</td>
      <td>${fmtSigned(tr.rNet)}R</td>
      <td>${fmtEur(tr.pnl)}</td>
      <td>${fmtEur(tr.equityAfter)}</td>
    </tr>`).join("");

  const evals = (Array.isArray(t.evaluations) ? t.evaluations : []).slice().reverse();
  $("trend-evaluations-empty").classList.toggle("hidden", evals.length > 0);
  document.querySelector("#trend-evaluations-table tbody").innerHTML = evals.slice(0, 300).map(e => {
    const reasons = Array.isArray(e.reasons) ? e.reasons : [];
    return `<tr>
      <td>${fmtTime(e.barClose)}</td>
      <td><b>${escapeHtml(e.symbol)}</b></td>
      <td class="${sideClass(e.side)}">${escapeHtml(sideWord(e.side))}</td>
      <td>${fmtPrice(e.close)}</td>
      <td>${e.relVolume != null ? `${Number(e.relVolume).toFixed(2)}×` : "—"}</td>
      <td>${e.trendAligned == null ? "—" : (e.trendAligned ? "dans le sens" : "contre")}</td>
      <td>${e.taken ? "<b>Prise</b>" : escapeHtml(`Écartée : ${reasons.join(", ")}`)}</td>
      <td>${shadowCell(e.shadow)}</td>
    </tr>`;
  }).join("");
  const ss = t.shadowStats || {};
  const line = (label, g) => g && g.count
    ? `${label} : ${Number(g.count)} (${Number(g.closed)} terminée(s)${g.closed ? `, ${Number(g.wins)} gagnante(s), moyenne ${fmtSigned(g.avgR)}R, total ${fmtSigned(g.totalR)}R` : ""})`
    : `${label} : aucune`;
  $("trend-shadow-summary").textContent = `${line("Cassures prises", ss.taken)} · ${line("Cassures écartées", ss.rejected)}. `
    + "Résultats en R après frais, hors financement.";

  const symbolList = symbols.length ? symbols.map(escapeHtml).join(", ") : "—";
  $("trend-rules-list").innerHTML = [
    `Cryptos suivies : ${symbolList}.`,
    `Signal : une bougie 4H clôture au-dessus du plus haut (achat) ou sous le plus bas (vente) des ${Number(p.channelBars)} bougies précédentes.`,
    `Filtre 1 : uniquement dans le sens de ${escapeHtml(p.trendSymbol)} par rapport à sa moyenne mobile ${Number(p.trendEma)} en 4H.`,
    `Filtre 2 : volume de la bougie de signal supérieur à ${Number(p.volumeMultiple)} × la moyenne des ${Number(p.volumeLookback)} précédentes.`,
    `Filtre 3 : pas d’entrée si le financement dépasse ${(Number(p.maxFundingRate) * 100).toFixed(3)} % par 8 h dans le sens du trade.`,
    `Entrée à l’ouverture de la bougie suivante, stop initial à ${Number(p.stopAtr)} × ATR(${Number(p.atrPeriod)}).`,
    `Sortie : clôture 4H sous le plus bas (achat) ou au-dessus du plus haut (vente) des ${Number(p.trailBars)} dernières bougies.`,
    `Taille : ${Number(p.riskPct)} % du capital perdu si le stop est touché · ${Number(p.maxPositions)} positions maximum · exposition limitée à ${Number(p.maxLeverage)}× le capital.`,
    `Coûts simulés : frais ${Number(p.takerFeePct)} % et glissement ${Number(p.slippagePct)} % par ordre, financement des contrats perpétuels.`,
  ].map(line => `<li>${line}</li>`).join("");
}

/* ------------------------------------------- 4H + renfort 1H (second portfolio) */
const combo = { state: null };
const BOOK_LABELS = { "4h": "4H", "1h": "renfort 1H" };
const asList = (v) => Array.isArray(v) ? v : [];

function selectTab(name) {
  for (const tab of ["main", "combo", "opti", "binance", "ai"]) {
    const on = tab === name;
    $(`view-${tab}`).classList.toggle("hidden", !on);
    $(`tab-${tab}`).classList.toggle("active", on);
    $(`tab-${tab}`).setAttribute("aria-selected", String(on));
  }
}

async function refreshCombo() {
  combo.state = await loadJSON("trend-opti-atr15-paper.json").catch(() => null);
  renderCombo();
}

function positionLine(label, pos) {
  const side = pos.side === "LONG" ? 1 : -1;
  return `<p><b>${label}</b> : <b class="${sideClass(pos.side)}">${escapeHtml(sideWord(pos.side))}</b> depuis ${fmtTime(pos.entryTime)}
    \u00e0 ${fmtPrice(pos.entryPrice)} \u00b7 stop ${fmtPrice(pos.stop)} \u00b7 sortie suiveuse ${fmtPrice(pos.trailLevel)}
    \u00b7 cours ${fmtPrice(pos.markPrice)} (${fmtSigned(side * pctFrom(pos.markPrice, pos.entryPrice), 2, " %")})
    \u00b7 <b>${fmtSigned(pos.unrealizedR)}R</b> \u00b7 risque ${fmtEur(pos.stake)}</p>`;
}

function comboCard(sym, b4, b1) {
  const w4 = b4.watch?.[sym] || null;
  const w1 = b1.watch?.[sym] || null;
  const p4 = asList(b4.positions).find(x => x.symbol === sym);
  const p1 = asList(b1.positions).find(x => x.symbol === sym);
  const name = escapeHtml(String(sym).replace(/USDT$/, ""));
  const lines = [];
  lines.push(p4 ? positionLine("Position 4H", p4)
    : `<p><b>Position 4H</b> : aucune${w4 ? ` \u00b7 achat si cl\u00f4ture 4H &gt; ${fmtPrice(w4.channelHigh)}, vente si &lt; ${fmtPrice(w4.channelLow)}` : ""}</p>`);
  if (p1) lines.push(positionLine("Renfort 1H", p1));
  else if (p4 && w1) lines.push(`<p><b>Renfort 1H</b> : en attente d\u2019une cl\u00f4ture 1H ${p4.side === "LONG"
    ? `au-dessus de ${fmtPrice(w1.channelHigh)}` : `sous ${fmtPrice(w1.channelLow)}`} (plus ${p4.side === "LONG" ? "haut" : "bas"} des 160 derni\u00e8res bougies 1H, avec les 3 filtres)</p>`);
  else lines.push("<p><b>Renfort 1H</b> : possible seulement pendant une position 4H, dans le m\u00eame sens.</p>");
  const badge = p4 && p1 ? ["4H + renfort", p4.side === "LONG" ? "long" : "short"]
    : p4 ? [`${sideWord(p4.side)} 4H`, p4.side === "LONG" ? "long" : "short"] : ["Pas de trade", ""];
  return `<article class="card setup-card">
      <div class="setup-title-row"><h3>${name} <span class="muted small">${fmtPrice(w4?.price)}</span></h3>
        <span class="setup-state ${badge[1]}">${escapeHtml(badge[0])}</span></div>
      ${w4 ? miniChart(w4, p4, b4.params || {}) : ""}
      <div class="small">${lines.join("")}</div>
    </article>`;
}

function renderCombo() {
  const c = combo.state;
  const notice = $("cb-notice");
  if (!c || !c.version) {
    notice.textContent = c
      ? "Simulation non démarrée : le capital initial prévu est de 500 €. Les données apparaîtront après déploiement et premier passage réussi."
      : "Données 1,5 ATR indisponibles : impossible de vérifier si la simulation a démarré.";
    notice.classList.remove("hidden");
    $("cb-subtitle").textContent = c
      ? "Capital initial prévu : 500 € fictifs · simulation indépendante · aucun ordre Binance."
      : "Simulation indépendante · état indisponible · aucun ordre Binance.";
    for (const id of ["cb-equity", "cb-equity-sub", "cb-open", "cb-open-sub", "cb-trades", "cb-trades-sub", "cb-dd", "cb-started"]) {
      $(id).textContent = "—";
    }
    for (const selector of ["#cb-trades-table tbody", "#cb-evaluations-table tbody"]) {
      document.querySelector(selector).innerHTML = "";
    }
    $("cb-trades-empty").classList.add("hidden");
    $("cb-evaluations-empty").classList.add("hidden");
    $("cb-shadow-summary").textContent = "";
    $("cb-rules-list").innerHTML = "";
    const ref = opti.state;
    const book = ref?.book4h || {};
    const symbols = asList(book.params?.symbols);
    $("cb-grid").innerHTML = symbols.map(sym => {
      const watch = book.watch?.[sym];
      if (!watch) return "";
      return `<article class="card setup-card"><h3>${escapeHtml(String(sym).replace(/USDT$/, ""))}</h3>
        ${miniChart(watch, null, book.params, true)}
        <p class="small muted">Marché 4H issu du 2 ATR (${fmtTime(ref.generatedAt)}) · aucune position 1,5 ATR affichée.</p></article>`;
    }).join("");
    $("cb-market-notice").textContent = symbols.length
      ? "En attente des données 1,5 ATR : graphiques de marché issus du 2 ATR, sans ses positions ni ses niveaux."
      : "Graphiques indisponibles : données de marché du 2 ATR absentes.";
    return;
  }
  $("cb-market-notice").textContent = "";
  const b4 = c.book4h || {}, b1 = c.book1h || {};
  const p = c.params || {};
  const s = c.stats || {};
  const s4 = b4.stats || {}, s1 = b1.stats || {};
  const errors = asList(c.lastRun?.errors);
  notice.textContent = errors.length ? `Dernier passage d\u00e9grad\u00e9 : ${errors.join(" \u00b7 ")}` : "";
  notice.classList.toggle("hidden", !errors.length);
  $("cb-subtitle").textContent = `Capital fictif de d\u00e9part ${fmtEur(c.startCapital)} \u00b7 risque ${Number(p.risk4hPct)} % par trade 4H`
    + ` et ${Number(p.risk1hPct)} % par renfort 1H \u00b7 stop 1,5 ATR \u00b7 renfort = \u00bd place \u00b7 aucune ex\u00e9cution Binance.`;
  $("cb-equity").textContent = fmtEur(s.equityMarked);
  const baseline = Number(c.comparison?.referenceStartEquity);
  const reference = Number(opti.state?.stats?.equityMarked);
  const refReturn = baseline > 0 && reference > 0 ? 100 * (reference / baseline - 1) : null;
  $("cb-equity-sub").textContent = `${fmtSigned(s.returnPct, 2, " %")}${refReturn == null ? "" : ` · 2 ATR depuis ce départ : ${fmtSigned(refReturn, 2, " %")}`}`;
  $("cb-open").textContent = `${Number(s4.openPositions ?? 0)} 4H \u00b7 ${Number(s1.openPositions ?? 0)} 1H`;
  $("cb-open-sub").textContent = s.exposure != null ? `exposition ${Number(s.exposure).toFixed(2)}\u00d7 le capital` : "\u2014";
  $("cb-trades").textContent = `${Number(s4.trades ?? 0)} 4H \u00b7 ${Number(s1.trades ?? 0)} 1H`;
  const wr = (x) => x.trades ? `${Math.round(100 * Number(x.winRate))} % gagnants, ${fmtSigned(x.avgR)}R` : "aucun";
  $("cb-trades-sub").textContent = `4H : ${wr(s4)} \u00b7 1H : ${wr(s1)}`;
  $("cb-dd").textContent = `${Number(s.maxDrawdownPct ?? 0).toFixed(1)} %`;
  $("cb-started").textContent = `d\u00e9marr\u00e9 le ${fmtTime(c.startedAt)}`;

  const symbols = asList(b4.params?.symbols);
  $("cb-grid").innerHTML = symbols.map(sym => comboCard(sym, b4, b1)).join("");

  const trades = [...asList(b4.trades).map(t => ({ ...t, frame: "4h" })), ...asList(b1.trades).map(t => ({ ...t, frame: "1h" }))]
    .sort((x, y) => Number(y.exitTime) - Number(x.exitTime));
  $("cb-trades-empty").classList.toggle("hidden", trades.length > 0);
  document.querySelector("#cb-trades-table tbody").innerHTML = trades.slice(0, 300).map(tr => `<tr>
      <td>${fmtTime(tr.exitTime)}</td>
      <td>${BOOK_LABELS[tr.frame]}</td>
      <td><b>${escapeHtml(tr.symbol)}</b></td>
      <td class="${sideClass(tr.side)}">${escapeHtml(sideWord(tr.side))}</td>
      <td>${fmtPrice(tr.entryPrice)}</td>
      <td>${fmtPrice(tr.exitPrice)}</td>
      <td>${escapeHtml(EXIT_LABELS[tr.exitReason] || tr.exitReason)}</td>
      <td>${fmtDur(Number(tr.exitTime) - Number(tr.entryTime))}</td>
      <td>${fmtSigned(tr.rNet)}R</td>
      <td>${fmtEur(tr.pnl)}</td>
    </tr>`).join("");

  const evals = [...asList(b4.evaluations).map(e => ({ ...e, frame: "4h" })), ...asList(b1.evaluations).map(e => ({ ...e, frame: "1h" }))]
    .sort((x, y) => Number(y.barClose) - Number(x.barClose));
  $("cb-evaluations-empty").classList.toggle("hidden", evals.length > 0);
  document.querySelector("#cb-evaluations-table tbody").innerHTML = evals.slice(0, 300).map(e => `<tr>
      <td>${fmtTime(e.barClose)}</td>
      <td>${BOOK_LABELS[e.frame]}</td>
      <td><b>${escapeHtml(e.symbol)}</b></td>
      <td class="${sideClass(e.side)}">${escapeHtml(sideWord(e.side))}</td>
      <td>${fmtPrice(e.close)}</td>
      <td>${e.relVolume != null ? `${Number(e.relVolume).toFixed(2)}\u00d7` : "\u2014"}</td>
      <td>${e.taken ? "<b>Prise</b>" : escapeHtml(`\u00c9cart\u00e9e : ${asList(e.reasons).join(", ")}`)}</td>
      <td>${shadowCell(e.shadow)}</td>
    </tr>`).join("");
  const line = (label, g) => g && g.count
    ? `${label} : ${Number(g.count)} (${Number(g.closed)} termin\u00e9e(s)${g.closed ? `, moyenne ${fmtSigned(g.avgR)}R, total ${fmtSigned(g.totalR)}R` : ""})`
    : `${label} : aucune`;
  $("cb-shadow-summary").textContent = [["4H", b4], ["1H", b1]].map(([f, b]) =>
    `${f} \u2014 ${line("prises", b.shadowStats?.taken)} \u00b7 ${line("\u00e9cart\u00e9es", b.shadowStats?.rejected)}`).join(" | ")
    + ". R\u00e9sultats en R apr\u00e8s frais, hors financement.";

  const bp = b4.params || {};
  $("cb-rules-list").innerHTML = [
    `Livre 4H : canal ${Number(bp.channelBars)}, sortie suiveuse ${Number(bp.trailBars)}, stop ${Number(bp.stopAtr)} \u00d7 ATR, filtre BTC EMA ${Number(p.trendEma)}, volume et financement ; risque ${Number(p.risk4hPct)} % par trade.`,
    `Renfort 1H : cl\u00f4ture 1H au-del\u00e0 du plus haut / plus bas des ${Number(p.h1ChannelBars)} bougies 1H, avec les m\u00eames 3 filtres (tendance BTC lue en 4H), uniquement pendant une position 4H ouverte dans le m\u00eame sens, risque ${Number(p.risk1hPct)} % par trade.`,
    `Renfort 1H : stop ${Number(p.h1StopAtr)} \u00d7 ATR 1H, sortie suiveuse sur les ${Number(p.h1TrailBars)} derni\u00e8res bougies 1H.`,
    `Maximum ${Number(p.maxSameSide)} places par sens ; un renfort occupe ${Number(p.h1SlotWeight)} place. Capital fictif ${fmtEur(c.startCapital)} ; frais, glissement et financement simul\u00e9s.`,
  ].map(x => `<li>${x}</li>`).join("");
}

$("tab-main").addEventListener("click", () => selectTab("main"));
$("tab-combo").addEventListener("click", () => selectTab("combo"));

/* ------------------------------------------- 4H + 1H optimisé (third portfolio) */
const opti = { state: null };

async function refreshOpti() {
  opti.state = await loadJSON("trend-opti-paper.json").catch(() => null);
  opti.exec = await loadJSON("execution-testnet.json").catch(() => null);
  renderOpti();
  renderCombo();
  renderExec();
}

const EXEC_STATUS = { ok: "OK", degraded: "Dégradé", error: "Erreur", "not-configured": "Non configuré" };
const EXEC_REASONS = { STOP: "Stop (simu)", TRAIL: "Sortie suiveuse", STOP_BINANCE: "Stop Binance",
  STOP_REJECTED: "Stop refusé", SIM_CLOSED: "Fermé par la simu" };

function renderExec() {
  const x = opti.exec;
  if (!x || !x.version) {
    $("ex-status").textContent = "En attente";
    $("ex-status-sub").textContent = "démarre au prochain passage du moteur";
    $("ex-positions-grid").innerHTML = "";
    $("ex-cards-empty").classList.add("hidden");
    $("ex-freshness").textContent = "Positions indisponibles : aucun relevé Binance.";
    return;
  }
  const s = x.stats || {}, run = x.lastRun || {};
  const stale = !run.at || Date.now() - Number(run.at) > LATE_AFTER_MS;
  $("ex-freshness").textContent = `${stale ? "Attention : relevé ancien ou absent. " : ""}`
    + `Dernier relevé ${fmtTime(run.at)} · actualisation prévue toutes les 15 min, après un passage réussi · pas de temps réel.`;
  const errors = asList(run.errors);
  $("ex-status").textContent = EXEC_STATUS[run.status] || String(run.status ?? "—");
  $("ex-status-sub").textContent = `${fmtAgo(run.at)}${errors.length ? ` · ${errors.join(" · ")}` : ""}`;
  $("ex-subtitle").textContent = `Copie des trades de l’optimisé 2 ATR (taille ×${Number(x.scale)}) sur le compte de démonstration Binance`
    + ` (fonds fictifs) depuis le ${fmtTime(x.startedAt)}${x.account ? ` · solde test ${fmtPrice(x.account.balanceUsdt)} USDT` : ""}.`;
  $("ex-open").textContent = String(Number(s.open ?? 0));
  $("ex-open-sub").textContent = `${Number(s.closed ?? 0)} clôturées · ${Number(s.skipped ?? 0)} non copiées`;
  $("ex-delta").textContent = s.avgDeltaR == null ? "—" : `${fmtSigned(s.avgDeltaR)}R`;
  $("ex-delta-sub").textContent = s.avgEntryGapPct == null ? "—"
    : `écart entrée ${fmtSigned(s.avgEntryGapPct, 3, " %")} · sortie ${fmtSigned(s.avgExitGapPct, 3, " %")} (positif = défavorable)`;
  const feesKnown = asList(x.legs).every(l => l.entryFeesUsdt != null);
  $("ex-fees").textContent = `${fmtPrice(feesKnown ? s.feesUsdt : null)} USDT`;
  $("ex-latent").textContent = `${fmtSigned(s.latentPnlUsdt, 2)} USDT`;
  $("ex-realized").textContent = `${fmtSigned(s.realizedPnlUsdt, 2)} USDT`;
  $("ex-anomalies").textContent = `${Number(s.anomalies ?? 0)} anomalie(s)`;
  const rows = asList(x.closed).slice().reverse().slice(0, 50).map(l => `<tr>
      <td>${fmtTime(l.closedAt)}</td><td>${escapeHtml(l.book)}</td><td>${escapeHtml(l.symbol)}</td>
      <td class="${sideClass(l.side)}">${escapeHtml(sideWord(l.side))}</td>
      <td>${fmtPrice(l.simEntry)} / ${fmtPrice(l.entryFill)}</td>
      <td>${fmtPrice(l.simExit)} / ${fmtPrice(l.exitFill)}${l.exitEstimated ? " (estimé)" : ""}</td>
      <td>${escapeHtml(EXEC_REASONS[l.exitReason] || l.exitReason || (l.status === "skipped" ? "Non copié" : "—"))}</td>
      <td>${l.rSim == null ? "—" : `${fmtSigned(l.rSim)}R`}</td><td>${l.rReal == null ? "—" : `${fmtSigned(l.rReal)}R`}</td>
      <td class="small">${escapeHtml([l.reason, ...asList(l.anomalies)].filter(Boolean).join(" · "))}</td></tr>`);
  document.querySelector("#ex-table tbody").innerHTML = rows.join("");
  $("ex-empty").classList.toggle("hidden", rows.length > 0);
  const cards = [];
  const open = asList(x.legs).map(l => {
    const book = opti.state?.[`book${l.book}`];
    const sim = asList(book?.positions).find(p => `${l.book}-${p.id}` === l.id);
    const valuation = l.valuation;
    const side = l.side === "LONG" ? 1 : -1;
    const simPnl = sim?.markPrice != null && sim.entryPrice != null && sim.qty != null
      ? side * (Number(sim.markPrice) - Number(sim.entryPrice)) * Number(sim.qty) : null;
    const simR = simPnl != null && Number(sim.riskPerUnit) * Number(sim.qty) > 0
      ? simPnl / (Number(sim.riskPerUnit) * Number(sim.qty)) : null;
    const deltaR = valuation?.rGross != null && simR != null ? Number(valuation.rGross) - simR : null;
    const notional = valuation?.markPrice != null ? Number(valuation.markPrice) * Number(l.qty) : null;
    cards.push(`<article class="card setup-card">
      <div class="setup-title-row"><h3>${escapeHtml(l.symbol)}</h3>
        <span class="setup-state ${l.side === "LONG" ? "long" : "short"}">${escapeHtml(sideWord(l.side))} · ${escapeHtml(BOOK_LABELS[l.book] || l.book)}</span></div>
      <p class="small muted">Ouverte le ${fmtTime(l.openedAt)} · quantité ${fmtPrice(l.qty)}</p>
      <div class="stat-value ${valuation?.pnlUsdt > 0 ? "ok" : valuation?.pnlUsdt < 0 ? "bad" : ""}">${fmtSigned(valuation?.pnlUsdt)} USDT</div>
      <p class="small">Gain latent brut ${valuation?.estimated ? "(estimé) " : ""}· ${fmtSigned(valuation?.rGross)} R · hors frais et financement</p>
      <div class="trade-levels">
        <div class="trade-level"><span>Entrée Binance</span><strong>${fmtPrice(l.entryFill)}</strong></div>
        <div class="trade-level"><span>Cours Binance</span><strong>${fmtPrice(valuation?.markPrice)}</strong></div>
        <div class="trade-level sl"><span>SL Binance confirmé</span><strong>${fmtPrice(l.stopSnapshot?.triggerPrice)}</strong><small>Relevé ${fmtTime(l.stopSnapshot?.at)}</small></div>
        <div class="trade-level"><span>Sortie suiveuse simulée</span><strong>${fmtPrice(sim?.trailLevel)}</strong><small>Pas un ordre Binance</small></div>
      </div>
      <p class="small">Valeur position : ${fmtPrice(notional)} USDT · levier Binance : ${fmtLev(valuation?.leverage)}</p>
      <p class="small">Marge ${valuation?.sharedSymbol ? "du symbole (partagée)" : ""} : ${fmtPrice(valuation?.marginUsdt)} USDT
        · liquidation ${valuation?.sharedSymbol ? "du symbole" : ""} : ${fmtPrice(valuation?.liquidationPrice > 0 ? valuation.liquidationPrice : null)}</p>
      <p class="small">Commission d'entrée : ${fmtPrice(l.entryFeesUsdt)} USDT · SL simulé : ${fmtPrice(l.simStop)}</p>
      <p class="small">Simulation : ${fmtSigned(simPnl)} USDT / ${fmtSigned(simR)} R · écart Binance − simu : ${fmtSigned(deltaR)} R</p>
      <p class="small muted">Relevé Binance ${fmtTime(valuation?.at)} · simulation ${sim ? fmtTime(opti.state?.generatedAt) : "—"}.</p>
      ${asList(l.anomalies).length ? `<p class="small">${escapeHtml(asList(l.anomalies).join(" · "))}</p>` : ""}
    </article>`);
    return `<tr>
      <td>${fmtTime(l.openedAt)}</td><td>${escapeHtml(l.book)}</td><td>${escapeHtml(l.symbol)}</td>
      <td class="${sideClass(l.side)}">${escapeHtml(sideWord(l.side))}</td><td>${fmtPrice(l.qty)}</td>
      <td>${fmtPrice(l.simEntry)} / ${fmtPrice(l.entryFill)}</td><td>${fmtPrice(l.simStop)}</td>
      <td>${fmtPrice(sim?.trailLevel)}</td><td>${fmtPrice(sim?.markPrice)} / ${fmtPrice(valuation?.markPrice)}</td>
      <td>${fmtSigned(simPnl)} / ${fmtSigned(valuation?.pnlUsdt)}${valuation?.estimated ? " (estimé)" : ""}</td>
      <td>${fmtSigned(simR)} / ${fmtSigned(valuation?.rGross)}</td><td>${fmtSigned(deltaR)}</td>
      <td>${fmtPrice(l.entryFeesUsdt)}</td><td>${sim ? fmtTime(opti.state?.generatedAt) : "—"} / ${fmtTime(valuation?.at)}</td>
      <td>${Number.isFinite(Number(l.entryDelayMs)) ? `${Math.round(Number(l.entryDelayMs) / 60000)} min` : "—"}</td>
      <td class="small">${escapeHtml(asList(l.anomalies).join(" · "))}</td></tr>`;
  });
  document.querySelector("#ex-open-table tbody").innerHTML = open.join("");
  $("ex-positions-grid").innerHTML = cards.join("");
  $("ex-cards-empty").classList.toggle("hidden", cards.length > 0);
  $("ex-open-empty").classList.toggle("hidden", open.length > 0);
  $("ex-events").innerHTML = asList(x.events).slice().reverse().slice(0, 50)
    .map(e => `<li>${fmtTime(e.at)} · ${escapeHtml(e.text)}</li>`).join("") || "<li>Aucun ordre pour le moment.</li>";
}

function optiCard(sym, b4, b1) {
  const w4 = b4.watch?.[sym] || null;
  const w1 = b1.watch?.[sym] || null;
  const p4 = asList(b4.positions).find(x => x.symbol === sym);
  const p1 = asList(b1.positions).find(x => x.symbol === sym);
  const name = escapeHtml(String(sym).replace(/USDT$/, ""));
  const lines = [];
  lines.push(p4 ? positionLine("Position 4H", p4)
    : `<p><b>Position 4H</b> : aucune${w4 ? ` \u00b7 achat si cl\u00f4ture 4H &gt; ${fmtPrice(w4.channelHigh)}, vente si &lt; ${fmtPrice(w4.channelLow)}` : ""}</p>`);
  if (p1) lines.push(positionLine("Renfort 1H", p1));
  else if (p4 && w1) lines.push(`<p><b>Renfort 1H</b> : en attente d\u2019une cl\u00f4ture 1H ${p4.side === "LONG"
    ? `au-dessus de ${fmtPrice(w1.channelHigh)}` : `sous ${fmtPrice(w1.channelLow)}`}</p>`);
  else lines.push("<p><b>Renfort 1H</b> : possible seulement pendant une position 4H, dans le m\u00eame sens.</p>");
  const badge = p4 && p1 ? ["4H + renfort", p4.side === "LONG" ? "long" : "short"]
    : p4 ? [`${sideWord(p4.side)} 4H`, p4.side === "LONG" ? "long" : "short"] : ["Pas de trade", ""];
  return `<article class="card setup-card">
      <div class="setup-title-row"><h3>${name} <span class="muted small">${fmtPrice(w4?.price)}</span></h3>
        <span class="setup-state ${badge[1]}">${escapeHtml(badge[0])}</span></div>
      ${w4 ? miniChart(w4, p4, b4.params || {}) : ""}
      <div class="small">${lines.join("")}</div>
    </article>`;
}

function renderOpti() {
  const c = opti.state;
  const notice = $("op-notice");
  if (!c || !c.version) {
    notice.textContent = "Ce portefeuille d\u00e9marrera au prochain passage du moteur : aucune donn\u00e9e pour le moment.";
    notice.classList.remove("hidden");
    return;
  }
  const b4 = c.book4h || {}, b1 = c.book1h || {};
  const p = c.params || {};
  const s = c.stats || {};
  const s4 = b4.stats || {}, s1 = b1.stats || {};
  const errors = asList(c.lastRun?.errors);
  notice.textContent = errors.length ? `Dernier passage d\u00e9grad\u00e9 : ${errors.join(" \u00b7 ")}` : "";
  notice.classList.toggle("hidden", !errors.length);
  const slotW = Number(p.h1SlotWeight ?? 1);
  const slotTxt = slotW < 1
    ? `${Number(p.maxSameSide)} places maximum dans le m\u00eame sens (renfort 1H = ${slotW === 0.5 ? "\u00bd" : slotW} place)`
    : `${Number(p.maxSameSide)} positions maximum dans le m\u00eame sens`;
  $("op-subtitle").textContent = `Capital fictif de d\u00e9part ${fmtEur(c.startCapital)} \u00b7 risque ${Number(p.risk4hPct)} % par trade 4H`
    + ` et ${Number(p.risk1hPct)} % par renfort 1H \u00b7 ${slotTxt}`
    + ` \u00b7 ind\u00e9pendant des deux autres \u00b7 aucun ordre r\u00e9el.`;
  $("op-equity").textContent = fmtEur(s.equityMarked);
  $("op-equity-sub").textContent = fmtSigned(s.returnPct, 2, " %");
  $("op-open").textContent = `${Number(s4.openPositions ?? 0)} 4H \u00b7 ${Number(s1.openPositions ?? 0)} 1H`;
  $("op-open-sub").textContent = s.exposure != null ? `exposition ${Number(s.exposure).toFixed(2)}\u00d7 le capital` : "\u2014";
  $("op-trades").textContent = `${Number(s4.trades ?? 0)} 4H \u00b7 ${Number(s1.trades ?? 0)} 1H`;
  const wr = (x) => x.trades ? `${Math.round(100 * Number(x.winRate))} % gagnants, ${fmtSigned(x.avgR)}R` : "aucun";
  $("op-trades-sub").textContent = `4H : ${wr(s4)} \u00b7 1H : ${wr(s1)}`;
  $("op-dd").textContent = `${Number(s.maxDrawdownPct ?? 0).toFixed(1)} %`;
  $("op-started").textContent = `d\u00e9marr\u00e9 le ${fmtTime(c.startedAt)}`;

  $("op-grid").innerHTML = asList(b4.params?.symbols).map(sym => optiCard(sym, b4, b1)).join("");

  const trades = [...asList(b4.trades).map(t => ({ ...t, frame: "4h" })), ...asList(b1.trades).map(t => ({ ...t, frame: "1h" }))]
    .sort((x, y) => Number(y.exitTime) - Number(x.exitTime));
  $("op-trades-empty").classList.toggle("hidden", trades.length > 0);
  document.querySelector("#op-trades-table tbody").innerHTML = trades.slice(0, 300).map(tr => `<tr>
      <td>${fmtTime(tr.exitTime)}</td>
      <td>${BOOK_LABELS[tr.frame]}</td>
      <td><b>${escapeHtml(tr.symbol)}</b></td>
      <td class="${sideClass(tr.side)}">${escapeHtml(sideWord(tr.side))}</td>
      <td>${fmtPrice(tr.entryPrice)}</td>
      <td>${fmtPrice(tr.exitPrice)}</td>
      <td>${escapeHtml(EXIT_LABELS[tr.exitReason] || tr.exitReason)}</td>
      <td>${fmtDur(Number(tr.exitTime) - Number(tr.entryTime))}</td>
      <td>${fmtSigned(tr.rNet)}R</td>
      <td>${fmtEur(tr.pnl)}</td>
    </tr>`).join("");

  const evals = [...asList(b4.evaluations).map(e => ({ ...e, frame: "4h" })), ...asList(b1.evaluations).map(e => ({ ...e, frame: "1h" }))]
    .sort((x, y) => Number(y.barClose) - Number(x.barClose));
  $("op-evaluations-empty").classList.toggle("hidden", evals.length > 0);
  document.querySelector("#op-evaluations-table tbody").innerHTML = evals.slice(0, 300).map(e => `<tr>
      <td>${fmtTime(e.barClose)}</td>
      <td>${BOOK_LABELS[e.frame]}</td>
      <td><b>${escapeHtml(e.symbol)}</b></td>
      <td class="${sideClass(e.side)}">${escapeHtml(sideWord(e.side))}</td>
      <td>${fmtPrice(e.close)}</td>
      <td>${e.relVolume != null ? `${Number(e.relVolume).toFixed(2)}\u00d7` : "\u2014"}</td>
      <td>${e.taken ? "<b>Prise</b>" : escapeHtml(`\u00c9cart\u00e9e : ${asList(e.reasons).join(", ")}`)}</td>
      <td>${shadowCell(e.shadow)}</td>
    </tr>`).join("");
  const line = (label, g) => g && g.count
    ? `${label} : ${Number(g.count)} (${Number(g.closed)} termin\u00e9e(s)${g.closed ? `, moyenne ${fmtSigned(g.avgR)}R, total ${fmtSigned(g.totalR)}R` : ""})`
    : `${label} : aucune`;
  $("op-shadow-summary").textContent = [["4H", b4], ["1H", b1]].map(([f, b]) =>
    `${f} \u2014 ${line("prises", b.shadowStats?.taken)} \u00b7 ${line("\u00e9cart\u00e9es", b.shadowStats?.rejected)}`).join(" | ")
    + ". R\u00e9sultats en R apr\u00e8s frais, hors financement.";

  const bp = b4.params || {};
  $("op-rules-list").innerHTML = [
    `M\u00eames r\u00e8gles que \u00ab 4H + renfort 1H \u00bb (canal 4H ${Number(bp.channelBars)}, sortie suiveuse ${Number(bp.trailBars)}, stop ${Number(bp.stopAtr)} \u00d7 ATR, volume &gt; ${Number(bp.volumeMultiple)}\u00d7, financement), avec 3 r\u00e9glages issus de la recherche :`,
    `<b>Tendance BTC plus lente</b> : on suit le sens de BTC par rapport \u00e0 sa moyenne des ${Number(p.trendEma)} derni\u00e8res bougies 4H (au lieu de 200), moins d\u2019allers-retours.`,
    slotW < 1
      ? `<b>Pas plus de ${Number(p.maxSameSide)} places dans le m\u00eame sens</b> : une position 4H occupe 1 place, un renfort 1H ${slotW === 0.5 ? "une demi-place" : `${slotW} place`} (4H et 1H compt\u00e9s ensemble). Les 5 cryptos bougent ensemble, 5 achats en m\u00eame temps reviennent \u00e0 un seul gros pari.`
      : `<b>Pas plus de ${Number(p.maxSameSide)} positions dans le m\u00eame sens</b> (4H et 1H compt\u00e9es ensemble) : les 5 cryptos bougent ensemble, 5 achats en m\u00eame temps reviennent \u00e0 un seul gros pari.`,
    `<b>Mise doubl\u00e9e</b> : ${Number(p.risk4hPct)} % du capital risqu\u00e9 par trade 4H et ${Number(p.risk1hPct)} % par renfort 1H, rendu possible par la limite ci-dessus.`,
    `Renfort 1H : cl\u00f4ture 1H au-del\u00e0 des ${Number(p.h1ChannelBars)} derni\u00e8res bougies 1H, uniquement pendant une position 4H ouverte dans le m\u00eame sens, stop ${Number(p.h1StopAtr)} \u00d7 ATR 1H, sortie suiveuse sur ${Number(p.h1TrailBars)} bougies 1H.`,
    `Capital commun de ${fmtEur(c.startCapital)}, gains r\u00e9investis ; m\u00eames frais, glissement et financement que les autres portefeuilles. Pas d\u2019analyste IA.`,
  ].map(x => `<li>${x}</li>`).join("");
}

$("tab-opti").addEventListener("click", () => selectTab("opti"));
$("tab-binance").addEventListener("click", () => selectTab("binance"));
$("tab-ai").addEventListener("click", () => selectTab("ai"));


/* ----------------------------------------- autonomous AI paper portfolio */
const aiView = { data: null };
const AI_STATE_VERSION = 2;
const AI_STATUS_LABELS = {
  ok: "Analyse Vertex effectuée",
  "up-to-date": "À jour pour cette bougie 4H",
  "no-data": "Données 4H indisponibles",
  "not-configured": "Accès Vertex non configuré",
  "skipped-late": "Analyse sautée : bougie trop ancienne",
  "gave-up": "Limite d’une tentative atteinte",
  "budget-exhausted": "Plafond mensuel atteint",
  "request-reserved": "Appel IA réservé",
  error: "Erreur lors de l’analyse Vertex"
};
const AI_EXIT_LABELS = { STOP: "Stop touché", TARGET: "Objectif atteint", TIME: "Sortie après durée maximale" };
const fmtUsd = (v) => v == null || !Number.isFinite(Number(v))
  ? "—" : Number(v).toLocaleString("fr-FR", { style: "currency", currency: "USD", maximumFractionDigits: 3 });

async function refreshAI() {
  aiView.data = await loadJSON("ai-analyst.json").catch(() => null);
  renderAI();
}

function aiPositionCard(pos, params) {
  const symbol = escapeHtml(pos.symbol || "—");
  const side = pos.side === "LONG" ? 1 : -1;
  const entry = Number(pos.entryPrice);
  const mark = Number(pos.markPrice);
  const risk = Number(pos.risk);
  const stake = Number(pos.stake || 0);
  const markR = Number(pos.markR || 0);
  const latent = stake * markR;
  const costPct = 2 * (Number(params.takerFeePct ?? 0.05) + Number(params.slippagePct ?? 0.025)) / 100;
  const costR = risk > 0 ? costPct * entry / risk : 0;
  const target = pos.target == null ? null : Number(pos.target);
  const targetR = target != null && risk > 0 ? side * (target - entry) / risk : null;
  const targetPnl = targetR != null ? stake * (targetR - costR) : null;
  const stopR = risk > 0 ? side * (Number(pos.stop) - entry) / risk : -1;
  const stopPnl = stake * (stopR - costR);
  const w = (state.trend?.watch && state.trend.watch[pos.symbol]) || null;
  const cardClass = side > 0 ? "long" : "short";
  return `<article class="sig-card ${cardClass}">
    <div class="sig-head"><span class="sig-symbol">${symbol}</span><span class="sig-dir">${side > 0 ? "ACHAT · LONG" : "VENTE · SHORT"}</span></div>
    ${miniChart(w, pos, params)}
    <div class="trade-levels">
      <div class="trade-level entry"><span>Entrée simulée</span><strong>${fmtPrice(entry)} USDT</strong><small>${fmtTime(Number(pos.entryTime))} · conviction IA ${Number(pos.conviction || 0)} %</small></div>
      <div class="trade-level sl"><span>Stop loss</span><strong>${fmtPrice(pos.stop)} USDT</strong><small>Résultat estimé si stop : ${fmtEur(stopPnl)} net de coûts modélisés</small></div>
      <div class="trade-level tp"><span>Objectif</span><strong>${target == null ? "Pas de TP fixe" : fmtPrice(target) + " USDT"}</strong><small>${target == null ? "Sortie par durée maximale" : "Gain net potentiel estimé : " + fmtEur(targetPnl)}</small></div>
    </div>
    <div class="setup-foot"><span>Cours de référence</span><strong>${Number.isFinite(mark) ? fmtPrice(mark) + " USDT" : "—"}</strong></div>
    <div class="setup-foot"><span>Gain latent brut estimé</span><strong class="${latent >= 0 ? "dir-l" : "dir-s"}">${fmtEur(latent)} · ${fmtSigned(markR)} R</strong></div>
    <p class="setup-explanation">${escapeHtml(pos.reason || "Aucun motif enregistré.")}</p>
  </article>`;
}

function aiMarketCard(sym, watch, view) {
  const symbol = escapeHtml(sym || "—");
  const price = Number(watch?.price);
  const direction = { UP: "BIAIS HAUSSIER", DOWN: "BIAIS BAISSIER", NEUTRAL: "BIAIS NEUTRE" }[view?.direction] || "EN SURVEILLANCE";
  const reason = view?.trade?.reason || view?.reason || "Aucune entrée validée par l’IA ; le capital reste en cash.";
  return `<article class="sig-card">
    <div class="sig-head"><span class="sig-symbol">${symbol}</span><span class="sig-dir">${direction}</span></div>
    ${miniChart(watch, null, {}, true)}
    <div class="setup-foot"><span>Cours indicatif</span><strong>${Number.isFinite(price) ? fmtPrice(price) + " USDT" : "—"}</strong></div>
    <div class="setup-foot"><span>Décision IA</span><strong>Aucune position</strong></div>
    <p class="setup-explanation">${escapeHtml(reason)}</p>
  </article>`;
}

function renderAI() {
  const d = aiView.data;
  const current = Boolean(d && Number(d.version) === AI_STATE_VERSION);
  const pf = current && d.portfolio && typeof d.portfolio === "object"
    ? d.portfolio : { startCapital: 500, equity: 500, positions: [], trades: [] };
  const positions = asList(pf.positions);
  const trades = asList(pf.trades);
  const initial = Number(pf.startCapital ?? 500);
  const realized = Number(pf.equity ?? initial);
  const latent = current ? positions.reduce((sum, p) => sum + Number(p.stake || 0) * Number(p.markR || 0), 0) : 0;
  const marked = realized + latent;
  const returnPct = initial ? 100 * (marked / initial - 1) : 0;
  const wins = trades.filter(t => Number(t.rNet) > 0).length;
  const last = current ? asList(d.analyses).at(-1) : null;
  const budget = current && d.budget && typeof d.budget === "object" ? d.budget : null;
  const run = current && d.lastRun && typeof d.lastRun === "object" ? d.lastRun : null;

  $("ai-equity").textContent = current ? fmtEur(marked) : "—";
  $("ai-equity-sub").textContent = current ? `réalisé ${fmtEur(realized)} · départ ${fmtEur(initial)}` : "en attente de la première exécution";
  $("ai-return").textContent = current ? fmtSigned(returnPct, 2, " %") : "—";
  $("ai-return").className = `stat-value ${current ? (returnPct >= 0 ? "dir-l" : "dir-s") : ""}`;
  $("ai-return-sub").textContent = current ? `${fmtEur(marked - initial)} depuis le départ, dont ${fmtEur(latent)} latent brut` : "aucun résultat IA actuel";
  $("ai-open").textContent = current ? String(positions.length) : "—";
  $("ai-open-sub").textContent = current ? "une position maximum par crypto" : "pas encore démarré";
  $("ai-trades").textContent = current ? String(trades.length) : "—";
  $("ai-trades-sub").textContent = current && trades.length
    ? `${wins} gagnants · ${Math.round(wins / trades.length * 100)} % gagnants` : "aucun trade clôturé validé";
  $("ai-subtitle").textContent = current
    ? `Capital initial ${fmtEur(initial)} · portefeuille papier autonome · aucun ordre réel`
    : "En attente de la première exécution IA ; les anciennes données ne sont pas réutilisées.";
  $("ai-last-run").textContent = current
    ? `Dernière exécution : ${fmtTime(Number(run?.at || d.generatedAt))} · ${AI_STATUS_LABELS[run?.status] || run?.status || "statut inconnu"}`
    : "Dernière exécution : aucune dans la nouvelle version.";

  const notice = $("ai-notice");
  let message = "";
  if (!d) {
    message = "Données IA indisponibles : le portefeuille démarrera après la première publication de données.";
  } else if (!current) {
    message = "Les données actuellement publiées appartiennent à l’ancienne version. Elles sont masquées pour repartir proprement de 500 € fictifs après le déploiement.";
  } else if (run?.status === "budget-exhausted") {
    message = "Le plafond de dépenses réservé au portefeuille IA est atteint : aucun nouvel appel Vertex ne sera tenté avant le mois UTC suivant.";
  } else if (run?.status === "error") {
    message = "Le dernier appel Vertex a échoué. Les positions déjà simulées sont conservées ; aucune position n’est fabriquée.";
  } else if (run?.status === "not-configured") {
    message = "Les identifiants Vertex ne sont pas disponibles dans cette exécution. Le portefeuille ne peut pas produire de nouvelles décisions IA.";
  } else if (run?.status === "skipped-late") {
    message = "La dernière clôture 4H a été ignorée car elle était trop ancienne ; pas d’entrée rétrospective.";
  } else if (Number(d.generatedAt) && Date.now() - Number(d.generatedAt) > 90 * 60_000) {
    message = `Données anciennes : dernière mise à jour ${fmtTime(Number(d.generatedAt))}. Ne prends pas les cours affichés comme un flux temps réel.`;
  }
  notice.textContent = message;
  notice.classList.toggle("hidden", !message);
  notice.classList.toggle("warn", Boolean(message));

  $("ai-positions-grid").innerHTML = current ? positions.map(p => aiPositionCard(p, state.trend?.params || {})).join("") : "";
  $("ai-open-empty").classList.toggle("hidden", !current || positions.length > 0);

  const activeSymbols = new Set(positions.map(p => p.symbol));
  const marketWatch = Object.entries(state.trend?.watch || {})
    .filter(([sym, watch]) => watch && Array.isArray(watch.candles) && watch.candles.length >= 2 && !activeSymbols.has(sym));
  $("ai-market-watch-grid").innerHTML = marketWatch
    .map(([sym, watch]) => aiMarketCard(sym, watch, last?.assets?.[sym])).join("");
  $("ai-market-watch-empty").classList.toggle("hidden", marketWatch.length > 0);
  if (!marketWatch.length) {
    $("ai-market-watch-empty").textContent = "Aucun autre actif à afficher pour le moment.";
  } else {
    $("ai-market-watch-empty").textContent = "Graphiques de marché indisponibles pour le moment.";
  }

  const paramPf = current && d.parameterPortfolio && typeof d.parameterPortfolio === "object"
    ? d.parameterPortfolio : null;
  const paramStats = paramPf?.stats || {};
  const paramInitial = Number(paramPf?.startCapital ?? 500);
  const paramEquity = Number(paramStats.equityMarked ?? paramPf?.equity ?? paramInitial);
  const paramReturn = Number(paramStats.returnPct ?? 0);
  const paramTrades = Number(paramStats.trades ?? asList(paramPf?.trades).length);
  $("ai-param-equity").textContent = paramPf ? fmtEur(paramEquity) : "—";
  $("ai-param-equity-sub").textContent = paramPf
    ? "départ " + fmtEur(paramInitial) + " · " + Number(paramStats.openPositions || 0) + " position(s) ouverte(s)"
    : "en attente du test";
  $("ai-param-return").textContent = paramPf ? fmtSigned(paramReturn, 2, " %") : "—";
  $("ai-param-return").className = "stat-value " + (paramPf ? (paramReturn >= 0 ? "dir-l" : "dir-s") : "");
  $("ai-param-return-sub").textContent = paramPf ? fmtEur(paramEquity - paramInitial) + " net latent inclus" : "aucun résultat";
  $("ai-param-dd").textContent = paramPf ? fmtSigned(-Number(paramStats.maxDrawdownPct || 0), 2, " %") : "—";
  $("ai-param-dd-sub").textContent = paramPf
    ? Number(paramStats.skipped || 0) + " entrée(s) ignorée(s) pour limites/données"
    : "depuis le démarrage du test prospectif";
  $("ai-param-trades").textContent = paramPf ? String(paramTrades) : "—";
  $("ai-param-trades-sub").textContent = paramPf
    ? Number(paramStats.wins || 0) + " gagnant(s) · " +
      (paramStats.winRate == null ? "taux non disponible" : Math.round(Number(paramStats.winRate) * 100) + " %")
    : "—";
  const applied = paramPf?.currentParams;
  $("ai-param-applied").textContent = applied
    ? "Derniers paramètres appliqués : canal " + applied.channelBars + " · trailing " + applied.trailBars +
      " · stop " + applied.stopAtr + " ATR · EMA BTC " + applied.trendEma +
      " · volume " + applied.volumeLookback + "/" + applied.volumeMultiple + "x · funding " + applied.maxFundingRate
    : "Paramètres appliqués : —";
  const next = last?.strategyProposal;
  $("ai-param-next").textContent = next?.parameters
    ? "Prochaine bougie : régime " + next.regime + " (confiance modèle " + next.confidence +
      " %) · canal " + next.parameters.channelBars + " · trailing " + next.parameters.trailBars +
      " · stop " + next.parameters.stopAtr + " ATR · EMA BTC " + next.parameters.trendEma +
      " · volume " + next.parameters.volumeLookback + "/" + next.parameters.volumeMultiple +
      "x · funding " + next.parameters.maxFundingRate + ". " + (next.reason || "")
    : "Aucune proposition de paramètres validée pour la prochaine bougie.";
  const comparison = paramPf?.comparison;
  $("ai-param-comparison").textContent = comparison
    ? "Comparaison à périmètre égal depuis le même départ : IA " +
      fmtSigned(Number(comparison.adaptiveReturnPct || 0), 2, " %") + " (" + Number(comparison.adaptiveTrades || 0) +
      " trades) · référence " + fmtSigned(Number(comparison.referenceReturnPct || 0), 2, " %") + " (" +
      Number(comparison.referenceTrades || 0) + " trades) · écart IA–référence " +
      fmtSigned(Number(comparison.returnDeltaPct || 0), 2, " points") + " · drawdown " +
      Number(comparison.adaptiveMaxDrawdownPct || 0).toFixed(2) + " % / " +
      Number(comparison.referenceMaxDrawdownPct || 0).toFixed(2) + " %."
    : "Comparaison prospective avec la stratégie de référence : en attente d'une bougie analysée.";
    
  $("ai-macro").textContent = last?.macro || (current ? "Aucune analyse enregistrée dans cette version." : "Aucune analyse actuelle à afficher.");

  const assetViews = last?.assets && typeof last.assets === "object" ? Object.entries(last.assets) : [];
  $("ai-decisions-empty").classList.toggle("hidden", assetViews.length > 0);
  const directionLabel = { UP: "Haussier", DOWN: "Baissier", NEUTRAL: "Neutre" };
  const actionLabel = { LONG: "ACHAT", SHORT: "VENTE", NONE: "AUCUN TRADE" };
  $("ai-decisions-table").querySelector("tbody").innerHTML = assetViews.map(([sym, v]) => {
    const trade = v.trade || {};
    return `<tr>
      <td><b>${escapeHtml(sym)}</b></td>
      <td>${escapeHtml(directionLabel[v.direction] || "—")}</td>
      <td>${v.probUp != null ? Number(v.probUp).toFixed(0) + " %" : "—"}</td>
      <td>${escapeHtml(actionLabel[trade.action] || "—")}</td>
      <td>${trade.conviction != null ? Number(trade.conviction).toFixed(0) + " %" : "—"}</td>
      <td>${escapeHtml(v.reason || trade.reason || "—")}</td>
    </tr>`;
  }).join("");

  const closed = current ? trades.slice().reverse() : [];
  $("ai-trades-empty").classList.toggle("hidden", closed.length > 0);
  $("ai-trades-table").querySelector("tbody").innerHTML = closed.slice(0, 300).map(tr => `<tr>
    <td>${fmtTime(Number(tr.exitTime))}</td>
    <td><b>${escapeHtml(tr.symbol)}</b></td>
    <td class="${sideClass(tr.side)}">${escapeHtml(sideWord(tr.side))}</td>
    <td>${fmtPrice(tr.entryPrice)}</td>
    <td>${fmtPrice(tr.exitPrice)}</td>
    <td>${escapeHtml(AI_EXIT_LABELS[tr.exitReason] || tr.exitReason || "—")}</td>
    <td>${fmtDur(Number(tr.exitTime) - Number(tr.entryTime))}</td>
    <td>${fmtSigned(tr.rNet)} R</td>
    <td>${fmtEur(tr.pnl)}</td>
    <td>${fmtEur(tr.equityAfter)}</td>
  </tr>`).join("");

  $("ai-budget-month").textContent = budget?.monthUtc || "—";
  $("ai-budget-calls").textContent = budget ? `${Number(budget.calls || 0)} / ${Number(budget.maxCallsPerMonth || 200)}` : "—";
  $("ai-budget-calls-sub").textContent = budget ? `réservation de ${fmtUsd(budget.reservedCostPerCallUsd)} par appel` : "aucune réservation disponible";
  $("ai-budget-reserved").textContent = budget ? fmtUsd(budget.reservedUsd) : "—";
  $("ai-budget-estimated").textContent = budget ? fmtUsd(budget.estimatedUsd) : "—";
}


/* --------------------------------------------------- boot */
refreshData();
setInterval(refreshData, DATA_INTERVAL_MS);
refreshCombo();
setInterval(refreshCombo, DATA_INTERVAL_MS);
refreshOpti();
setInterval(refreshOpti, DATA_INTERVAL_MS);
refreshAI();
setInterval(refreshAI, DATA_INTERVAL_MS);
