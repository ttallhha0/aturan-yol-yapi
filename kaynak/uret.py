"""Siteyi üretir:  python3 kaynak/uret.py
Proje eklemek için kaynak/projeler.json dosyasına satır ekleyip yeniden çalıştırın."""
import json,re,html,shutil,sys
from pathlib import Path
K=Path(__file__).resolve().parent;sys.path.insert(0,str(K));sys.dont_write_bytecode=True
from yol import BOLUM as ASAMA
C=K.parent
TABAN='/aturan-yol-yapi/'   # yalnızca 404 sayfası kullanır; kendi alan adında '/' yapın
P=json.loads((K/'projeler.json').read_text());SVG=(K/'harita.svg').read_text()
TUR={'yol':'Karayolu','kopru':'Köprü ve kavşak','altyapi':'Altyapı','maden':'Maden ve kırmataş'}
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.replace('I','ı').replace('İ','i').lower().translate(str.maketrans('çğıöşüâ','cgiosua'))).strip('-')
def tr(x): return f'{x:g}'.replace('.',',')
for p in P: p['s']=slug(p['ad']);p['m']=tr(p['km'])+' km' if 'km' in p else p.get('olcu','')
assert len({p['s'] for p in P})==len(P)
alf='abcçdefgğhıijklmnoöprsştuüvyz'
ILLER=sorted({i for p in P for i in p['iller']},key=lambda s:[alf.find(c) for c in s.replace('I','ı').replace('İ','i').lower()])
for i in ILLER: assert f'class="il" data-il="{i}"' in SVG,f'{i} haritada işaretli değil'
BITEN=sum(not p.get('devam') for p in P);UZUN=max(p.get('km',0) for p in P)
TEL='<a href="tel:+903122311772">0312 231 17 72</a>';MAIL='<a href="mailto:info@aturan.com.tr">info@aturan.com.tr</a>'
NAV=[('kurumsal.html','Kurumsal'),('faaliyet-alanlari.html','Faaliyet alanları'),('projeler.html','Projeler'),('belgeler.html','Belgeler'),('galeri.html','Galeri'),('iletisim.html','İletişim')]
OK='<svg class="ok" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 10h13M11 5l5 5-5 5"/></svg>'

def sayfa(yol,baslik,acik,govde,r='',aktif=''):
    nav=''.join(f'<a href="{r}{u}"{" aria-current=page" if u==aktif else ""}>{t}</a>' for u,t in NAV)
    t=f'{baslik} | Aturan Yol Yapı' if baslik else 'Aturan Yol Yapı | Karayolu, köprü, altyapı ve maden işleri'
    (C/yol).parent.mkdir(exist_ok=True)
    (C/yol).write_text(f'''<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{t}</title><meta name="description" content="{html.escape(acik)}"><meta property="og:title" content="{t}"><meta property="og:description" content="{html.escape(acik)}"><meta property="og:type" content="website"><meta property="og:locale" content="tr_TR">
<script>document.documentElement.classList.add("js")</script><meta name="theme-color" content="#0f3a35"><link rel="icon" href="{r}img/favicon.png"><link rel="preload" href="{r}font/archivo-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{r}style.css"></head>
<body><a class="atla" href="#icerik">İçeriğe geç</a>
<div class="serit-ust"><div class="ic"><span>Maltepe Mah. Özveren Cad. No: 14/7, Çankaya, Ankara</span><span>{MAIL}{TEL}</span></div></div>
<header class="ust"><div class="ic"><a class="marka" href="{r}index.html"><img src="{r}img/logo.png" alt="" width="73" height="59"><span><b>Aturan</b>Yol Yapı İnşaat</span></a>
<nav id="menu" aria-label="Ana menü">{nav}</nav><a class="ara" href="tel:+903122311772">Ara</a><button class="menu-ac" aria-expanded="false" aria-controls="menu">Menü</button></div></header>
<main id="icerik">{govde}</main>
<footer><div class="ic alt"><div><b>Aturan Yol Yapı</b><p>Aturan Yol Yapı İnşaat Maden Taahhüt Turizm Tekstil Nakliyat Tarım Orman Ürünleri Sanayi ve Ticaret Ltd. Şti.</p></div>
<div><b>Site</b>{''.join(f'<a href="{r}{u}">{t}</a>' for u,t in NAV)}</div>
<div><b>Faaliyet alanları</b>{''.join(f'<a href="{r}faaliyet-alanlari.html#{k}">{v}</a>' for k,v in TUR.items())}</div>
<div><b>İletişim</b>{TEL}{MAIL}<p>Maltepe Mah. Özveren Cad. No: 14/7<br>Çankaya, Ankara</p></div></div>
<div class="ic son"><span>© 2026 Aturan Yol Yapı. Tüm hakları saklıdır.</span><a href="{r}gizlilik.html">Gizlilik</a></div></footer>
<script src="{r}app.js"></script></body></html>
''')
def banner(b,alt='',img='banner-kavsak.jpg',r='',iz=None):
    iz=iz or [('index.html','Ana sayfa')]
    return f'<section class="banner"><img src="{r}img/{img}" alt=""><div class="ic"><nav class="iz" aria-label="Sayfa yolu">{"".join(f"<a href={chr(34)}{r}{u}{chr(34)}>{t}</a>" for u,t in iz)}</nav><h1>{b}</h1>{f"<p>{alt}</p>" if alt else ""}</div></section>'
