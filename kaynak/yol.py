"""Yol yapım aşamaları çizimi: her tabaka ayrı bir grup, CSS sırayla yerine oturtur."""
def n(u,v,z): return f'{20+u*.86+v*.86:.1f},{372-u*.42+v*.42-z:.1f}'
def cok(p,f,ek=''): return f'<polygon points="{" ".join(p)}" fill="{f}"{ek}/>'
U=620
def blok(u,v1,v2,z,t,ust,sol,sag,doku=''):
    s=cok([n(u,v1,z),n(u,v2,z),n(u,v2,z-t),n(u,v1,z-t)],sol)+cok([n(u,v2,z),n(U,v2,z),n(U,v2,z-t),n(u,v2,z-t)],sag)
    y=[n(u,v1,z),n(U,v1,z),n(U,v2,z),n(u,v2,z)]
    return s+cok(y,ust)+(cok(y,f'url(#{doku})') if doku else '')
def serit(u1,u2,v,w,z,f): return cok([n(u1,v,z),n(u2,v,z),n(u2,v+w,z),n(u1,v+w,z)],f)
def bariyer(v,z):
    s=''.join(cok([n(u,v,z),n(u+5,v,z),n(u+5,v,z+17),n(u,v,z+17)],'#9aa5a4') for u in range(165,U-4,41))
    return s+cok([n(160,v,z+20),n(U,v,z+20),n(U,v,z+11),n(160,v,z+11)],'#dfe6e4')
def arac(u,v,r,k,b): 
    z=56;L,W=(46,20) if not b else (74,24);h=13 if not b else 26
    def kutu(u,v,L,W,z,h,a,c,d): return cok([n(u,v,z+h),n(u,v+W,z+h),n(u,v+W,z),n(u,v,z)],c)+cok([n(u,v+W,z+h),n(u+L,v+W,z+h),n(u+L,v+W,z),n(u,v+W,z)],d)+cok([n(u,v,z+h),n(u+L,v,z+h),n(u+L,v+W,z+h),n(u,v+W,z+h)],a)
    s=kutu(u,v,L,W,z,h,*r)
    if not b: s+=kutu(u+12,v+2,22,W-4,z+h,8,'#dfe8ea','#51646b','#3b4b51')
    return f'<g class="arac {k}">{s}</g>'
SVG=f'''<svg viewBox="0 0 870 560" role="img" aria-label="Yolun zemin, toprak tesviye, kırmataş temel ve asfalt tabakalarını gösteren kesit çizimi"><defs><pattern id="tas" width="14" height="11" patternUnits="userSpaceOnUse"><path d="M2 3l3-1 1 2-3 1zM9 7l3-1 0 2-2 1zM8 1l2 0 0 1-2 1zM3 8l2 0 0 1-2 0z" fill="#7f8783" opacity=".6"/></pattern><pattern id="top" width="22" height="16" patternUnits="userSpaceOnUse"><path d="M3 4h4M14 11h5M12 3h2" stroke="#8a6840" stroke-width="1.4" opacity=".5"/></pattern></defs>
<g>{blok(0,0,340,0,66,'#58775a','#6b4f37','#573f2b')}</g>
<g class="tb" data-n="1">{blok(45,22,318,20,20,'#b48d60','#94703f','#7d5e35','top')}</g>
<g class="tb" data-n="2">{blok(100,46,294,40,20,'#c3c8c4','#9aa19d','#838b87','tas')}</g>
<g class="tb" data-n="3">{blok(155,66,274,55,15,'#353b3d','#1c2122','#262b2d')}</g>
<g class="tb" data-n="4">{serit(160,U,74,3.5,55.4,'#f2f4f3')}{serit(160,U,262,3.5,55.4,'#f2f4f3')}{serit(160,U,166,3,55.4,'#f5a524')}{serit(160,U,171,3,55.4,'#f5a524')}{''.join(serit(u,u+26,v,3,55.4,'#f2f4f3') for v in (119,217) for u in range(170,U-26,54))}{bariyer(66,55)}{arac(150,86,('#e9eeec','#aeb8b5','#929d9a'),'a1',0)}{arac(150,132,('#f5a524','#b87612','#d08a18'),'a2',1)}{arac(150,184,('#c9483a','#8b2c22','#a4372b'),'a3',0)}{arac(150,230,('#5d8fb8','#345b7b','#437196'),'a4',0)}{bariyer(274,55)}</g></svg>'''
ADIM=[('Toprak tesviye','Güzergâh açılır, kazı ve dolgu yapılır, zemin istenen kota getirilip sıkıştırılır.'),('Kırmataş temel','Taş ocağında üretilen kırmataş serilir ve sıkıştırılır. Üstteki yükü zemine bu tabaka dağıtır.'),('Asfalt kaplama','Bitümlü sıcak karışım finişerle serilir, silindirlerle sıkıştırılır.'),('Çizgi ve korkuluk','Yol çizgileri çekilir, korkuluklar yerleştirilir, yol trafiğe hazır olur.')]
BOLUM=f'''<section class="asama" id="asama" data-a="0"><div class="sabit"><div class="ic"><div><h2>Yol yapım aşamaları</h2><ol>{''.join(f'<li><b>{a}</b><p>{b}</p></li>' for a,b in ADIM)}</ol></div>{SVG}</div></div></section>'''
