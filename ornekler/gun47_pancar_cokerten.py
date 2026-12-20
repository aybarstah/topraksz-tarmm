import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

def card(ic, txt, fs=29, pad="20px 32px"):
    return f'<div class="card" style="padding:{pad}"><div class="ic">{ic}</div><p style="font-size:{fs}px">{txt}</p></div>'

def page(tag, title, body, h2=""):
    return f'<div class="pad" style="padding-top:150px"><span class="tag">{tag}</span><h2 style="{h2}">{title}</h2>{body}</div>'

SMALL = "font-size:60px;margin:22px 0 26px"
SEMA = "font-size:60px;margin:22px 0 20px"

# ---------- ÇİZİMLER ----------
def beet(x, y, r=70, s=1.0, cut=False):
    """Kırmızı pancar: yuvarlak yumru + kırmızı saplı yapraklar + ince kök."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    # yapraklar
    for ang, ln in ((-34, 190), (-12, 220), (12, 215), (34, 185)):
        o += (f'<g transform="translate(0 {-r+8}) rotate({ang})">'
              f'<path d="M0 0 L0 {-ln*0.45}" stroke="#A3243B" stroke-width="7" stroke-linecap="round"/>'
              f'<path d="M0 {-ln*0.4} C-46 {-ln*0.5} -40 {-ln*0.9} 0 {-ln} C40 {-ln*0.9} 46 {-ln*0.5} 0 {-ln*0.4} Z" fill="#3F7A3A" stroke="#2F5D2D" stroke-width="2"/>'
              f'<path d="M0 {-ln*0.42} L0 {-ln*0.95}" stroke="#A3243B" stroke-width="3"/></g>')
    # kök kuyruğu
    o += f'<path d="M0 {r-6} C4 {r+40} -6 {r+70} 2 {r+110}" stroke="#7A1F33" stroke-width="5" fill="none" stroke-linecap="round"/>'
    if cut:
        o += f'<circle cx="0" cy="0" r="{r}" fill="#8E1B3A" stroke="#5E1026" stroke-width="4"/>'
        for k in (0.78, 0.56, 0.34):
            o += f'<circle cx="0" cy="0" r="{r*k}" fill="none" stroke="#C2456A" stroke-width="4"/>'
    else:
        o += f'<ellipse cx="0" cy="0" rx="{r}" ry="{r*0.95}" fill="#7E1A36" stroke="#5E1026" stroke-width="4"/>'
        o += f'<ellipse cx="{-r*0.35}" cy="{-r*0.35}" rx="{r*0.22}" ry="{r*0.12}" fill="#A8405F" opacity=".8" transform="rotate(-35 {-r*0.35} {-r*0.35})"/>'
    return o + '</g>'

def seedling(x, base, sick=False):
    """Fide: sağlıklı dik ya da dibi incelip devrilmiş (çökerten)."""
    if not sick:
        return (f'<path d="M{x} {base} L{x} {base-170}" stroke="#6C8F4A" stroke-width="9" stroke-linecap="round"/>'
                f'<ellipse cx="{x-38}" cy="{base-180}" rx="42" ry="17" fill="#4E8A3C" transform="rotate(-18 {x-38} {base-180})"/>'
                f'<ellipse cx="{x+38}" cy="{base-180}" rx="42" ry="17" fill="#4E8A3C" transform="rotate(18 {x+38} {base-180})"/>')
    o = (f'<path d="M{x} {base} L{x} {base-26}" stroke="#7A5A3A" stroke-width="4" stroke-linecap="round"/>'
         f'<ellipse cx="{x}" cy="{base-16}" rx="7" ry="14" fill="#8B6A45"/>')
    o += (f'<g transform="rotate(68 {x} {base-30})">'
          f'<path d="M{x} {base-30} L{x} {base-170}" stroke="#7E9A56" stroke-width="9" stroke-linecap="round"/>'
          f'<ellipse cx="{x-36}" cy="{base-178}" rx="38" ry="15" fill="#8FA55B" transform="rotate(-18 {x-36} {base-178})"/>'
          f'<ellipse cx="{x+36}" cy="{base-178}" rx="38" ry="15" fill="#8FA55B" transform="rotate(18 {x+36} {base-178})"/></g>')
    return o

# ---------- GÖNDERİ 1: TOPRAKSIZ KIRMIZI PANCAR ----------
p1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ PANCAR</span>
<h1 style="margin-top:50px">Pancar<br>suda da<br>kızarır! ❤️</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Yumrusu da, yaprağı da<br><span class="hl">sofraya gelir.</span></p>
<svg width="912" height="560" viewBox="0 0 912 560" style="position:absolute;bottom:100px;left:84px">
 <path d="M500 400 L880 400 L855 540 L525 540 Z" fill="#5B4A3A"/><rect x="485" y="387" width="410" height="28" rx="10" fill="#47392C"/>
 {beet(600,345,62)}{beet(780,350,56)}
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="380">Serin hava +</text><text x="0" y="422">derin, süzek ortam</text><text x="0" y="464" fill="#7A6A52" font-size="26">= tatlı, koyu kırmızı yumru</text></g>
</svg></div>"""