def satir(p,r=''):
    yol=f'<i class="yol" style="width:{p["km"]/UZUN*100:.1f}%"></i>' if 'km' in p else ''
    return f'<a class="satir" href="{r}projeler/{p["s"]}.html" data-tur="{" ".join(p["tur"])}" data-il="{"|".join(p["iller"])}"><span class="ad"><b>{p["ad"]}</b><span>{p["kurum"]}</span></span><span class="yer">{", ".join(p["iller"])}</span><span class="dr{" sur" if p.get("devam") else ""}">{"Devam ediyor" if p.get("devam") else "Tamamlandı"}</span><strong>{p["m"]}</strong>{yol}</a>'
def harita(secili=None):
    if not secili: return SVG
    s=re.sub(r'<path class="il" data-il="([^"]+)"[^>]*? d="',lambda m:f'<path class="{"il sec" if m[1] in secili else "bos"}" d="',SVG)
    s=re.sub(r'<g class="nk" data-il="([^"]+)">.*?</g>',lambda m:m[0] if m[1] in secili else '',s)
    return s.replace('id="harita"','class="mini"').replace('role="group" aria-label="İş yaptığımız iller haritası"',f'role="img" aria-label="Haritada {", ".join(secili)}"')
def bul(k): return next(p for p in P if k in p['ad'])
ONE=[bul(k) for k in ('Selçuk','Nallıhan','Sakarya','Deveci','Keçiören')]
KAMU=['Karayolları 2. Bölge Müdürlüğü','Karayolları 4. Bölge Müdürlüğü','Karayolları 5. Bölge Müdürlüğü','Karayolları 15. Bölge Müdürlüğü','Devlet Su İşleri 7. Bölge Müdürlüğü','Ankara Büyükşehir Belediyesi','Şırnak İl Özel İdaresi','Karaman Belediyesi','Şehitkamil Belediyesi','Hacettepe Üniversitesi','Çerkeş Köylere Hizmet Götürme Birliği']
OZEL=['Ankara Sanayi Odası 1. OSB','Sakarya 3. OSB','Hekimhan Madencilik','Özkoyuncu Madencilik']
film='<div class="film"><video preload="none" playsinline poster="img/yol-3.jpg" width="1280" height="720" aria-label="Tanıtım filmi"><source src="img/film.mp4" type="video/mp4"></video><button class="oynat"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l13 8-13 8z"/></svg>Tanıtım filmini izle</button></div>'
son='<section class="cagri"><div class="ic"><div><h2>İletişim</h2><p>İhale, iş ortaklığı ve proje görüşmeleri için merkez ofisimize ulaşabilirsiniz.</p></div><div class="dug"><a class="d1" href="@iletisim.html">İletişim bilgileri</a><a class="d2" href="tel:+903122311772">0312 231 17 72</a></div></div></section>'

