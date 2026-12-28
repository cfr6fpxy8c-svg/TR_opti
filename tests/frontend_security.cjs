// Execute the actual renderer with hostile JSON, without third-party packages.
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const nodes = new Map();
function element(id) {
  return { id, innerHTML: "", textContent: "", className: "", style: {}, dataset: {},
    classList: { toggle() {}, add() {}, remove() {} },
    addEventListener() {}, appendChild() {}, setAttribute() {},
    querySelector(selector) { return get(`${id} ${selector}`); }, querySelectorAll() { return []; } };
}
function get(id) { if (!nodes.has(id)) nodes.set(id, element(id)); return nodes.get(id); }
const context = vm.createContext({
  console, Date, Set, Map, Math, Number, String, JSON,
  document: { getElementById: get, querySelector: get, createElement: element },
  window: {}, setInterval() {},
});
const source = fs.readFileSync("frontend/app.js", "utf8");
const html = fs.readFileSync("frontend/index.html", "utf8");
// Boot performs live API calls. Exercise renderers independently of the network.
vm.runInContext(source.split("/* --------------------------------------------------- boot */")[0], context);
const run = code => vm.runInContext(code, context);
const attack = '<img src=x onerror="globalThis.compromised=true">';
context.hostile = attack;
assert.equal(run("escapeHtml(hostile)"), "&lt;img src=x onerror=&quot;globalThis.compromised=true&quot;&gt;");
// Paper-trading view must escape every string coming from trend4h-paper.json.
run(`state.trend = { version: 1, generatedAt: 1, startedAt: 1, startCapital: 500, equity: 500,
  params: { symbols: [hostile, "BTCUSDT", "ETHUSDT"], trendSymbol: hostile, riskPct: 1, maxPositions: 5 },
  stats: { equityMarked: 500, trades: 1, winRate: 1, avgR: 1 }, lastRun: { errors: [hostile] },
  positions: [{ symbol: hostile, side: hostile, entryTime: 1 }],
  pending: [{ symbol: "ETHUSDT", side: hostile, signalClose: 1 }],
  watch: { BTCUSDT: { price: hostile, channelHigh: hostile, trendSide: hostile, relVolume: hostile,
    candles: [[1, 1, 2, 0.5, 1.5], [2, hostile, 2, 1, 1], hostile, [3, 1.5, 2.5, 1, 2]] } },
  trades: [{ symbol: hostile, side: hostile, exitReason: hostile, exitTime: 2, entryTime: 1 }],
  evaluations: [{ symbol: hostile, side: hostile, taken: false, reasons: [hostile],
      shadow: { status: "closed", rNet: hostile, exitReason: hostile } },
    { symbol: "BTCUSDT", side: hostile, taken: false, reasons: [hostile], shadow: { status: "open", markR: hostile } }],
  shadowStats: { taken: { count: hostile, closed: hostile }, rejected: hostile } };
  renderTrend();`);
for (const id of ["trend-cryptos-grid", "#trend-trades-table tbody",
  "#trend-evaluations-table tbody", "trend-rules-list", "trend-shadow-summary"]) {
  assert.ok(!get(id).innerHTML.includes("<img"), id);
}
assert.ok(get("trend-cryptos-grid").innerHTML.includes("<svg"), "chart drawn from the valid candles");
// The 1.5 ATR portfolio must escape everything as well.
run(`const book = { params: { symbols: ["BTCUSDT", hostile] },
    positions: [{ symbol: "BTCUSDT", side: hostile, entryTime: 1, entryPrice: hostile, stop: hostile, unrealizedR: hostile }],
    trades: [{ symbol: hostile, side: hostile, exitReason: hostile, exitTime: 2, entryTime: 1 }],
    evaluations: [{ symbol: hostile, side: hostile, taken: false, reasons: [hostile], barClose: 5,
      shadow: { status: "closed", rNet: hostile, exitReason: hostile } }],
    watch: { BTCUSDT: { price: hostile, channelHigh: hostile, candles: [[1, 1, 2, 0.5, 1.5], [2, 1.5, 2.5, 1, 2]] } },
    shadowStats: { taken: { count: hostile }, rejected: hostile }, stats: { trades: hostile } };
  combo.state = { version: 1, startCapital: 500, startedAt: 1, params: { risk4hPct: hostile, h1ChannelBars: hostile },
    stats: { equityMarked: hostile }, lastRun: { errors: [hostile] }, book4h: book, book1h: book };
  renderCombo();`);
for (const id of ["cb-grid", "#cb-trades-table tbody", "#cb-evaluations-table tbody", "cb-rules-list"]) {
  assert.ok(!get(id).innerHTML.includes("<img"), id);
}
// Third portfolio (4H + 1H optimise) reuses the same book shape.
run(`opti.state = { version: 1, startCapital: 500, startedAt: 1,
    params: { risk4hPct: hostile, maxSameSide: hostile, trendEma: hostile },
    stats: { equityMarked: hostile, returnPct: hostile }, lastRun: { errors: [hostile] },
    book4h: combo.state.book4h, book1h: combo.state.book1h };
  renderOpti();`);
