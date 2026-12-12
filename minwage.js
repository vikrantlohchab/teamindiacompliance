/* Minimum wage rate checker. Reads /data/minimum-wages.json (transcribed from official notifications). Runs in the browser; nothing is sent anywhere. */
(function () {
  var root = document.getElementById("mw"); if (!root) return;
  var D, inr = function (n) { return "₹" + Number(n).toLocaleString("en-IN", { maximumFractionDigits: 2 }); };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
  function shortName(n) { return n.split(" (")[0].replace(/^Construction or maintenance.*$/, "Construction and building operations"); }
  function opts(list, sel) { return list.map(function (x, i) { return '<option value="' + i + '"' + (i === sel ? " selected" : "") + ">" + esc(x) + "</option>"; }).join(""); }
  function push(ev, d) { try { window.dataLayer = window.dataLayer || []; var o = { event: ev }; for (var k in d) o[k] = d[k]; window.dataLayer.push(o); if (window.gtag) window.gtag("event", ev, d || {}); } catch (e) {} }

  fetch("/data/minimum-wages.json").then(function (r) { return r.json(); }).then(function (d) { D = d; render(); }).catch(function () {
    root.innerHTML = '<p>Sorry, the rate checker could not load. Please open one of the pages below.</p>';
  });

  function areaOf(city) {
    var c = city.trim().toLowerCase(); if (!c) return null;
    var inList = function (l) { return l.some(function (x) { return x.toLowerCase() === c; }); };
    if (inList(D.central.areaA)) return "A";
    if (inList(D.central.areaB)) return "B";
    return "C";
  }

  function render() {
    var juris = [["central", "Central sphere"], ["delhi", "Delhi"], ["haryana", "Haryana"], ["uttar-pradesh", "Uttar Pradesh"]];
    root.innerHTML =
      '<div class="mw-grid">' +
      '<label>Jurisdiction<select id="mw-j">' + juris.map(function (j, i) { return '<option value="' + j[0] + '">' + j[1] + "</option>"; }).join("") + "</select></label>" +
      '<label id="mw-l-emp">Employment<select id="mw-emp"></select></label>' +
      '<label id="mw-l-cat">Skill category<select id="mw-cat"></select></label>' +
      '<label id="mw-l-area">City or town<input id="mw-city" list="mw-cities" placeholder="e.g. Gurgaon, Noida, Panchkula" autocomplete="off"><span class="mw-hint" id="mw-areahint">Area A, B or C is picked from your city. Other places are Area C.</span></label>' +
      '<label id="mw-l-pos">Work location<select id="mw-pos"></select></label></div>' +
      '<datalist id="mw-cities">' + D.central.areaA.concat(D.central.areaB).map(function (c) { return '<option value="' + esc(c) + '">'; }).join("") + "</datalist>" +
      '<div id="mw-out"></div>';
    ["mw-j", "mw-emp", "mw-cat", "mw-city", "mw-pos"].forEach(function (id) { root.querySelector("#" + id).addEventListener("input", update); });
    root.querySelector("#mw-j").addEventListener("change", function () { fillCentral(); update(); });
    fillCentral(); update();
  }

  var $ = function (id) { return root.querySelector("#" + id); };
  function fillCentral() {
    var j = $("mw-j").value, g = D.central.groups;
    var central = j === "central", state = !central && D.states[j] && D.states[j].status !== "pending";
    $("mw-l-emp").style.display = central ? "" : "none"; $("mw-l-cat").style.display = central || state ? "" : "none";
    $("mw-l-area").style.display = "none"; $("mw-l-pos").style.display = "none";
    if (central) {
      $("mw-emp").innerHTML = opts(g.map(function (x) { return shortName(x.name); }), 0);
      fillCat();
    } else if (state) {
      var checks = D.states[j].checks; $("mw-cat").innerHTML = opts(checks.map(function (c) { return c.label; }), 0);
    }
  }
  function fillCat() {
    var g = D.central.groups[+$("mw-emp").value];
    $("mw-cat").innerHTML = opts(g.rows.map(function (r) { return r.label; }), 0);
    $("mw-l-area").style.display = g.zoned ? "" : "none"; $("mw-l-pos").style.display = g.zoned ? "none" : "";
    if (!g.zoned) $("mw-pos").innerHTML = opts(g.columns, 0);
  }

  var lastEmp = null;
  function update() {
    var j = $("mw-j").value, out = $("mw-out"), res = "";
    if (j === "central") {
      if ($("mw-emp").value !== lastEmp) { lastEmp = $("mw-emp").value; fillCat(); }
      var g = D.central.groups[+$("mw-emp").value], r = g.rows[+$("mw-cat").value] || g.rows[0], ci, areaTxt;
      if (g.zoned) {
        var a = areaOf($("mw-city").value); ci = a ? "ABC".indexOf(a) : 2;
        areaTxt = a ? "Area " + a + (D.central.areaA.concat(D.central.areaB).some(function (x) { return x.toLowerCase() === $("mw-city").value.trim().toLowerCase(); }) ? " (" + $("mw-city").value.trim() + ")" : " (all other areas)") : "Area C (enter a city to check)";
        $("mw-areahint").textContent = "Area A, B or C is picked from your city. Other places are Area C.";
      } else { ci = +$("mw-pos").value; areaTxt = g.columns[ci]; }
      var c = r.cells[ci], monthly = c.t * D.daysPerMonth;
      res = result(inr(c.t), "per day", inr(monthly), "per month (26 days)", monthly,
        shortName(g.name) + ", " + r.label + ", " + areaTxt + ". Basic " + inr(c.b) + " + VDA " + inr(c.v) + " per day.",
        D.central.effective, D.central.notification, D.central.source, "/minimum-wages/central/");
    } else {
      var s = D.states[j];
      if (s.status === "pending") {
        res = '<div class="mw-result"><strong>' + esc(s.name) + ': rates not published here yet.</strong><p class="mw-sub">' + esc(s.note) + '</p><p class="mw-sub"><a href="' + esc(s.source) + '" target="_blank" rel="noopener">Official UP Labour Department site</a> · <a href="/minimum-wages/uttar-pradesh/">Read more</a></p></div>';
      } else {
        var ck = s.checks[+$("mw-cat").value] || s.checks[0];
        res = result(inr(ck.monthly), "per month", "", "", ck.monthly, esc(s.name) + ", " + ck.label + ".", s.effective, s.notification, s.source, "/minimum-wages/" + j + "/", s.status === "reported");
      }
    }
    out.innerHTML = res; wire();
  }

  function result(big, bigL, big2, big2L, monthly, line, eff, notif, src, page, reported) {
    return '<div class="mw-result"><div class="mw-big"><div><b>' + big + "</b><span>" + bigL + "</span></div>" + (big2 ? "<div><b>" + big2 + "</b><span>" + big2L + "</span></div>" : "") + "</div>" +
      '<p class="mw-sub">' + line + " Effective " + esc(eff) + ".</p>" +
      (reported ? '<p class="mw-sub"><strong>Note:</strong> reported figure; the official gazette copy is not yet attached. Confirm with the Labour Department.</p>' : "") +
      '<p class="mw-sub">Source: ' + esc(notif) + ' · <a href="' + esc(src) + '" target="_blank" rel="noopener">official document</a> · <a href="' + page + '">full rate table</a> · verified ' + esc(D.verified) + "</p>" +
      '<div class="mw-check"><label for="mw-wage">Check your wage: total monthly wage you pay (basic + dearness allowance, ₹)</label><input id="mw-wage" type="number" min="0" inputmode="numeric" placeholder="e.g. ' + Math.round(monthly) + '" data-min="' + monthly + '"><div id="mw-verdict"></div></div></div>';
  }
  function wire() {
    var w = root.querySelector("#mw-wage"); if (!w) return;
    w.addEventListener("input", function () {
      var v = parseFloat(w.value), min = parseFloat(w.getAttribute("data-min")), el = root.querySelector("#mw-verdict");
      if (!v) { el.className = ""; el.textContent = ""; return; }
      if (v >= min) { el.className = "mw-verdict mw-ok"; el.textContent = "Meets the minimum wage (" + inr(v - min) + " above)."; }
      else { el.className = "mw-verdict mw-bad"; el.textContent = "Below the minimum wage by " + inr(min - v) + " per month (" + Math.round((min - v) / min * 100) + "% short). Review your pay structure."; }
      push("minwage_check", { meets: v >= min });
    });
  }
})();