# Ana sayfa
sayfa('index.html','','Aturan Yol Yapı, 2005\'ten bu yana kamu kurumları ve özel sektör için karayolu, köprü, altyapı ve maden işleri yürütür.',f'''
<section class="kapak"><div class="fon" data-film="img/acilis-yol.mp4"></div><div class="ic"><div class="kyazi"><h1>Karayolu, köprü ve altyapı yapım işleri</h1><p>2005 yılında Ankara'da kurulan firmamız, kamu kurumları ve özel sektör için yol, köprü, altyapı ve maden işleri yürütür.</p><div class="dug"><a class="d1" href="projeler.html">Projeler</a><a class="d3" href="kurumsal.html">Kurumsal</a></div></div>
<div class="kharita">{harita()}</div><div class="secim" id="secim"></div></div><button class="dur" hidden>Hareketi durdur</button></section>
<section class="rakam"><dl class="ic"><div><dt>Kuruluş</dt><dd data-say="2005">2005</dd></div><div><dt>Tamamlanan proje</dt><dd data-say="{BITEN}">{BITEN}</dd></div><div><dt>Proje yürütülen il</dt><dd data-say="{len(ILLER)}">{len(ILLER)}</dd></div><div><dt>Kalite ve çevre belgesi</dt><dd class="iso">ISO 9001<br>ISO 14001</dd></div></dl></section>
<section><div class="ic"><div class="bas"><h2>Faaliyet alanları</h2><a class="tum" href="faaliyet-alanlari.html">Tümünü incele{OK}</a></div>
<div class="alan">
<a class="g2" href="faaliyet-alanlari.html#yol"><img src="img/asfalt-serimi.jpg" alt="Finişer ile asfalt serimi" loading="lazy"><span><b>Karayolu</b>Toprak tesviye, sanat yapıları, üstyapı ve asfalt</span></a>
<a href="faaliyet-alanlari.html#kopru"><img src="img/galeri-6.jpg" alt="Köprülü kavşak" loading="lazy"><span><b>Köprü ve kavşak</b>Köprülü kavşak, alt ve üst geçit</span></a>
<a href="faaliyet-alanlari.html#altyapi"><img src="img/galeri-10.jpg" alt="Ekskavatörle kazı" loading="lazy"><span><b>Altyapı</b>Yağmur suyu, drenaj ve taşkın hasarı onarımı</span></a>
<a class="g2 duz" href="faaliyet-alanlari.html#maden"><em>6,5 milyon m³</em><span><b>Maden ve kırmataş</b>İki açık ocakta üstlenilen toplam dekapaj miktarı</span></a>
</div></div></section>
'''+ASAMA+f'''<section class="gri"><div class="ic"><div class="bas"><h2>Öne çıkan projeler</h2><a class="tum" href="projeler.html">Tüm projeler{OK}</a></div><div class="liste">{''.join(satir(p) for p in ONE)}</div></div></section>
<section class="koyu"><div class="ic iki orta"><div><h2>Kurumsal</h2><p>Aturan Yol Yapı, Makina Mühendisi Abdurrahman Kurtoğlu ve İnşaat Mühendisi Süha Kurtulmuş tarafından 2 Şubat 2005'te kuruldu. Firmamız bölünmüş yol, asfalt, köprülü kavşak ve madencilik alanlarında faaliyet göstermektedir.</p><a class="tum" href="kurumsal.html">Firma hakkında{OK}</a></div>{film}</div></section>
<section><div class="ic"><div class="bas"><h2>Referanslar</h2></div><div class="ref"><div><h3>Kamu</h3><ul>{''.join(f'<li>{k}</li>' for k in KAMU)}</ul></div><div><h3>Sanayi ve özel sektör</h3><ul>{''.join(f'<li>{k}</li>' for k in OZEL)}</ul></div></div></div></section>'''+son.replace('@',''))

