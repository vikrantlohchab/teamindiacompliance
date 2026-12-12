/* Minimum wage explorer. Reads /data/minimum-wages.json (transcribed from official notifications).
   State / scheduled employment / period dropdowns, search, sortable columns, entries per page and pagination.
   Runs in the browser; nothing is sent anywhere. */
(function () {
  var root = document.getElementById("mw"); if (!root) return;
  var D, st = { key: null, dir: 1, page: 1, size: 25 }, model = { cols: [], rows: [] };
  var HOURS = 26 * 8; // monthly figure ÷ (26 days × 8 hours)
  var inr = function (n) { return "₹" + Number(n).toLocaleString("en-IN", { maximumFractionDigits: 2 }); };
  var num = function (n) { return Number(n).toLocaleString("en-IN", { maximumFractionDigits: 2 }); };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
  var $ = function (id) { return root.querySelector("#" + id); };
  var JUR = [["central", "Central"], ["delhi", "Delhi"], ["haryana", "Haryana"], ["uttar-pradesh", "Uttar Pradesh"]];
  function push(ev, d) { try { window.dataLayer = window.dataLayer || []; var o = { event: ev }; for (var k in d) o[k] = d[k]; window.dataLayer.push(o); if (window.gtag) window.gtag("event", ev, d || {}); } catch (e) {} }
  function short(n) { return n.split(" (")[0].replace(/^Construction or maintenance.*$/, "Construction & buildings"); }
  function opts(list, sel) { return list.map(function (x) { return '<option value="' + esc(x[0]) + '"' + (x[0] === sel ? " selected" : "") + ">" + esc(x[1]) + "</option>"; }).join(""); }

  fetch("/data/minimum-wages.json").then(function (r) { return r.json(); }).then(function (d) { D = d; build(); })
    .catch(function () { root.innerHTML = "<p>Sorry, the minimum wage tables could not load. Please open one of the state pages below.</p>"; });

  function build() {
    var start = (location.hash || "").replace("#", ""); if (!JUR.some(function (j) { return j[0] === start; })) start = "central";
    root.innerHTML =
      '<h2 class="mw-title" id="mw-title"></h2>' +
      '<div class="mw-bar">' +
      '<label>Central / State<select id="mw-j">' + opts(JUR, start) + "</select></label>" +
      '<label>Scheduled employment<select id="mw-emp"></select></label>' +
      '<label>Period<select id="mw-per"></select></label></div>' +
      '<p class="mw-eff" id="mw-eff"></p><div id="mw-meta"></div>' +
      '<div class="mw-card"><div class="mw-toolbar"><label class="mw-inline">Show <select id="mw-size">' + [10, 25, 50, 100].map(function (n) { return '<option value="' + n + '"' + (n === st.size ? " selected" : "") + ">" + n + "</option>"; }).join("") + ' entries</select></label>' +
      '<label class="mw-inline">Search: <input id="mw-q" type="search" placeholder="Search..." autocomplete="off"></label></div>' +
      '<p class="mw-swipe" aria-hidden="true">Swipe the table sideways to see all columns →</p><div class="mw-t" id="mw-wrap"></div>' +
      '<div class="mw-foot"><span id="mw-count"></span><nav class="mw-pager" id="mw-pager" aria-label="Pages"></nav></div></div>' +
      '<div id="mw-check"></div>';
    $("mw-j").addEventListener("change", function () { try { history.replaceState(null, "", "#" + $("mw-j").value); } catch (e) {} push("minwage_state", { state: $("mw-j").value }); st.key = null; st.page = 1; fillSelects(); draw(); });
    $("mw-emp").addEventListener("change", function () { st.key = null; st.page = 1; draw(); });
    $("mw-per").addEventListener("change", function () { st.key = null; st.page = 1; draw(); });
    $("mw-size").addEventListener("change", function () { st.size = +$("mw-size").value; st.page = 1; render(); });
    $("mw-q").addEventListener("input", function () { st.page = 1; render(); });
    fillSelects(); draw();
  }

  function periods(j) {
    if (j === "central") return [["cur", "1st Oct, 2026"]];
    var s = D.states[j]; if (s.status === "pending") return [["cur", "Not published yet"]];
    var cur = [["cur", short1(s.effective)]]; (s.earlier || []).forEach(function (e) { cur.push([e.id, e.label]); }); return cur;
  }
  function short1(e) { return e.replace(/^(\d+) (\w+) (\d{4}).*$/, function (m, d, mo, y) { var n = +d, sfx = (n % 10 === 1 && n !== 11) ? "st" : (n % 10 === 2 && n !== 12) ? "nd" : (n % 10 === 3 && n !== 13) ? "rd" : "th"; return n + sfx + " " + mo.slice(0, 3) + ", " + y; }); }
  function fillSelects() {
    var j = $("mw-j").value;
    $("mw-emp").innerHTML = j === "central" ? D.central.groups.map(function (g, i) { return '<option value="' + i + '">' + esc(short(g.name)) + "</option>"; }).join("") + '<option value="piece">Stone mines (piece rates)</option>' : '<option value="all">All scheduled employments</option>';
    $("mw-emp").disabled = j !== "central";
    $("mw-per").innerHTML = opts(periods(j), "cur"); $("mw-per").disabled = periods(j).length < 2;
  }

  // ---- build the table model for the current selection ----
  function C(key, label, o) { o = o || {}; return { key: key, label: label, num: !!o.num, fmt: o.fmt }; }
  function makeModel() {
    var j = $("mw-j").value, per = $("mw-per").value, cols, rows = [], title = "", eff = "", info = null;
    if (j === "central") {
      eff = D.central.effective; info = D.central; var e = $("mw-emp").value;
      if (e === "piece") {
        title = "Stone mines: piece rates";
        cols = [C("cat", "Item of work"), C("basic", "Basic (₹)", { num: 1 }), C("vda", "VDA (₹)", { num: 1 }), C("total", "Total (₹)", { num: 1, fmt: inr })];
        D.central.piece.rows.forEach(function (r) { rows.push({ cat: r[0], basic: r[1], vda: r[2], total: r[1] + r[2] }); });
      } else {
        var g = D.central.groups[+e]; title = short(g.name);
        cols = [C("cat", "Skill category"), C("zone", g.zoned ? "Zone" : "Work location"), C("basic", "Basic (₹/day)", { num: 1 }), C("vda", "VDA (₹/day)", { num: 1 }), C("daily", "Minimum wage (₹/day)", { num: 1, fmt: inr }), C("monthly", "Monthly (26 days)", { num: 1, fmt: inr }), C("hourly", "Hourly (÷ 8)", { num: 1, fmt: inr })];
        g.rows.forEach(function (r) { r.cells.forEach(function (c, ci) { rows.push({ cat: r.label, zone: g.columns[ci], basic: c.b, vda: c.v, daily: c.t, monthly: c.t * D.daysPerMonth, hourly: c.t / 8, cmp: r.label + ", " + g.columns[ci] }); }); });
      }
    } else {
      var s = D.states[j]; info = s; title = "All scheduled employments"; eff = s.effective;
      if (s.status !== "pending") {
        if (per === "cur") {
          if (j === "delhi") {
            cols = [C("cat", "Skill category"), C("prev", "Rate on 1 Oct 2024 (₹/month)", { num: 1, fmt: inr }), C("da", "DA from 1 Apr 2025 (₹/month)", { num: 1, fmt: inr }), C("monthly", "Minimum wage (₹/month)", { num: 1, fmt: inr }), C("daily", "Per day (₹)", { num: 1, fmt: inr }), C("hourly", "Hourly (÷ 208)", { num: 1, fmt: inr })];
            s.tables.forEach(function (t) { t.rows.forEach(function (r) { rows.push({ cat: r[0], prev: r[1], da: r[2], monthly: r[3], daily: r[4], hourly: r[3] / HOURS }); }); });
          } else {
            cols = [C("cat", "Skill category"), C("monthly", "Minimum wage (₹/month)", { num: 1, fmt: inr }), C("daily", "Per day (₹)", { num: 1, fmt: inr }), C("hourly", "Hourly (÷ 208)", { num: 1, fmt: inr })];
            s.tables[0].rows.forEach(function (r) { var m = parseFloat(String(r[1]).replace(/,/g, "")), d = parseFloat(String(r[2]).replace(/,/g, "")); rows.push({ cat: r[0], monthly: m, daily: d, hourly: m / HOURS }); });
          }
        } else {
          var ep = (s.earlier || []).filter(function (x) { return x.id === per; })[0]; eff = ep.effective; info = { notification: ep.note, source: s.source, effective: ep.effective, status: "official" };
          cols = [C("cat", "Skill category"), C("monthly", "Minimum wage (₹/month)", { num: 1, fmt: inr }), C("hourly", "Hourly (÷ 208)", { num: 1, fmt: inr })];
          ep.rows.forEach(function (r) { rows.push({ cat: r[0], monthly: r[1], hourly: r[1] / HOURS }); });
        }
      }
    }
    rows.forEach(function (r) { if (r.monthly !== undefined && !r.cmp) r.cmp = r.cat; });
    return { j: j, cols: cols || [], rows: rows, title: title, eff: eff, info: info };
  }

  function draw() {
    model = makeModel(); var j = model.j, jn = JUR.filter(function (x) { return x[0] === j; })[0][1];
    $("mw-title").textContent = "Latest minimum wages for " + (j === "central" ? "the central sphere" : jn) + (model.title ? ": " + model.title : "");
    $("mw-eff").innerHTML = model.eff ? "Effective from date: <strong>" + esc(short1(model.eff)) + "</strong>" : "";
    var i = model.info, warn = j !== "central" && D.states[j].status === "reported" && $("mw-per").value === "cur" ? '<span class="mw-chip warn">Reported figures: gazette copy not yet attached</span>' : "";
    $("mw-meta").innerHTML = i ? '<div class="mw-metabar"><span class="mw-chip">Verified ' + esc(D.verified) + "</span>" + warn + '<a href="' + esc(i.source) + '" target="_blank" rel="noopener">Official notification ↗</a><a href="/minimum-wages/' + j + '/">Full page</a></div><p class="mw-sub">' + esc(i.notification) + "</p>" : "";
    render(); drawCheck();
  }

  function render() {
    var wrap = $("mw-wrap"), q = $("mw-q").value.trim().toLowerCase();
    if (!model.cols.length) {
      var s = D.states[model.j];
      wrap.innerHTML = '<div class="mw-pending"><strong>' + esc(s.name) + ": rates are not published here yet.</strong><p>" + esc(s.note) + '</p><p><a href="' + esc(s.source) + '" target="_blank" rel="noopener">Official Labour Department site ↗</a></p></div>';
      $("mw-count").textContent = ""; $("mw-pager").innerHTML = ""; return;
    }
    var rows = model.rows.filter(function (r) { return !q || model.cols.some(function (c) { return String(r[c.key]).toLowerCase().indexOf(q) > -1; }); });
    if (st.key) rows.sort(function (a, b) { var x = a[st.key], y = b[st.key]; return (typeof x === "number" ? x - y : String(x).localeCompare(String(y))) * st.dir; });
    var total = rows.length, pages = Math.max(1, Math.ceil(total / st.size)); if (st.page > pages) st.page = pages;
    var from = (st.page - 1) * st.size, view = rows.slice(from, from + st.size);
    wrap.innerHTML = "<table><thead><tr>" + model.cols.map(function (c) {
      var on = st.key === c.key, sort = on ? (st.dir > 0 ? "ascending" : "descending") : "none";
      return '<th class="sortable' + (c.num ? " n" : "") + '" scope="col" aria-sort="' + sort + '"><button type="button" data-k="' + c.key + '">' + esc(c.label) + '<i class="' + (on ? (st.dir > 0 ? "up" : "down") : "") + '"></i></button></th>';
    }).join("") + "</tr></thead><tbody>" + (view.length ? view.map(function (r) {
      return "<tr>" + model.cols.map(function (c, i) { var v = r[c.key]; return '<td class="' + (c.num ? "n" : "") + '">' + (c.fmt ? "<b>" + c.fmt(v) + "</b>" : (typeof v === "number" ? num(v) : esc(v))) + "</td>"; }).join("") + "</tr>";
    }).join("") : '<tr><td colspan="' + model.cols.length + '">No category matches your search.</td></tr>') + "</tbody></table>";
    $("mw-count").textContent = total ? "Showing " + (from + 1) + " to " + (from + view.length) + " of " + total + " wages" : "Showing 0 wages";
    var pg = '<button type="button" data-p="' + (st.page - 1) + '"' + (st.page === 1 ? " disabled" : "") + ">Previous</button>";
    for (var p = 1; p <= pages; p++) pg += '<button type="button" data-p="' + p + '"' + (p === st.page ? ' class="on" aria-current="page"' : "") + ">" + p + "</button>";
    pg += '<button type="button" data-p="' + (st.page + 1) + '"' + (st.page === pages ? " disabled" : "") + ">Next</button>";
    $("mw-pager").innerHTML = pages > 1 ? pg : "";
    wrap.querySelectorAll("th button").forEach(function (b) { b.addEventListener("click", function () { var k = b.getAttribute("data-k"); st.dir = st.key === k ? -st.dir : 1; st.key = k; st.page = 1; render(); }); });
    $("mw-pager").querySelectorAll("button").forEach(function (b) { b.addEventListener("click", function () { st.page = +b.getAttribute("data-p"); render(); }); });
  }

  function drawCheck() {
    var el = $("mw-check"), list = model.rows.filter(function (r) { return r.monthly !== undefined; });
    if (!list.length) { el.innerHTML = ""; return; }
    el.innerHTML = '<div class="mw-check-card"><h3>Check your wage</h3><div class="mw-bar2"><label>Compare with<select id="mw-cmp">' + list.map(function (r, i) { return '<option value="' + i + '">' + esc(r.cmp) + " (" + inr(r.monthly) + " / month)</option>"; }).join("") + "</select></label>" +
      '<label>Total monthly wage you pay (basic + dearness allowance, ₹)<input id="mw-wage" type="number" min="0" inputmode="numeric" placeholder="e.g. 18000"></label></div><div id="mw-verdict" role="status"></div></div>';
    var go = function () {
      var v = parseFloat($("mw-wage").value), r = list[+$("mw-cmp").value], out = $("mw-verdict");
      if (!v) { out.className = ""; out.textContent = ""; return; }
      if (v >= r.monthly) { out.className = "mw-verdict mw-ok"; out.textContent = "Meets the minimum wage for this category (" + inr(v - r.monthly) + " above)."; }
      else { out.className = "mw-verdict mw-bad"; out.textContent = "Below the minimum wage by " + inr(r.monthly - v) + " per month (" + Math.round((r.monthly - v) / r.monthly * 100) + "% short). Review your pay structure."; }
      push("minwage_check", { meets: v >= r.monthly });
    };
    $("mw-wage").addEventListener("input", go); $("mw-cmp").addEventListener("input", go);
  }
})();
