/* Minimum wage explorer: pick a state, see every category in a table, then check your own wage.
   Reads /data/minimum-wages.json (transcribed from official notifications). Runs in the browser; nothing is sent anywhere. */
(function () {
  var root = document.getElementById("mw"); if (!root) return;
  var D, rows = [], inr = function (n) { return "₹" + Number(n).toLocaleString("en-IN", { maximumFractionDigits: 2 }); };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
  var $ = function (id) { return root.querySelector("#" + id); };
  function push(ev, d) { try { window.dataLayer = window.dataLayer || []; var o = { event: ev }; for (var k in d) o[k] = d[k]; window.dataLayer.push(o); if (window.gtag) window.gtag("event", ev, d || {}); } catch (e) {} }
  function short(n) { return n.split(" (")[0].replace(/^Construction or maintenance.*$/, "Construction & buildings"); }
  var JUR = [["central", "Central sphere"], ["delhi", "Delhi"], ["haryana", "Haryana"], ["uttar-pradesh", "Uttar Pradesh"]];

  fetch("/data/minimum-wages.json").then(function (r) { return r.json(); }).then(function (d) { D = d; build(); })
    .catch(function () { root.innerHTML = "<p>Sorry, the minimum wage tables could not load. Please open one of the state pages below.</p>"; });

  function build() {
    var start = (location.hash || "").replace("#", ""); if (!JUR.some(function (j) { return j[0] === start; })) start = "central";
    root.innerHTML =
      '<div class="mw-bar">' +
      '<label>Select state<select id="mw-j">' + JUR.map(function (j) { return '<option value="' + j[0] + '"' + (j[0] === start ? " selected" : "") + ">" + j[1] + "</option>"; }).join("") + "</select></label>" +
      '<label id="mw-l-emp">Scheduled employment<select id="mw-emp">' + D.central.groups.map(function (g, i) { return '<option value="' + i + '">' + esc(short(g.name)) + "</option>"; }).join("") + '<option value="piece">Stone mines (piece rates)</option></select></label>' +
      '<label id="mw-l-area">Area<select id="mw-area"><option value="">All areas (A, B, C)</option><option value="0">Area A</option><option value="1">Area B</option><option value="2">Area C</option></select></label>' +
      '<label>Search category<input id="mw-q" type="search" placeholder="e.g. skilled, clerical" autocomplete="off"></label></div>' +
      '<div id="mw-meta"></div><p class="mw-swipe" aria-hidden="true">Swipe the table sideways to see all columns →</p><div class="tbl mw-t" id="mw-wrap"></div><div id="mw-check"></div>';
    ["mw-emp", "mw-area", "mw-q"].forEach(function (id) { $(id).addEventListener("input", draw); });
    $("mw-j").addEventListener("change", function () { try { history.replaceState(null, "", "#" + $("mw-j").value); } catch (e) {} push("minwage_state", { state: $("mw-j").value }); draw(); });
    draw();
  }

  function meta(j) {
    var c = j === "central" ? D.central : D.states[j];
    var eff = c.effective, src = c.source, n = c.notification;
    var warn = j !== "central" && D.states[j].status === "reported" ? '<span class="mw-chip warn">Reported figures: gazette copy not yet attached</span>' : "";
    return '<div class="mw-metabar"><span class="mw-chip">Effective ' + esc(eff) + '</span><span class="mw-chip">Verified ' + esc(D.verified) + "</span>" + warn +
      '<a href="' + esc(src) + '" target="_blank" rel="noopener">Official notification ↗</a><a href="/minimum-wages/' + j + '/">Full page</a></div><p class="mw-sub">' + esc(n) + "</p>";
  }

  function th(list) { return "<thead><tr>" + list.map(function (h) { return "<th>" + esc(h) + "</th>"; }).join("") + "</tr></thead>"; }
  function draw() {
    var j = $("mw-j").value, q = $("mw-q").value.trim().toLowerCase(), html = "";
    rows = [];
    var central = j === "central", piece = central && $("mw-emp").value === "piece";
    $("mw-l-emp").style.display = central ? "" : "none";
    var g = central && !piece ? D.central.groups[+$("mw-emp").value] : null;
    $("mw-l-area").style.display = g && g.zoned ? "" : "none";
    $("mw-meta").innerHTML = meta(j);

    if (central && piece) {
      var p = D.central.piece;
      html = "<table>" + th(["Item of work", "Basic (₹)", "VDA (₹)", "Total (₹)"]) + "<tbody>" +
        p.rows.filter(function (r) { return !q || r[0].toLowerCase().indexOf(q) > -1; }).map(function (r) { return "<tr><td>" + esc(r[0]) + "</td><td>" + r[1].toLocaleString("en-IN") + "</td><td>" + r[2].toLocaleString("en-IN") + "</td><td><b>" + inr(r[1] + r[2]) + "</b></td></tr>"; }).join("") + "</tbody></table><p class=\"mw-sub\">" + esc(p.note) + "</p>";
    } else if (central) {
      var af = $("mw-area").value; var body = "";
      g.rows.forEach(function (r) {
        if (q && r.label.toLowerCase().indexOf(q) < 0) return;
        r.cells.forEach(function (c, ci) {
          if (g.zoned && af !== "" && +af !== ci) return;
          var monthly = c.t * D.daysPerMonth, where = g.columns[ci];
          rows.push({ label: r.label + ", " + where, monthly: monthly });
          body += "<tr><td>" + esc(r.label) + "</td><td>" + esc(where) + "</td><td>" + c.b + "</td><td>" + c.v + "</td><td><b>" + inr(c.t) + "</b></td><td>" + inr(monthly) + "</td><td>" + inr(c.t / 8) + "</td></tr>";
        });
      });
      html = "<table>" + th(["Skill category", g.zoned ? "Area" : "Work location", "Basic (₹/day)", "VDA (₹/day)", "Minimum wage (₹/day)", "Monthly (26 days)", "Hourly (÷ 8)"]) + "<tbody>" + (body || '<tr><td colspan="7">No category matches your search.</td></tr>') + "</tbody></table>" +
        '<p class="mw-sub">Area A: ' + esc(D.central.areaA.join(", ")) + ". Area B: see the full page. All other areas are Area C.</p>";
    } else {
      var s = D.states[j];
      if (s.status === "pending") {
        html = '<div class="mw-pending"><strong>' + esc(s.name) + ': rates are not published here yet.</strong><p>' + esc(s.note) + '</p><p><a href="' + esc(s.source) + '" target="_blank" rel="noopener">Official UP Labour Department site ↗</a></p></div>';
      } else {
        s.tables.forEach(function (t) {
          html += '<h3 class="mw-tt">' + esc(t.name) + "</h3><table>" + th(t.head) + "<tbody>" + t.rows.map(function (r) {
            if (q && r[0].toLowerCase().indexOf(q) < 0) return "";
            var monthly = parseFloat(String(r[r.length === 3 ? 1 : 3]).replace(/,/g, ""));
            rows.push({ label: r[0], monthly: monthly });
            return "<tr>" + r.map(function (c, i) { return "<td>" + (i === 0 ? esc(c) : (typeof c === "number" ? inr(c) : "₹" + c)) + "</td>"; }).join("") + "</tr>";
          }).join("") + "</tbody></table>";
        });
        if (!rows.length) html += '<p class="mw-sub">No category matches your search.</p>';
        html += '<p class="mw-sub">' + esc(s.note) + "</p>";
      }
    }
    $("mw-wrap").innerHTML = html;
    drawCheck();
  }

  function drawCheck() {
    var el = $("mw-check");
    if (!rows.length) { el.innerHTML = ""; return; }
    el.innerHTML = '<div class="mw-check-card"><h3>Check your wage</h3><div class="mw-bar2"><label>Compare with<select id="mw-cmp">' + rows.map(function (r, i) { return '<option value="' + i + '">' + esc(r.label) + " (" + inr(r.monthly) + " / month)</option>"; }).join("") + '</select></label>' +
      '<label>Total monthly wage you pay (basic + dearness allowance, ₹)<input id="mw-wage" type="number" min="0" inputmode="numeric" placeholder="e.g. 18000"></label></div><div id="mw-verdict" role="status"></div></div>';
    var go = function () {
      var v = parseFloat($("mw-wage").value), r = rows[+$("mw-cmp").value], out = $("mw-verdict");
      if (!v) { out.className = ""; out.textContent = ""; return; }
      if (v >= r.monthly) { out.className = "mw-verdict mw-ok"; out.textContent = "Meets the minimum wage for this category (" + inr(v - r.monthly) + " above)."; }
      else { out.className = "mw-verdict mw-bad"; out.textContent = "Below the minimum wage by " + inr(r.monthly - v) + " per month (" + Math.round((r.monthly - v) / r.monthly * 100) + "% short). Review your pay structure."; }
      push("minwage_check", { meets: v >= r.monthly });
    };
    $("mw-wage").addEventListener("input", go); $("mw-cmp").addEventListener("input", go);
  }
})();