# Kurumsal
sayfa('kurumsal.html','Kurumsal','Aturan Yol Yapı hakkında: kuruluş, misyon, vizyon, kalite ve çevre politikası, teşkilat şeması.',banner('Kurumsal',img='yol-2.jpg')+f'''
<div class="ic ikili"><nav class="yan" aria-label="Bu sayfada"><a href="#hakkimizda">Hakkımızda</a><a href="#misyon">Misyon ve vizyon</a><a href="#politika">Kalite ve çevre politikası</a><a href="#teskilat">Teşkilat şeması</a><a href="#film">Tanıtım filmi</a></nav><div class="metin">
<section id="hakkimizda"><h2>Hakkımızda</h2><p class="giris">Aturan Yol Yapı, 2 Şubat 2005'te Ankara'da kuruldu. Kurucularımız Makina Mühendisi Abdurrahman Kurtoğlu ve İnşaat Mühendisi Süha Kurtulmuş'tur.</p><p>Firmamız ülkemizin bölünmüş yol, asfalt, madencilik, köprü ve köprülü kavşak hedefleri doğrultusunda hizmet vermek üzere kurulmuş, yol yapımında edinilen bilgi ve tecrübeyi tek çatı altında toplamıştır.</p><p>Bugüne kadar {len(ILLER)} ilde Karayolları Genel Müdürlüğü bölge müdürlükleri, Devlet Su İşleri, belediyeler, il özel idareleri, organize sanayi bölgeleri ve maden şirketleri için iş üstlendik.</p><img src="img/galeri-12.jpg" alt="Finişer ve silindirle asfalt çalışması" width="700" height="460" loading="lazy"></section>
<section id="misyon"><h2>Misyon ve vizyon</h2><h3>Misyon</h3><p>Faaliyet gösterdiğimiz sektörlerde bireye ve topluma saygılı, hukuka, ekonomik ve ahlaki ilkelere bağlı, sağlık, emniyet ve çevreye duyarlı olarak müşterilerimizin, çalışanlarımızın ve hissedarlarımızın beklentilerini en üst seviyede karşılamak.</p><p>Eğitime, sağlığa, çevreye ve tarihi değerlere sahip çıkarak daha bilinçli bir toplum oluşmasına katkıda bulunmak.</p><h3>Vizyon</h3><p>Altyapı yatırımlarında teknolojik gelişmelere öncülük ederek uzmanlık alanlarımızı genişletmek ve Türkiye'nin sayılı yol firmaları arasına girmek.</p></section>
<section id="politika"><h2>Kalite ve çevre politikası</h2><ul class="mad"><li>Faaliyetlerimizde ekolojik dengeye zarar vermemek, ilgili tarafların çevre bilincini geliştirmek için çalışmak.</li><li>Atıkları kaynağında en aza indirmek, mümkün olanları yeniden kullanmak ve geri dönüştürmek, kalanları uygun yöntemlerle bertaraf etmek.</li><li>Enerji, hammadde ve doğal kaynakları verimli kullanmak.</li><li>Yasal yükümlülüklere, yürürlükteki çevre mevzuatına ve üyesi olduğumuz kuruluşların şartlarına uymak.</li><li>Yönetim sistemimizin etkinliğini sürekli iyileştirmek ve tüm personele benimsetmek.</li><li>Sektördeki teknolojik yenilikleri takip ederek müşterilerimizin ihtiyaçlarını yönetim sistemi şartlarına uygun karşılamak.</li></ul><a class="tum" href="belgeler.html">Kalite belgeleri{OK}</a></section>
<section id="teskilat"><h2>Teşkilat şeması</h2><div class="sema"><b>Genel Müdür</b><div><div><b>Teknik Koordinatör</b><span>Keşif İhale Müdürü</span><span>Şantiye Şefi</span></div><div><b>Yönetim Temsilcisi</b><span>A.D.M.E.</span></div><div><b>İdari Koordinatör</b><span>Satınalma Müdürü</span><span>Evrak Arşiv Sorumlusu</span><span>Muhasebe Finans Sorumlusu</span></div></div></div></section>
<section id="film"><h2>Tanıtım filmi</h2>{film}</section></div></div>'''+son.replace('@',''),aktif='kurumsal.html')