for (const id of ["op-grid", "#op-trades-table tbody", "#op-evaluations-table tbody", "op-rules-list"]) {
  assert.ok(!get(id).innerHTML.includes("<img"), id);
}
assert.ok(get("op-grid").innerHTML.includes("<svg"), "opti: chart drawn");
run(`const startedCombo = combo.state;
  combo.state = { version: 0 };
  renderCombo();`);
assert.match(get("cb-notice").textContent, /non démarrée.*500 €/);
assert.equal(get("cb-equity").textContent, "—");
assert.equal(get("#cb-trades-table tbody").innerHTML, "");
assert.ok(get("cb-grid").innerHTML.includes("<svg"), "waiting view shows reference market candles");
assert.ok(!get("cb-grid").innerHTML.includes("lvl-entry"), "reference positions are not shown");
assert.ok(!get("cb-grid").innerHTML.includes("lvl-stop"), "reference stop levels are not shown");
assert.match(get("cb-market-notice").textContent, /issus du 2 ATR/);
run(`combo.state = null; renderCombo();`);
assert.match(get("cb-notice").textContent, /impossible de vérifier/);
run(`combo.state = startedCombo; renderCombo();`);
assert.equal(get("cb-market-notice").textContent, "");
assert.ok(get("cb-grid").innerHTML.includes("<svg"), "started view shows its own chart");
const chart = run(`miniChart(
  { candles: [[1, 10, 12, 9, 11], [2, 11, 13, 10, 12]] },
  { entryTime: 1, entryPrice: 10, stop: 9, trailLevel: 11 },
  { channelBars: 5 })`);
for (const level of ["lvl-entry", "lvl-stop", "lvl-trail"]) assert.ok(chart.includes(level), level);
for (const title of ["Tendance 4H · témoin", "Optimisé · 1,5 ATR", "Optimisé · 2 ATR", "Binance démo · 2 ATR", "Portefeuille IA · 500 €"]) {
  assert.ok(html.includes(title), title);
}
assert.ok(html.includes('id="tab-ai"') && html.includes('id="view-ai"'), "AI portfolio tab and view exist");
assert.ok(html.includes('id="ai-parameter-lab"'), "adaptive parameter experiment section exists");
assert.ok(html.includes('id="ai-param-comparison"'), "forward comparison with reference is displayed");
assert.ok(source.includes('loadJSON("ai-analyst.json")'), "AI dashboard fetch exists");

// The new AI portfolio renderer must escape model-generated reasons, symbols and trade history.
const aiPayload = {
  version: 2, generatedAt: Date.now(), model: "test",
  lastRun: { at: Date.now(), status: "ok" },
  budget: { monthUtc: "2026-12", calls: 1, reservedUsd: 0.02, estimatedUsd: 0.01,
    maxCallsPerMonth: 200, reservedCostPerCallUsd: 0.02 },
  portfolio: { startCapital: 500, equity: 500,
    positions: [{ id: "BTC-1", symbol: "BTCUSDT", side: "LONG", entryTime: 1, entryPrice: 100,
      stop: 98, target: 105, risk: 2, stake: 5, markR: 0.5, markPrice: 101, conviction: 70, reason: attack }],
    trades: [{ id: attack, symbol: attack, side: "SHORT", entryTime: 1, entryPrice: 100,
      exitTime: 2, exitPrice: 99, exitReason: attack, rNet: -0.5, pnl: -2.5, equityAfter: 497.5 }] },
  analyses: [{ macro: attack, assets: {
    BTCUSDT: { direction: "UP", probUp: 70, reason: attack, trade: { action: "LONG", conviction: 70, reason: attack } },
    [attack]: { direction: "DOWN", probUp: 30, reason: attack, trade: { action: "SHORT", conviction: 60, reason: attack } }
  } }]
};
context.aiPayload = aiPayload;
run(`state.trend.watch.BTCUSDT = { price: 101, candles: [[1, 100, 102, 99, 101], [2, 101, 103, 100, 102]] };
  aiView.data = aiPayload; renderAI();`);
assert.ok(get("ai-positions-grid").innerHTML.includes("<svg"), "AI portfolio chart drawn");
assert.ok(!get("ai-positions-grid").innerHTML.includes("<img"), "AI position reasons escaped");

// When the IA has no open position, keep market charts visible without inventing trade levels.
run(`aiPayload.portfolio.positions = [];
  aiView.data = aiPayload; renderAI();`);
assert.ok(get("ai-market-watch-grid").innerHTML.includes("<svg"), "AI watchlist charts visible without positions");
assert.ok(!get("ai-market-watch-grid").innerHTML.includes("lvl-entry"), "watchlist does not invent an entry");
assert.ok(!get("ai-market-watch-grid").innerHTML.includes("lvl-stop"), "watchlist does not invent a stop");
assert.ok(!get("ai-market-watch-grid").innerHTML.includes("<img"), "AI watchlist reasons escaped");
assert.ok(!get("ai-decisions-table tbody").innerHTML.includes("<img"), "AI analysis table escaped");
assert.ok(!get("ai-trades-table tbody").innerHTML.includes("<img"), "AI trade history escaped");
run(`aiView.data = { version: 1, portfolio: { startCapital: 500, equity: 700,
    positions: [{ symbol: "OLDUSDT", side: "LONG" }], trades: [{ symbol: "OLDUSDT" }] } };
  renderAI();`);
