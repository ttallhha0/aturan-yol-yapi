const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
// Menü
const mb = $(".menu-ac"), menu = ac => { document.body.classList.toggle("acik", ac); mb.setAttribute("aria-expanded", ac); mb.textContent = ac ? "Kapat" : "Menü"; };
mb.onclick = () => menu(!document.body.classList.contains("acik"));
addEventListener("keydown", e => { if (e.key === "Escape") menu(false); });

// Harita
const isaretle = il => $$("#harita .il, #harita .nk").forEach(e => e.classList.toggle("sec", e.dataset.il === il));
function haritaBagla(sec) {
  const h = $("#harita"); if (!h) return;
  h.addEventListener("click", e => { const g = e.target.closest("[data-il]"); if (g) sec(g.dataset.il); });
  h.addEventListener("keydown", e => { if ((e.key === "Enter" || e.key === " ") && e.target.dataset.il) { e.preventDefault(); sec(e.target.dataset.il); } });
}
// Ana sayfa
if ($("#secim")) {
  const sec = il => {
    isaretle(il);
    const l = PROJELER.filter(p => p.i.includes(il));
    $("#secim").innerHTML = `<h2>${il} <span>${l.length} proje</span></h2><ul>${l.slice(0, 3).map(p => `<li><a href="projeler/${p.s}.html"><b>${p.a}</b><span>${p.m}</span></a></li>`).join("")}</ul>` +
      (l.length > 3 ? `<a class="tum" href="projeler.html?il=${encodeURIComponent(il)}">${il} projelerinin tümü</a>` : "");
  };
  haritaBagla(sec); sec("Bolu");
}
// Projeler
if ($("#ilsec")) {
  const q = new URLSearchParams(location.search), d = { il: q.get("il") || "", tur: q.get("tur") || "" }, S = $("#ilsec");
  const uygula = yaz => {
    let n = 0;
    $$(".plist .satir").forEach(a => { const g = (!d.il || a.dataset.il.split("|").includes(d.il)) && (!d.tur || a.dataset.tur.split(" ").includes(d.tur)); a.hidden = !g; n += g; });
    S.value = d.il; isaretle(d.il);
    $$(".turler button").forEach(b => b.setAttribute("aria-pressed", b.dataset.t === d.tur));
    $(".sonuc span").textContent = `${n} proje listeleniyor`; $("#temizle").hidden = !d.il && !d.tur; $(".bos-son").hidden = n > 0;
    if (yaz) { const u = new URLSearchParams(Object.entries(d).filter(x => x[1])); history.replaceState(null, "", location.pathname + (u.size ? "?" + u : "")); }
  };
  if (![...S.options].some(o => o.value === d.il)) d.il = "";
  if (!$$(".turler button").some(b => b.dataset.t === d.tur)) d.tur = "";
  haritaBagla(il => { d.il = d.il === il ? "" : il; uygula(1); });
  S.onchange = () => { d.il = S.value; uygula(1); };
  $(".turler").onclick = e => { const b = e.target.closest("button"); if (b) { d.tur = b.dataset.t; uygula(1); } };
  $("#temizle").onclick = () => { d.il = d.tur = ""; uygula(1); S.focus(); };
  uygula();
}
// Film
$$(".film").forEach(f => { const v = f.querySelector("video"), b = f.querySelector("button"); b.onclick = () => { b.remove(); v.controls = true; v.play(); v.focus(); }; });
// Görsel büyütme
const G = $$("[data-buyut]");
if (G.length) {
  const D = document.createElement("dialog"); D.className = "buyuk"; D.setAttribute("aria-label", "Büyük görsel");
  D.innerHTML = '<img alt=""><p></p><div><button data-y="-1">Önceki</button><button data-y="1">Sonraki</button><button data-y="0">Kapat</button></div>'; document.body.append(D);
  let k = 0; const goster = i => { k = (i + G.length) % G.length; const m = G[k].querySelector("img"); D.querySelector("img").src = G[k].href; D.querySelector("img").alt = m.alt; D.querySelector("p").textContent = m.alt; };
  G.forEach((a, i) => a.onclick = e => { e.preventDefault(); goster(i); D.showModal(); });
  D.onclick = e => { const y = e.target.dataset.y; if (y === "0" || e.target === D) D.close(); else if (y) goster(k + +y); };
  D.onkeydown = e => { if (e.key === "ArrowRight") goster(k + 1); if (e.key === "ArrowLeft") goster(k - 1); };
}
// Form
const F = $("#form");
if (F) F.onsubmit = e => {
  e.preventDefault(); const v = Object.fromEntries(new FormData(F));
  location.href = "mailto:info@aturan.com.tr?subject=" + encodeURIComponent(v.konu + (v.kurum ? " - " + v.kurum : "")) + "&body=" + encodeURIComponent(v.mesaj + "\n\n" + v.ad + (v.kurum ? "\n" + v.kurum : ""));
  F.querySelector(".not").textContent = "E-posta programınız açılmadıysa mesajınızı info@aturan.com.tr adresine gönderebilirsiniz.";
};
