const $ = s => document.querySelector(s);
const TUR = { yol: "Yol", kopru: "Köprü ve geçit", maden: "Maden ve kırmataş", altyapi: "Altyapı" };
const sayi = n => n.toLocaleString("tr-TR");
const olcu = p => p.km ? sayi(p.km) + " km" : p.olcu || "";
const ILLER = [...new Set(PROJELER.flatMap(p => p.iller))].sort((a, b) => a.localeCompare(b, "tr"));
const EN_UZUN = Math.max(...PROJELER.map(p => p.km || 0));
const biten = PROJELER.filter(p => !p.devam).length;

$("#ozet").textContent = `${ILLER.length} ilde ${biten} tamamlanan, ${PROJELER.length - biten} devam eden iş. Ayrıntısını görmek için işin üzerine dokunun.`;

// Liste
$("#liste").innerHTML = PROJELER.map((p, i) => `
  <details class="is" id="is-${i}" data-tur="${p.tur.join(" ")}">
    <summary>
      <span class="ad"><b>${p.ad}</b><span>${p.kurum}</span></span>
      <span class="yer">${p.iller.join(", ")}${p.devam ? "<i>Devam ediyor</i>" : ""}</span>
      <strong>${olcu(p)}</strong>
      ${p.km ? `<span class="yol" style="width:${(p.km / EN_UZUN * 100).toFixed(1)}%"></span>` : ""}
    </summary>
    <div class="ay"><p>${p.detay}</p><button data-git="${p.iller[0]}">Haritada göster</button></div>
  </details>`).join("");

// Süzgeç
const say = t => PROJELER.filter(p => p.tur.includes(t)).length;
$("#suz").innerHTML = `<button aria-pressed="true" data-t="">Tümü (${PROJELER.length})</button>` +
  Object.entries(TUR).map(([k, v]) => `<button aria-pressed="false" data-t="${k}">${v} (${say(k)})</button>`).join("");
function suz(t) {
  document.querySelectorAll("#suz button").forEach(b => b.setAttribute("aria-pressed", b.dataset.t === t));
  document.querySelectorAll(".is").forEach(d => d.hidden = !!t && !d.dataset.tur.split(" ").includes(t));
}
$("#suz").onclick = e => { const b = e.target.closest("button"); if (b) suz(b.dataset.t); };

// Harita
const yavas = () => matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";
$("#iller").innerHTML = ILLER.map(n => `<button data-il="${n}" aria-pressed="false">${n}</button>`).join("");
function sec(il) {
  document.querySelectorAll("#harita .il, #harita .nk").forEach(e => e.classList.toggle("sec", e.dataset.il === il));
  document.querySelectorAll("#iller button").forEach(b => {
    const s = b.dataset.il === il; b.setAttribute("aria-pressed", s);
    if (s) { const k = $("#iller"); k.scrollTo({ left: b.offsetLeft - k.offsetLeft - (k.clientWidth - b.offsetWidth) / 2, behavior: yavas() }); }
  });
  const isler = PROJELER.map((p, i) => ({ p, i })).filter(x => x.p.iller.includes(il));
  $("#kart").innerHTML = `<h2>${il}<span>${isler.length} iş</span></h2><ul>` + isler.map(({ p, i }) =>
    `<li><a href="#is-${i}" data-is="${i}"><b>${p.ad}</b><span>${[p.devam ? "Devam ediyor" : "", olcu(p)].filter(Boolean).join(", ") || p.tur.map(t => TUR[t]).join(", ")}</span></a></li>`).join("") + "</ul>";
  $("#kart").scrollTop = 0;
}
$("#harita").addEventListener("click", e => { const g = e.target.closest("[data-il]"); if (g) sec(g.dataset.il); });
$("#harita").addEventListener("keydown", e => {
  if ((e.key === "Enter" || e.key === " ") && e.target.dataset.il) { e.preventDefault(); sec(e.target.dataset.il); }
});
$("#iller").onclick = e => { const b = e.target.closest("button"); if (b) sec(b.dataset.il); };
$("#kart").onclick = e => {
  const a = e.target.closest("[data-is]"); if (!a) return;
  e.preventDefault(); suz("");
  const d = $("#is-" + a.dataset.is); d.open = true;
  d.scrollIntoView({ behavior: yavas(), block: "center" }); d.querySelector("summary").focus({ preventScroll: true });
};
$("#liste").onclick = e => {
  const b = e.target.closest("[data-git]"); if (!b) return;
  sec(b.dataset.git); $("#harita-bolumu").scrollIntoView({ behavior: yavas() });
};
sec(innerWidth > 860 ? "Bolu" : "İzmir");

// Menü
const mb = $(".menu-ac"), kapat = () => { document.body.classList.remove("acik"); mb.setAttribute("aria-expanded", "false"); };
mb.onclick = () => mb.setAttribute("aria-expanded", document.body.classList.toggle("acik"));
$("#menu").onclick = e => { if (e.target.closest("a")) kapat(); };
addEventListener("keydown", e => { if (e.key === "Escape") kapat(); });