# Faaliyet alanları
A=[('yol','Karayolu işlerinde toprak tesviye, sanat yapıları ve üstyapı imalatını yürütüyoruz.',['Toprak tesviye ve hafriyat','Sanat yapıları','Üstyapı ve bitümlü sıcak karışım','Beton yol kaplaması','İkmal inşaatı ve onarım'],'asfalt-serimi.jpg','Şehir içinde finişerle asfalt serimi'),
('kopru','Kavşak ve geçit yapılarında betonarme imalatı yol işleriyle birlikte üstleniyoruz.',['Köprülü kavşak','Betonarme alt geçit','Yaya üst geçidi','Betonarme istinat duvarı'],'galeri-3.jpg','Köprülü kavşağın havadan görünümü'),
('altyapi','Sanayi bölgeleri ve kamu idareleri için altyapı ve onarım işleri yapıyoruz.',['Yağmur suyu hatları','Drenaj hatları','Saha içi yollar','Taşkın hasarı onarımı'],'galeri-9.jpg','Yol zemini hazırlığı ve beton altyapı elemanları'),
('maden','Açık ocak işletmelerinde dekapaj, taş ocaklarında kırmataş üretimi yapıyoruz.',['Dekapaj','Delme ve patlatma','Yükleme ve taşıma','Serme ve depolama','Kırmataş üretimi ve nakli'],None,'')]
g=''
for k,m,l,img,alt in A:
    pr=[p for p in P if k in p['tur']][:4] if k!='yol' else [bul('Nallıhan'),bul('Dokurcun'),bul('Selçuk'),bul('Bolu – Seben')]
    sag=f'<img src="img/{img}" alt="{alt}" loading="lazy">' if img else '<div class="olc"><div><em>3,6 milyon m³</em>Deveci Madeni, Malatya</div><div><em>2,97 milyon m³</em>Karaçat, Kayseri</div></div>'
    g+=f'<section id="{k}" class="fa"><div class="ic iki"><div><h2>{TUR[k]}</h2><p class="giris">{m}</p><ul class="mad">{"".join(f"<li>{x}</li>" for x in l)}</ul></div>{sag}</div><div class="ic"><h3>İlgili projeler</h3><div class="ilgili">{"".join(f"<a href={chr(34)}projeler/{p["s"]}.html{chr(34)}><b>{p["ad"]}</b><span>{", ".join(p["iller"])}{", "+p["m"] if p["m"] else ""}</span></a>" for p in pr)}</div><a class="tum" href="projeler.html?tur={k}">Bu alandaki tüm projeler{OK}</a></div></section>'
sayfa('faaliyet-alanlari.html','Faaliyet alanları','Karayolu, köprü ve kavşak, altyapı, maden ve kırmataş işleri.',banner('Faaliyet alanları',img='asfalt-serimi.jpg')+g+son.replace('@',''),aktif='faaliyet-alanlari.html')

# Projeler
say=lambda k:sum(k in p['tur'] for p in P)
sayfa('projeler.html','Projeler',f'{len(ILLER)} ilde {BITEN} tamamlanan proje: karayolu, köprü, altyapı ve maden işleri.',f'''<section class="phar"><div class="ic"><div><nav class="iz" aria-label="Sayfa yolu"><a href="index.html">Ana sayfa</a></nav><h1>Projeler</h1><p>{len(ILLER)} ilde {BITEN} tamamlanan, {len(P)-BITEN} devam eden proje. Listeyi haritadan il seçerek süzebilirsiniz.</p></div><div class="kharita">{harita()}</div></div></section>
<section class="plist"><div class="ic"><div class="suz"><div class="turler" role="group" aria-label="Faaliyet alanı"><button data-t="" aria-pressed="true">Tümü <i>{len(P)}</i></button>{''.join(f'<button data-t="{k}" aria-pressed="false">{v} <i>{say(k)}</i></button>' for k,v in TUR.items())}</div><label>İl <select id="ilsec"><option value="">Tüm iller</option>{''.join(f'<option>{i}</option>' for i in ILLER)}</select></label></div>
<p class="sonuc" aria-live="polite"><span></span><button id="temizle" hidden>Süzgeci temizle</button></p><div class="liste">{''.join(satir(p) for p in P)}</div><p class="bos-son" hidden>Bu seçime uyan proje yok.</p></div></section>'''+son.replace('@',''),aktif='projeler.html')
shutil.rmtree(C/'projeler',ignore_errors=True)
for p in P:
    yk=sorted([q for q in P if q is not p],key=lambda q:bool(q.get('devam'))*2-(3*len(set(q['iller'])&set(p['iller']))+2*len(set(q['tur'])&set(p['tur']))))[:3]
    bil=[('İşveren',p['kurum']),('Yer',', '.join(p['iller'])),('Faaliyet alanı',', '.join(TUR[t] for t in p['tur']))]+([('Uzunluk' if 'km' in p else 'Miktar',p['m'])] if p['m'] else [])+[('Durum','Devam ediyor' if p.get('devam') else 'Tamamlandı')]
    sayfa(f'projeler/{p["s"]}.html',p['ad'],p['detay'],f'''<section class="phar det"><div class="ic"><div><nav class="iz" aria-label="Sayfa yolu"><a href="../index.html">Ana sayfa</a><a href="../projeler.html">Projeler</a></nav><h1>{p['ad']}</h1><p>{p['kurum']}</p></div><div class="kharita">{harita(p['iller'])}</div></div></section>
<section><div class="ic iki pdet"><div><h2>İşin kapsamı</h2><p class="giris">{p['detay']}</p><a class="tum" href="../projeler.html">Tüm projeler{OK}</a></div><dl class="bilgi">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in bil)}</dl></div></section>
<section class="gri"><div class="ic"><div class="bas"><h2>Benzer projeler</h2></div><div class="liste">{''.join(satir(q,'../') for q in yk)}</div></div></section>'''+son.replace('@','../'),r='../',aktif='projeler.html')