assert.equal(get("ai-positions-grid").innerHTML, "", "stale v1 positions are hidden");
assert.equal(get("ai-trades-table tbody").innerHTML, "", "stale v1 trades are hidden");
run(`combo.state.comparison = { referenceStartEquity: 1000 };
  combo.state.stats.returnPct = 5;
  opti.state.stats.equityMarked = 1100;
  renderCombo();`);
assert.match(get("cb-equity-sub").textContent, /2 ATR depuis ce départ : \+10\.00 %/);
run(`opti.state.stats.equityMarked = 900; renderCombo();`);
assert.match(get("cb-equity-sub").textContent, /2 ATR depuis ce départ : -10\.00 %/);
// Binance testnet mirror: every field comes from the exchange or the mirror state.
run(`opti.exec = { version: 1, scale: hostile, startedAt: 1, account: { balanceUsdt: hostile },
    lastRun: { at: 1, status: hostile, errors: [hostile] },
    stats: { open: hostile, closed: hostile, skipped: hostile, avgDeltaR: hostile, avgEntryGapPct: hostile,
      avgExitGapPct: hostile, feesUsdt: hostile, anomalies: hostile },
    closed: [{ closedAt: 1, book: hostile, symbol: hostile, side: hostile, simEntry: hostile, entryFill: hostile,
      simExit: hostile, exitFill: hostile, exitReason: hostile, reason: hostile, rSim: hostile, rReal: hostile,
      anomalies: [hostile], status: hostile }],
    legs: [{ openedAt: 1, book: hostile, symbol: hostile, side: hostile, qty: hostile, simEntry: hostile,
      entryFill: hostile, simStop: hostile, entryDelayMs: hostile, anomalies: [hostile] }],
    events: [{ at: 1, text: hostile }] };
  renderExec();`);
assert.ok(!get("#ex-table tbody").innerHTML.includes("<img"), "exec table escaped");
assert.ok(!get("#ex-open-table tbody").innerHTML.includes("<img"), "exec open table escaped");
assert.ok(!get("ex-positions-grid").innerHTML.includes("<img"), "position cards escaped");
assert.ok(!get("ex-events").innerHTML.includes("<img"), "exec events escaped");
assert.equal(get("ex-fees").textContent, "— USDT", "legacy data cannot claim zero entry commissions");
run(`opti.state = { generatedAt: 100, book4h: { positions: [{
  id: "BTCUSDT-1", markPrice: 102, entryPrice: 100, qty: 2, riskPerUnit: 2, trailLevel: 99
}] } };
opti.exec = { version: 1, stats: { latentPnlUsdt: 4, realizedPnlUsdt: 0, feesUsdt: 0.1 },
  legs: [{ id: "4h-BTCUSDT-1", book: "4h", symbol: "BTCUSDT", side: "LONG",
    entryFill: 100, simEntry: 100, qty: 2, entryFeesUsdt: 0.1,
    valuation: { at: 110, markPrice: 102, pnlUsdt: 4, rGross: 1, estimated: false } }],
  closed: [], events: [] }; renderExec();`);
assert.match(get("#ex-open-table tbody").innerHTML, /\+4\.00 \/ \+4\.00/);
assert.match(get("#ex-open-table tbody").innerHTML, /\+1\.00 \/ \+1\.00/);
assert.match(get("ex-latent").textContent, /\+4\.00 USDT/);
assert.match(get("ex-positions-grid").innerHTML, /\+4\.00 USDT/);
assert.match(get("ex-positions-grid").innerHTML, /SL Binance confirmé/);
assert.match(get("ex-positions-grid").innerHTML, /Sortie suiveuse simulée/);
assert.ok(!get("ex-positions-grid").innerHTML.includes("<button"), "positions are read-only");
assert.match(get("ex-freshness").textContent, /relevé ancien ou absent/);
assert.match(get("ex-freshness").textContent, /15 min/);
run(`opti.exec.legs[0].valuation = null; opti.state.book4h.positions = []; renderExec();`);
assert.ok(!get("#ex-open-table tbody").innerHTML.includes("NaN"), "missing comparison remains unknown");
assert.match(get("ex-positions-grid").innerHTML, /— USDT/);
run(`opti.exec.legs = []; opti.exec.lastRun = { at: Date.now(), status: "ok" }; renderExec();`);
assert.equal(get("ex-positions-grid").innerHTML, "", "no stale cards when positions close");
assert.ok(!get("ex-freshness").textContent.includes("relevé ancien"), "fresh snapshot");
run(`opti.exec.version = 0; renderExec();`);
assert.match(get("ex-freshness").textContent, /aucun relevé Binance/);
assert.ok(!context.compromised);
console.log("Frontend security checks passed: trend cards, trade history, evaluations, rules.");
