/* First-party UTM capture and scroll CTA. No cookies, no third-party requests. */
(function () {
  if (window.__scpUtm) return;
  window.__scpUtm = true;

  var KEYS = ["utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term"];
  var params;
  try { params = new URLSearchParams(window.location.search); } catch (e) { params = null; }

  var incoming = [];
  if (params) {
    for (var i = 0; i < KEYS.length; i++) {
      var value = params.get(KEYS[i]);
      if (value) incoming.push(KEYS[i] + "=" + value);
    }
  }

  var utm = incoming.join("&");
  var ref = "";
  try {
    if (incoming.length) sessionStorage.setItem("scp_utm", utm);
    utm = sessionStorage.getItem("scp_utm") || "";
    var currentRef = document.referrer || "";
    var refHost = "";
    try { refHost = currentRef ? new URL(currentRef).host : ""; } catch (e2) { refHost = ""; }
    if (currentRef && refHost && refHost !== window.location.host && !sessionStorage.getItem("scp_ref")) {
      sessionStorage.setItem("scp_ref", currentRef);
    }
    ref = sessionStorage.getItem("scp_ref") || "";
  } catch (e3) {
    ref = "";
  }

  var forms = document.getElementsByTagName("form");
  for (var f = 0; f < forms.length; f++) {
    var form = forms[f];
    var utmInput = form.querySelector('input[name="utm"]');
    if (!utmInput) {
      utmInput = document.createElement("input");
      utmInput.type = "hidden";
      utmInput.name = "utm";
      form.appendChild(utmInput);
    }
    utmInput.value = utm;
    var sourceInput = form.querySelector('input[name="source"]');
    if (!sourceInput) {
      sourceInput = document.createElement("input");
      sourceInput.type = "hidden";
      sourceInput.name = "source";
      form.appendChild(sourceInput);
    }
    if (!sourceInput.value) sourceInput.value = "snow-contract-pricer";
    if (ref && sourceInput.value.indexOf(ref) === -1) {
      sourceInput.value = sourceInput.value + " | " + ref;
    }
  }

  var branded = !!document.querySelector('link[rel="stylesheet"][href$="brand.css"]');
  var stickyOff = document.body && document.body.getAttribute("data-scp-sticky") === "off";
  if (!branded || stickyOff || window.top !== window.self) return;

  var me = document.currentScript;
  var src = me ? (me.getAttribute("src") || "") : "";
  var prefix = src.replace(/assets\/utm\.js(?:\?.*)?$/, "");
  if (!/^(\.\.\/)*$/.test(prefix)) prefix = "";

  var bar = document.createElement("div");
  bar.className = "scp-sticky";
  bar.id = "scp-sticky";
  bar.setAttribute("aria-hidden", "true");
  var cta = document.createElement("a");
  cta.className = "scp-sticky-cta";
  cta.href = prefix + "free-storm-table.html";
  cta.textContent = "Get the free 12-metro storm table + pricing worksheet / free demo";
  var note = document.createElement("p");
  var paid = document.createElement("a");
  paid.href = prefix + "index.html#pricing";
  paid.textContent = "See 2026-27 Season Pass $39, Team $99";
  note.appendChild(paid);
  bar.appendChild(cta);
  bar.appendChild(note);
  document.body.appendChild(bar);

  function update() {
    var doc = document.documentElement;
    var max = doc.scrollHeight - window.innerHeight;
    var on = max > 80 && (window.scrollY / max) >= 0.4;
    bar.classList.toggle("is-on", on);
    bar.setAttribute("aria-hidden", on ? "false" : "true");
    document.body.style.paddingBottom = on ? (bar.offsetHeight + 12) + "px" : "";
  }
  window.addEventListener("scroll", update, { passive: true });
  window.addEventListener("resize", update);
  update();
})();