# Belgeler
def belge(f,ad,no,konu): return f'<article><a href="img/{f}" data-buyut aria-label="{ad} belgesini büyüt"><img src="img/{f}" alt="{ad} belgesi" width="746" height="1055" loading="lazy"></a><div><h2>{ad}</h2><p>{konu}</p><dl class="bilgi"><div><dt>Belge no</dt><dd>{no}</dd></div><div><dt>Kapsam</dt><dd>Alt ve üstyapı inşaat taahhüt işleri, yol yapım işleri</dd></div><div><dt>Belgelendiren</dt><dd>QS Zürich AG</dd></div><div><dt>İlk yayın</dt><dd>13 Ağustos 2024</dd></div><div><dt>Geçerlilik</dt><dd>12 Ağustos 2027</dd></div></dl></div></article>'
sayfa('belgeler.html','Belgeler','ISO 9001:2015 ve ISO 14001:2015 yönetim sistemi belgeleri.',banner('Belgeler',img='yol-4.jpg')+f'<section><div class="ic belge">{belge("iso-9001.jpg","ISO 9001:2015","16973","Kalite yönetim sistemi")}{belge("iso-14001.jpg","ISO 14001:2015","16974","Çevre yönetim sistemi")}</div></section>'+son.replace('@',''),aktif='belgeler.html')
# Galeri
G=[('asfalt-serimi.jpg','Asfalt serimi','g2'),('galeri-3.jpg','Köprülü kavşak',''),('galeri-7.jpg','Kamyondan finişere asfalt boşaltma',''),('yol-3.jpg','Bölünmüş yol','g2'),('galeri-6.jpg','Köprülü kavşak, yan görünüm',''),('galeri-12.jpg','Finişer ve silindir',''),('galeri-8.jpg','Yol genişletme çalışması',''),('yol-5.jpg','Şehir içi yükseltilmiş yol','g2'),('galeri-10.jpg','Ekskavatörle kazı',''),('galeri-9.jpg','Zemin hazırlığı',''),('galeri-2.jpg','Köprülü kavşak, genel görünüm',''),('galeri-11.jpg','Tamamlanmış şehir içi yol',''),('yol-1.jpg','Bölünmüş yol, havadan görünüm','g2'),('galeri-5.jpg','Köprülü kavşak ayakları','')]
sayfa('galeri.html','Galeri','Saha fotoğrafları ve tanıtım filmi.',banner('Galeri',img='yol-5.jpg')+f'<section><div class="ic"><div class="gal">{"".join(f"<a class={chr(34)}{c}{chr(34)} href={chr(34)}img/{f}{chr(34)} data-buyut><img src={chr(34)}img/{f}{chr(34)} alt={chr(34)}{t}{chr(34)} loading=lazy><span>{t}</span></a>" for f,t,c in G)}</div></div></section><section class="koyu"><div class="ic"><div class="bas"><h2>Tanıtım filmi</h2></div>{film}</div></section>'+son.replace('@',''),aktif='galeri.html')
# İletişim
HR='https://www.google.com/maps/search/?api=1&amp;query=Maltepe+Mah.+%C3%96zveren+Cad.+No+14%2F7+%C3%87ankaya+Ankara'
sayfa('iletisim.html','İletişim','Aturan Yol Yapı merkez ofis: Maltepe Mah. Özveren Cad. No: 14/7, Çankaya, Ankara. Telefon 0312 231 17 72.',banner('İletişim',img='yol-3.jpg')+f'''<section><div class="ic iki ilet"><div><h2>Merkez ofis</h2><dl class="bilgi"><div><dt>Adres</dt><dd>Maltepe Mah. Özveren Cad. No: 14/7<br>Çankaya, Ankara<br><a href="{HR}" target="_blank" rel="noopener">Yol tarifi al</a></dd></div><div><dt>Telefon</dt><dd>{TEL}</dd></div><div><dt>Faks</dt><dd>0312 231 14 88</dd></div><div><dt>E-posta</dt><dd>{MAIL}</dd></div></dl></div>
<form id="form"><h2>Bize yazın</h2><div class="cift"><label>Ad soyad<input name="ad" autocomplete="name" required></label><label>Kurum veya firma<input name="kurum" autocomplete="organization"></label></div><label>Konu<select name="konu"><option>Proje görüşmesi</option><option>İhale ve iş ortaklığı</option><option>Belge talebi</option><option>Diğer</option></select></label><label>Mesaj<textarea name="mesaj" rows="6" required></textarea></label><button class="d1">E-posta programında aç</button><p class="not" aria-live="polite">Mesajınız e-posta programınızda hazırlanır, oradan gönderirsiniz.</p></form></div></section>''',aktif='iletisim.html')
sayfa('gizlilik.html','Gizlilik','Bu sitenin gizlilik bilgileri.',banner('Gizlilik',img='yol-4.jpg')+f'<section><div class="ic metin tek"><p class="giris">Bu site çerez kullanmaz ve ziyaretçi takibi yapmaz.</p><p>İletişim sayfasındaki form bilgilerinizi siteye kaydetmez. Yazdığınız mesaj kendi e-posta programınızda açılır ve yalnızca siz gönderdiğinizde bize ulaşır.</p><p>Yol tarifi bağlantısı Google Haritalar\'ı açar. Orada Google\'ın kendi gizlilik koşulları geçerlidir.</p><p>Sorularınız için: {MAIL}</p></div></section>')
sayfa('404.html','Sayfa bulunamadı','Aradığınız sayfa bulunamadı.',f'<section><div class="ic metin tek"><h1>Sayfa bulunamadı</h1><p class="giris">Aradığınız sayfa taşınmış veya kaldırılmış olabilir.</p><div class="dug"><a class="d1" href="{TABAN}index.html">Ana sayfa</a><a class="d2" href="{TABAN}projeler.html">Projeler</a></div></div></section>',r=TABAN)
(C/'veri.js').write_text('const PROJELER='+json.dumps([{'a':p['ad'],'s':p['s'],'i':p['iller'],'m':p['m'] or ', '.join(TUR[t] for t in p['tur'])} for p in P],ensure_ascii=False)+';\n')
h=(C/'index.html').read_text();(C/'index.html').write_text(h.replace('<script src="app.js">','<script src="veri.js"></script><script src="app.js">'))
# Tarayıcı eski dosyayı kullanmasın diye adreslere içerikten üretilen sürüm eklenir
import hashlib
V={f:hashlib.md5((C/f).read_bytes()).hexdigest()[:8] for f in ('style.css','app.js','veri.js')}
for f in [*C.glob('*.html'),*C.glob('projeler/*.html')]:
    h=f.read_text()
    for a,v in V.items(): h=h.replace(a+'"',f'{a}?v={v}"')
    f.write_text(h)
print(len(P),'proje,',len(ILLER),'il,',BITEN,'tamamlanan')
