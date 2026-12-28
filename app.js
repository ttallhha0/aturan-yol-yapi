const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const HAREKET = !matchMedia("(prefers-reduced-motion: reduce)").matches;
// Menü
const mb = $(".menu-ac"), menu = ac => { document.body.classList.toggle("acik", ac); mb.setAttribute("aria-expanded", ac); mb.textContent = ac ? "Kapat" : "Menü"; };
mb.onclick = () => menu(!document.body.classList.contains("acik"));
addEventListener("keydown", e => { if (e.key === "Escape") menu(false); });

// Harita
const NS = "http://www.w3.org/2000/svg";
const merkez = il => { const c = $(`#harita .nk[data-il="${il}"] circle`); return c && [+c.getAttribute("cx"), +c.getAttribute("cy")]; };
// Seçilen ile, merkezin bulunduğu Ankara'dan çizgi çekilir
function hat(il) {
  $("#harita .hat")?.remove();
  const a = merkez("Ankara"), b = il && il !== "Ankara" && merkez(il); if (!b) return;
  const p = document.createElementNS(NS, "path"), dx = b[0] - a[0], dy = b[1] - a[1], u = Math.hypot(dx, dy);
  p.setAttribute("d", `M${a}Q${(a[0] + b[0]) / 2 - Math.abs(dy) * .12} ${(a[1] + b[1]) / 2 - u * .28} ${b}`);
  p.setAttribute("pathLength", 1); p.setAttribute("class", "hat"); $("#harita .nk").before(p);
}
const isaretle = il => { $$("#harita .il, #harita .nk").forEach(e => e.classList.toggle("sec", e.dataset.il === il)); hat(il); };
// Açılışta iller batıdan doğuya belirir
$$("#harita .nk").forEach(g => {
  const c = g.querySelector("circle"), h = c.cloneNode(); h.setAttribute("class", "hale"); g.prepend(h);
  const t = (.35 + c.getAttribute("cx") / 900).toFixed(2) + "s"; g.style.setProperty("--t", t);
  $(`#harita .il[data-il="${g.dataset.il}"]`).style.setProperty("--t", t);
});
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
  sec("Bolu");
  // Kullanıcı dokunana kadar harita illeri sırayla gezer
  const TUR = ["İzmir", "Malatya", "Ankara", "Şırnak", "Sakarya", "Gaziantep", "Kayseri", "Bolu"], kap = $(".kapak"), dur = $(".dur");
  let k = 0, gez = HAREKET && innerWidth > 860, uzerinde = false, gorunur = true, film;
  const bitir = () => { gez = false; $("#secim").setAttribute("aria-live", "polite"); };
  haritaBagla(il => { bitir(); sec(il); });
  if (gez) {
    dur.hidden = false;
    if (!navigator.connection?.saveData) {
      film = Object.assign(document.createElement("video"), { muted: true, loop: true, playsInline: true, src: $(".fon").dataset.film });
      film.oncanplay = () => film.classList.add("hazir"); $(".fon").append(film); film.play().catch(() => {});
    }
    ["mouseenter", "focusin"].forEach(o => $("#secim").addEventListener(o, () => uzerinde = true));
    ["mouseleave", "focusout"].forEach(o => $("#secim").addEventListener(o, () => uzerinde = false));
    new IntersectionObserver(([g]) => { gorunur = g.isIntersecting; if (film && !kap.classList.contains("durdu")) gorunur ? film.play().catch(() => {}) : film.pause(); }).observe(kap);
    setInterval(() => { if (gez && gorunur && !uzerinde && !document.hidden) sec(TUR[k++ % TUR.length]); }, 4200);
    dur.onclick = () => {
      const d = kap.classList.toggle("durdu"); dur.textContent = d ? "Hareketi başlat" : "Hareketi durdur";
      if (d) { bitir(); film?.pause(); } else { gez = true; $("#secim").removeAttribute("aria-live"); film?.play(); }
    };
  } else bitir();
}
// Projeler
if ($("#ilsec")) {
  const q = new URLSearchParams(location.search), d = { il: q.get("il") || "", tur: q.get("tur") || "" }, S = $("#ilsec");
  const uygula = yaz => yaz && HAREKET && document.startViewTransition ? document.startViewTransition(() => suz(yaz)) : suz(yaz);
  const suz = yaz => {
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

// Üst menü gölgesi
const ust = $(".ust"), kay = () => ust.classList.toggle("golge", scrollY > 40); addEventListener("scroll", kay, { passive: true }); kay();

// Kaydırdıkça beliren bölümler
const BEL = ".bas,.alan>a,.liste .satir,.ref li,.iki>*,.metin>section,.fa h3,.ilgili a,.belge article,.gal a,.cagri .ic>*,.rakam dl>div,.bilgi div,.mad li,.sema>b,.sema>div>div";
const goster = el => {
  el.classList.add("gor");
  el.querySelectorAll("[data-say]").forEach(d => {
    const son = +d.dataset.say, ilk = son > 1000 ? son - 40 : 0, t0 = performance.now();
    const adim = t => { const x = Math.min((t - t0) / 1300, 1); d.textContent = Math.round(ilk + (son - ilk) * (1 - (1 - x) ** 4)); if (x < 1) requestAnimationFrame(adim); };
    requestAnimationFrame(adim);
  });
};
if (HAREKET && "IntersectionObserver" in window) {
  const io = new IntersectionObserver(l => {
    l.filter(g => g.isIntersecting).forEach((g, i) => { g.target.style.setProperty("--g", Math.min(i, 7) * 70 + "ms"); goster(g.target); io.unobserve(g.target); });
  }, { rootMargin: "0px 0px -7% 0px" });
  $$(BEL).forEach(el => { el.classList.add("bel"); io.observe(el); });
}

// Yol yapım aşamaları: kaydırma ilerledikçe tabakalar yerine oturur
const A = $("#asama");
if (A) {
  if (!HAREKET) A.dataset.a = 4;
  else {
    A.classList.add("canli"); let bekle = false;
    const hesap = () => { bekle = false; const r = A.getBoundingClientRect(), x = -r.top / (r.height - innerHeight); A.dataset.a = x < -.12 ? 0 : Math.max(1, Math.min(4, Math.floor(x * 4.4) + 1)); A.style.setProperty("--x", Math.max(0, Math.min(1, x))); };
    addEventListener("scroll", () => { if (!bekle) { bekle = true; requestAnimationFrame(hesap); } }, { passive: true }); addEventListener("resize", hesap); hesap();
  }
}
