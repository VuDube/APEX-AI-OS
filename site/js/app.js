/* APEX-AI-OS marketplace renderer.
   Reads only same-origin generated catalogue JSON (../catalog/ when served
   from Pages root this file lives at /js/app.js; catalogue at /catalog/).
   No third-party requests, no storage of user input, no secret handling.
   Status labels are rendered verbatim from the data — the page never
   upgrades or decorates statuses. */
(function () {
  "use strict";

  var CATALOG_BASE = "../catalog/";
  // When Pages serves /catalog/… from the repo root, app.js lives at /js/.
  // Support both /site/ preview (../catalog) and root deployment fallback.
  var bases = [CATALOG_BASE, "catalog/"];

  function el(id) { return document.getElementById(id); }

  function fetchFirst(paths) {
    var i = 0;
    function tryNext() {
      if (i >= paths.length) throw new Error("catalogue not reachable at known paths");
      return fetch(paths[i++]).then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      });
    }
    function attempt() {
      return tryNext().catch(function (e) {
        if (i < paths.length) return attempt();
        throw e;
      });
    }
    return attempt();
  }

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }

  var state = { items: [], compat: [], q: "", kind: "", host: "" };

  function setStatus(msg, isError) {
    var s = el("status");
    s.textContent = msg;
    s.className = isError ? "status error" : "status";
    s.hidden = !msg;
  }

  function buildHostFilter(compat) {
    var sel = el("f-host");
    compat.slice().sort(function (a, b) { return a.host < b.host ? -1 : 1; }).forEach(function (c) {
      var o = document.createElement("option");
      o.value = c.host; o.textContent = c.host;
      sel.appendChild(o);
    });
  }

  function badgeClass(status) {
    if (status === "schema_validated") return "badge ok";
    if (status === "not_assessed" || status === "planned" || status === "implemented") return "badge warn";
    return "badge";
  }

  function matches(it) {
    if (state.kind && it.kind !== state.kind) return false;
    // Host filter uses the host-level matrix (per-capability overrides do not
    // exist at foundation); every capability inherits it, so any host matches.
    if (state.host && state.compat.length === 0) return false;
    if (state.q) {
      var q = state.q.toLowerCase();
      var hay = (it.id + " " + it.title + " " + it.description + " " + it.category).toLowerCase();
      if (hay.indexOf(q) === -1) return false;
    }
    return true;
  }

  function render() {
    var cards = el("cards");
    cards.innerHTML = "";
    var list = state.items.filter(matches);
    el("empty").hidden = list.length !== 0;
    setStatus("", false);
    list.forEach(function (it) {
      var div = document.createElement("div");
      div.className = "card";
      var hostRows = state.compat.map(function (c) {
        return '<tr><td>' + esc(c.host) + '</td><td>' + esc(c.tier) + '</td><td><span class="' +
               badgeClass(c.status) + '">' + esc(c.status) + '</span></td></tr>';
      }).join("");
      div.innerHTML =
        "<h3>" + esc(it.title) + ' <span class="kind">' + esc(it.kind) + "</span></h3>" +
        "<p>" + esc(it.description) + "</p>" +
        '<div class="meta">id <code>' + esc(it.id) + "</code> · v" + esc(it.version) +
        " · " + esc(it.category) + " · licence " + esc(it.license) +
        " · provenance " + esc(it.provenance) + " · risk " + esc(it.risk_tier) + "</div>" +
        '<div class="badges"><span class="' + badgeClass(it.status) + '">' + esc(it.status) + "</span>" +
        '<span class="badge" title="SHA-256 of the canonical source document">sha256 ' +
        esc(String(it.content_sha256).slice(0, 10)) + "…</span></div>" +
        '<details class="hosts"><summary>Host compatibility matrix (' + state.compat.length + " hosts)</summary>" +
        '<table><thead><tr><th>Host</th><th>Tier</th><th>Status</th></tr></thead><tbody>' + hostRows + "</tbody></table>" +
        '<p class="meta">Host-level matrix: every capability inherits it until an adapter records a tested per-capability override. Install guidance lives in the repository adapters/ directory; this page never reports installation.</p>' +
        "</details>";
      cards.appendChild(div);
    });
  }

  function bind() {
    el("q").addEventListener("input", function (e) { state.q = e.target.value.trim(); render(); });
    el("f-kind").addEventListener("change", function (e) { state.kind = e.target.value; render(); });
    el("f-host").addEventListener("change", function (e) { state.host = e.target.value; render(); });
    el("clear").addEventListener("click", function () {
      state.q = ""; state.kind = ""; state.host = "";
      el("q").value = ""; el("f-kind").value = ""; el("f-host").value = "";
      render();
    });
  }

  function pathCandidates(name) {
    var list = [];
    bases.forEach(function (b) { list.push(b + name); });
    return list;
  }

  fetchFirst(pathCandidates("compatibility.json")).then(function (compat) {
    state.compat = (compat && compat.items) || [];
    buildHostFilter(state.compat);
    render();
  }).catch(function () { /* compatibility matrix optional for rendering */ });

  fetchFirst(pathCandidates("catalog.json")).then(function (catalog) {
    state.items = catalog.items || [];
    var counts = catalog.counts || {};
    el("updated").textContent =
      "Catalogue build " + String(catalog.repo_commit || "").slice(0, 10) +
      " · " + (counts.skills || 0) + " skills, " + (counts.agents || 0) + " agents, " +
      (counts.workflows || 0) + " workflows · generator v" + catalog.generator_version +
      " · static snapshot, not a live service";
    render();
  }).catch(function (e) {
    setStatus("Catalogue unavailable: " + e.message +
      ". This page requires the generated catalogue next to it (see repository INSTALL.md).", true);
  });

  bind();
})();