p2 = page("TANIYALIM", "Pazının<br>ikiz kardeşi", """<p>Kırmızı pancar, pazı ve şeker pancarı <b>aynı türdür</b> (<b><i>Beta vulgaris</i></b>). Pancar, yumrusu için seçilmiştir.</p><div style="height:30px"></div>"""
 + card("🎨", "<b>Kırmızı rengi</b> <span class='hl'>betalain</span> adlı pigmentten gelir. Elini ve tahtayı bu yüzden boyar.", 30)
 + card("❄️", "<b>Serin mevsim sebzesi:</b> sıcakta yavaşlar, yumrusu küçük kalabilir.", 30)
 + card("🌸", "<b>İki yıllık bitki:</b> soğuk bir dönemden sonra çiçeğe kalkabilir; o zaman yumru sertleşir.", 30)
 + card("🥗", "<b>Yaprağı da yenir:</b> genç pancar yaprağı pazı gibi pişirilir.", 30))

p3 = page("ŞEMA", "Bir \"tohum\",<br>birkaç fide", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M456 50 L456 610" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <g transform="translate(238 300)">
  <path d="M-70 -20 C-80 -80 -20 -110 20 -95 C80 -80 90 -20 70 20 C50 70 -40 80 -65 40 Z" fill="#B59A6E" stroke="#7A6A52" stroke-width="4"/>
  <g fill="#E8D9B6" stroke="#7A6A52" stroke-width="3"><ellipse cx="-25" cy="-40" rx="18" ry="12"/><ellipse cx="25" cy="-35" rx="18" ry="12"/><ellipse cx="0" cy="15" rx="18" ry="12"/></g>
 </g>
 <path d="M370 300 L540 300 M524 286 L542 300 L524 314" stroke="#3C6E3A" stroke-width="6" fill="none" stroke-linecap="round"/>
 <rect x="560" y="420" width="240" height="70" rx="12" fill="#B59A6E"/>
 {''.join(seedling(x,425) for x in (610,680,750))}
 <g font-family="Poppins" text-anchor="middle"><g font-size="30" font-weight="700"><text x="238" y="595" fill="#7A6A52">Tohum kümesi</text><text x="680" y="595" fill="#2F5D2D">2–3 fide çıkar</text></g>
  <g font-size="22" font-weight="600" fill="#7A6A52"><text x="238" y="630">içinde çoğu zaman birkaç tohum</text><text x="680" y="630">en güçlüsünü bırak</text></g></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Fazlasını çekme, <tspan fill="#2F5D2D" font-weight="800">makasla dipten kes;</tspan></text>
  <text x="20" y="755">yoksa kalan fidenin kökü zedelenir.</text>
 </g>
</svg>""", SEMA)

p4 = page("ADIM ADIM", "Topraksız<br>pancar",
   card("🪣", "<b>Derin, süzek kap:</b> perlit/cocopeat dolu kap + damla ya da gel-git. Yumru rahat şişmeli.")
 + card("🌱", "<b>Doğrudan ek:</b> tohumu birkaç saat suda beklet, kaba ek. Seyreltmeyi <span class='hl'>erken</span> yap.")
 + card("☀️", "<b>Bol ışık ver:</b> az ışıkta yaprak uzar, yumru küçük kalır.")
 + card("🌊", "<b>NFT ve Kratky</b> daha çok genç yaprak içindir; yumru için ortamlı kap daha uygundur.")
 + card("✂️", "<b>Hasat:</b> yumru ceviz ile tenis topu arasındayken çek. İri ve yaşlı yumru sertleşebilir."), SMALL)

p5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("🟫", "<b>İçi kararıyorsa:</b> bor eksikliği olabilir. Mikro elementli, tam bir gübre kullan.")
 + card("🍃", "<b>Yaprakların hepsini koparma;</b> yumruyu büyüten yapraklardır.")
 + card("🔴", "<b>Kırmızı kenarlı gri lekeler:</b> yaprak lekesi (mantar). Lekeli yaprağı at, havalandır.")
 + card("🌿", "<b>Fazla azot:</b> gür yaprak, küçük yumru.")
 + card("👀", "<b>Yumrunun üstü dışarı çıkar;</b> bu normaldir, üstünü kapatman gerekmez."), SMALL)

p6 = page("ÖZET", "Kısacası…",
   card("❄️", "<b>Serin</b> sever, kışa uygundur.", 33, "26px 36px")
 + card("🪣", "<b>Derin, süzek</b> ortam.", 33, "26px 36px")
 + card("✂️", "Fazla fideyi <b>makasla</b> seyrelt.", 33, "26px 36px")
 + card("🥗", "<span class='hl'>Yaprağı da</span> yenir.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Pancar turşusu mu, salatası mı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: FİDELERDE ÇÖKERTEN ----------
c1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">FİDE SAĞLIĞI</span>
<h1 style="margin-top:50px">Dün dimdik,<br>bugün yerde.<br>Neden? 🌱</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Fidelerin sinsi düşmanı:<br><span class="hl">çökerten.</span></p>
<svg width="912" height="460" viewBox="0 0 912 460" style="position:absolute;bottom:110px;left:84px">
 <rect x="40" y="380" width="832" height="70" rx="14" fill="#B59A6E"/>
 {seedling(150,385)}{seedling(330,385)}{seedling(510,385,True)}{seedling(690,385,True)}
 <g font-family="Poppins" font-size="26" font-weight="700" fill="#7A6A52" text-anchor="middle"><text x="240" y="40">sağlıklı</text><text x="640" y="40">çökerten</text></g>
</svg></div>"""

c2 = page("TANIYALIM", "Çökerten<br>nedir?", """<p>Genç fidelerin <b>gövdesi dibinden çürür,</b> incelir ve fide devrilir. Buna <b>çökerten</b> (fide yanıklığı) denir.</p><div style="height:30px"></div>"""
 + card("🦠", "<b>Sebep:</b> ortamda ve suda yaşayan <i>Pythium</i>, <i>Rhizoctonia</i>, <i>Fusarium</i> gibi mantar ve mantarımsı canlılar.", 30)
 + card("💧", "<b>Sevdiği koşullar:</b> <span class='hl'>sürekli ıslak</span> ortam, durgun ve nemli hava, sık ekim.", 30)
 + card("🫥", "<b>Bazen fide hiç çıkmaz:</b> tohum çimlenirken çürür. Buna da çökerten denir.", 30)
 + card("🌱", "<b>En riskli dönem:</b> çimlenmeden ilk gerçek yapraklara kadar. Gövde sertleşince risk azalır.", 30))

c3 = page("ŞEMA", "Boylanma mı,<br>çökerten mi?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M456 50 L456 610" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <rect x="120" y="460" width="236" height="60" rx="10" fill="#B59A6E"/>
 <path d="M238 465 C234 380 246 300 238 170" stroke="#9CBF6A" stroke-width="7" fill="none" stroke-linecap="round"/>
 <ellipse cx="204" cy="162" rx="36" ry="14" fill="#9CBF6A" transform="rotate(-18 204 162)"/><ellipse cx="272" cy="162" rx="36" ry="14" fill="#9CBF6A" transform="rotate(18 272 162)"/>
 <rect x="562" y="460" width="236" height="60" rx="10" fill="#B59A6E"/>
 {seedling(680,465,True)}
 <circle cx="680" cy="445" r="38" fill="none" stroke="#B5543A" stroke-width="4" stroke-dasharray="8 6"/>
 <g font-family="Poppins" text-anchor="middle"><g font-size="30" font-weight="700"><text x="238" y="575" fill="#7A6A52">Boylanma</text><text x="680" y="575" fill="#B5543A">Çökerten</text></g>
  <g font-size="22" font-weight="600" fill="#7A6A52"><text x="238" y="608">uzun, ince ama gövde sağlam</text><text x="238" y="634">sebep: az ışık</text><text x="680" y="608">dipte kahverengi, su emmiş,</text><text x="680" y="634">iplik gibi incelmiş gövde</text></g></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Boylanan fide ışıkla toparlanabilir;</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">çöken fide geri kalkmaz.</tspan></text>
 </g>
</svg>""", SEMA)

c4 = page("ADIM ADIM", "Nasıl<br>önlerim?",
   card("🧼", "<b>Temiz başla:</b> tepsiyi ve kapağı yıka, dezenfekte et, durula. Ortamı yeniden kullanma.")
 + card("💧", "<b>Küpü sırılsıklam bırakma:</b> ıslat, fazla suyunu süzdür. Gerekirse <span class='hl'>alttan</span> sula.")
 + card("🌱", "<b>Sık ekme:</b> küp başına 1–2 tohum yeter; sık fide nemi hapseder.")
 + card("🌬️", "<b>Çimlenince kapağı arala,</b> birkaç gün içinde kaldır. Küçük bir fanla hafif hava akımı ver.")
 + card("☀️", "<b>Yeterli ışık ver:</b> güçlü fide daha dayanıklıdır."), SMALL)

c5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("🚫", "<b>Devrilen fide kurtarılmaz;</b> onu ve hemen yanındakileri at.")
 + card("🔁", "<b>Tepsinin çoğu çöktüyse</b> yeni ortam ve temiz tepsiyle baştan başla.")
 + card("💦", "<b>\"Kurumasın\" diye her gün üstten sulamak</b> en sık yapılan hatadır.")
 + card("🪟", "<b>Kapakta damla damla su birikiyorsa</b> nem fazladır; havalandır.")
 + card("🧫", "<b>Kirli su ve kova:</b> çimlendirme suyunu temiz kapta, taze hazırla."), SMALL)

c6 = page("ÖZET", "Kısacası…",
   card("🧼", "<b>Temiz</b> tepsi, yeni ortam.", 33, "26px 36px")
 + card("💧", "Islak değil, <b>nemli.</b>", 33, "26px 36px")
 + card("🌬️", "Kapağı kaldır, <b>hava ver.</b>", 33, "26px 36px")
 + card("🚫", "<span class='hl'>Çöken fideyi</span> hemen at.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sen de fide kaybettin mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:92px">Pancarın<br>kırmızısı<br>ayrı bir boya ❤️</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Pancarın rengi, kırmızı lahanadaki antosiyanin değil; <span class="hl">betalain</span> adlı başka bir pigmenttir.</p>
<svg width="912" height="400" viewBox="0 0 912 400" style="margin-top:20px">
 {beet(300,250,80,1.0)}{beet(600,250,80,1.0,True)}
</svg>
<div class="card" style="margin-top:30px;padding:40px 44px"><div class="ic">🪣</div><p style="font-size:40px"><b>Topraksızda nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([p1, p2, p3, p4, p5, p6], "gun47/pancar")
    render_post([c1, c2, c3, c4, c5, c6], "gun47/cokerten")
    render_story(story, "gun47/hikaye")
