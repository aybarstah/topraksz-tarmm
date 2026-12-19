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
def leek(x, base, h=420, w=46, s=1.0, sleeve=False):
    """Pırasa: beyaz sahte gövde + yelpaze gibi açılan yeşil yapraklar + kökler."""
    white = int(h * 0.45)
    top = base - white
    o = f'<g transform="translate({x} {base}) scale({s}) translate({-x} {-base})">'
    # kökler
    for dx, c in ((-18, 30), (-6, 42), (6, 40), (18, 28), (0, 50)):
        o += f'<path d="M{x+dx/2} {base} C{x+dx} {base+c*0.5} {x+dx*1.6} {base+c*0.8} {x+dx*2} {base+c}" stroke="#C9B48A" stroke-width="3" fill="none"/>'
    # yapraklar
    for ang, ln, col in ((-28, h*0.62, "#3F7A3A"), (-12, h*0.72, "#4E8A3C"), (8, h*0.7, "#5E9B48"), (24, h*0.6, "#3F7A3A")):
        o += (f'<g transform="translate({x} {top+10}) rotate({ang})">'
              f'<path d="M-{w*0.32} 0 C-{w*0.4} -{ln*0.5} -{w*0.25} -{ln*0.85} 0 -{ln} C{w*0.25} -{ln*0.85} {w*0.4} -{ln*0.5} {w*0.32} 0 Z" fill="{col}" stroke="#2F5D2D" stroke-width="2"/>'
              f'<path d="M0 -6 L0 -{ln*0.92}" stroke="#7FB06A" stroke-width="2"/></g>')
    # açık yeşile geçiş + beyaz gövde
    o += f'<rect x="{x-w/2}" y="{top-30}" width="{w}" height="40" rx="10" fill="#B9D38E"/>'
    o += f'<rect x="{x-w/2}" y="{top}" width="{w}" height="{white}" rx="14" fill="#FBF6E8" stroke="#D9CBA8" stroke-width="3"/>'
    for k in range(1, 4):
        o += f'<path d="M{x-w/2+k*w/4} {top+8} L{x-w/2+k*w/4} {base-8}" stroke="#E8DDC2" stroke-width="2"/>'
    if sleeve:
        o += f'<rect x="{x-w/2-14}" y="{top+10}" width="{w+28}" height="{white-10}" rx="8" fill="#8C7A5E" opacity=".88"/>'
    return o + '</g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ PIRASA ----------
p1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ PIRASA</span>
<h1 style="margin-top:50px">Pırasa<br>çamursuz<br>da olur! 🥬</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Beyaz kısmının sırrı:<br><span class="hl">ışık görmemek.</span></p>
<svg width="912" height="560" viewBox="0 0 912 560" style="position:absolute;bottom:100px;left:84px">
 <path d="M520 400 L860 400 L835 540 L545 540 Z" fill="#5B4A3A"/><rect x="505" y="387" width="370" height="28" rx="10" fill="#47392C"/>
 {leek(600,470,430,44,1.0)}{leek(690,470,470,50,1.0,True)}{leek(780,470,420,44,1.0)}
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="380">Serin hava +</text><text x="0" y="422">derin kap + sabır</text><text x="0" y="464" fill="#7A6A52" font-size="26">= bembeyaz pırasa</text></g>
</svg></div>"""

p2 = page("TANIYALIM", "Soğanın<br>uzun kuzeni", """<p>Pırasa (<b><i>Allium ampeloprasum</i></b>), soğan, sarımsak ve frenk soğanıyla <b>aynı cinstir</b> (<i>Allium</i>).</p><div style="height:30px"></div>"""
 + card("🥢", "<b>Yediğimiz \"gövde\" aslında</b> üst üste sarılmış <span class='hl'>yaprak kınları.</span> Buna sahte gövde denir.", 30)
 + card("❄️", "<b>Serin seven, soğuğa dayanıklı:</b> kış sebzesi olarak bilinir; çok sıcakta yavaşlar.", 30)
 + card("🌸", "<b>İki yıllık bitki:</b> soğuk bir dönemden sonra sert bir çiçek sapı ve top çiçek çıkarır.", 30)
 + card("⏳", "<b>Yavaş büyür:</b> tohumdan hasada <b>aylar</b> sürer. Sabır ister.", 30))

p3 = page("ŞEMA", "Beyaz kısım<br>nereden gelir?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M456 50 L456 610" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {leek(238,520,440,50,1.0)}
 {leek(680,520,440,50,1.0,True)}
 <g fill="#F7D98B"><circle cx="90" cy="80" r="26"/><circle cx="532" cy="80" r="26"/></g>
 <g stroke="#E2A817" stroke-width="4"><path d="M90 40 L90 30 M50 80 L40 80 M130 80 L140 80 M532 40 L532 30 M492 80 L482 80 M572 80 L582 80"/></g>
 <path d="M770 380 L740 380" stroke="#7A6A52" stroke-width="3"/>
 <g font-family="Poppins" font-size="22" font-weight="700" fill="#7A6A52"><text x="778" y="372">karton</text><text x="778" y="398">boru</text></g>
 <g font-family="Poppins" text-anchor="middle"><g font-size="30" font-weight="700"><text x="238" y="595" fill="#7A6A52">Işık alırsa</text><text x="680" y="595" fill="#2F5D2D">Işık almazsa</text></g>
  <g font-size="22" font-weight="600" fill="#7A6A52"><text x="238" y="630">gövde yeşillenir, sertleşir</text><text x="680" y="630">klorofil oluşmaz, beyaz kalır</text></g></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Tarlada dibine toprak çekilir (boğaz doldurma).</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">Topraksızda karton ya da koyu bir boru yeter.</tspan></text>
 </g>
</svg>""", SEMA)

p4 = page("ADIM ADIM", "Topraksız<br>pırasa",
   card("🌱", "<b>Küpe 1–2 tohum ek.</b> Çimlenme çoğu zaman 1–2 hafta. Soğangil tohumu çabuk bayatlar, <span class='hl'>taze tohum</span> seç.")
 + card("🪣", "<b>Derin kap:</b> damla + perlit/cocopeat ya da hava taşlı DWC kova iyi gider.")
 + card("🌿", "<b>Fide kalem inceliğine gelince</b> aktar; fideyi biraz <b>derine</b> yerleştir.")
 + card("🧻", "<b>Gövde kalınlaştıkça</b> alt kısmına karton ya da koyu boru geçir; ışığı kes.")
 + card("✂️", "<b>Hasat:</b> istediğin kalınlıkta dipten kes. İnce, genç pırasa da yenir."), SMALL)

p5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("🔍", "<b>Thrips:</b> yapraklarda gümüşi, çizgi çizgi lekeler. Yapışkan mavi tuzak işe yarar.")
 + card("🟠", "<b>Pas hastalığı:</b> turuncu kabarcıklar. Nemli, durgun havadan kaçın, havalandır.")
 + card("🐛", "<b>Pırasa güvesi:</b> tırtılı yaprak içinde <span class='hl'>tünel açar.</span> Böcek tülü korur.")
 + card("🪨", "<b>Borunun içine ortam dökme;</b> yaprak araları dolar, yıkaması zorlaşır.")
 + card("🌸", "<b>Çiçek sapı çıktıysa</b> gövde sertleşir; o bitkiyi vakit kaybetmeden hasat et."), SMALL)

p6 = page("ÖZET", "Kısacası…",
   card("❄️", "<b>Serin</b> sever, kışa uygundur.", 33, "26px 36px")
 + card("🪣", "<b>Derin kap,</b> derin dikim.", 33, "26px 36px")
 + card("🧻", "Beyaz gövde için <b>ışığı kes.</b>", 33, "26px 36px")
 + card("⏳", "<span class='hl'>Sabır:</span> hasat aylar sürer.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Pırasa zeytinyağlı mı, köfte mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: BÜYÜME EVRESİNE GÖRE BESLEME ----------
def bar(x, y, h, col, lbl):
    return (f'<rect x="{x}" y="{y-h}" width="56" height="{h}" rx="10" fill="{col}"/>'
            f'<text x="{x+28}" y="{y+34}" text-anchor="middle" font-size="26" font-weight="800" fill="#2E3B2A">{lbl}</text>')

def plant(x, base, stage):
    o = f'<path d="M{x} {base} L{x} {base-[60,150,170][stage]}" stroke="#6C8F4A" stroke-width="8" stroke-linecap="round"/>'
    leaves = [[(30, -40)], [(40, -50), (60, -100), (40, -140)], [(40, -50), (60, -100), (40, -140)]][stage]
    for i, (dx, dy) in enumerate(leaves):
        sgn = -1 if i % 2 else 1
        o += f'<ellipse cx="{x+sgn*dx/1.6}" cy="{base+dy}" rx="{dx/1.4}" ry="14" fill="#4E8A3C" transform="rotate({sgn*-25} {x+sgn*dx/1.6} {base+dy})"/>'
    if stage == 2:
        o += f'<circle cx="{x}" cy="{base-182}" r="14" fill="#F5C93B" stroke="#D3A21E" stroke-width="2"/>'
        o += f'<circle cx="{x+34}" cy="{base-70}" r="18" fill="#D9473B"/><circle cx="{x-34}" cy="{base-115}" r="15" fill="#D9473B"/>'
    return o

e1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">BESLEME</span>
<h1 style="margin-top:50px">Yaprak<br>dönemi mi,<br>meyve mi? 🍅</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Bitkinin evresi değişince<br><span class="hl">iştahı da değişir.</span></p>
<svg width="912" height="460" viewBox="0 0 912 460" style="position:absolute;bottom:110px;left:84px">
 <path d="M40 400 L872 400" stroke="#B59A6E" stroke-width="5" stroke-linecap="round"/>
 {plant(150,400,0)}{plant(440,400,1)}{plant(740,400,2)}
 <path d="M220 300 L340 300 M326 288 L342 300 L326 312" stroke="#3C6E3A" stroke-width="6" fill="none" stroke-linecap="round"/>
 <path d="M520 300 L640 300 M626 288 L642 300 L626 312" stroke="#3C6E3A" stroke-width="6" fill="none" stroke-linecap="round"/>
 <g font-family="Poppins" font-size="26" font-weight="700" fill="#7A6A52" text-anchor="middle"><text x="150" y="445">fide</text><text x="440" y="445">yaprak dönemi</text><text x="740" y="445">çiçek + meyve</text></g>
</svg></div>"""

e2 = page("TANIYALIM", "İki ana<br>evre", """<p>Bitkiler önce <b>yaprak ve gövde</b> büyütür, sonra <b>çiçek ve meyveye</b> döner. Bilimsel adları: <b>vejetatif</b> ve <b>generatif</b> evre.</p><div style="height:30px"></div>"""
 + card("🌿", "<b>Vejetatif (yaprak) dönem:</b> yeşil büyüme için <span class='hl'>azot (N)</span> öne çıkar.", 30)
 + card("🍅", "<b>Generatif (çiçek/meyve) dönem:</b> meyve dolumu için <span class='hl'>potasyum (K)</span> ihtiyacı artar.", 30)
 + card("🦴", "<b>Kalsiyum her dönem</b> gerekir; meyvelilerde eksikliği çiçek burnu çürüklüğüyle görülebilir.", 30)
 + card("🥬", "<b>Marul, fesleğen gibi yapraklılar</b> hep yaprak döneminde tutulur; çiçeğe kalkmaları istenmez.", 30))

e3 = page("ŞEMA", "Evreye göre<br>öne çıkanlar", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M456 50 L456 610" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <g font-family="Poppins" text-anchor="middle"><text x="238" y="90" font-size="32" font-weight="800" fill="#2F5D2D">🌿 Yaprak dönemi</text><text x="680" y="90" font-size="32" font-weight="800" fill="#B5543A">🍅 Çiçek + meyve</text></g>
 <g font-family="Poppins">
  <path d="M60 500 L420 500 M500 500 L860 500" stroke="#B59A6E" stroke-width="4"/>
  {bar(110,500,300,"#3C6E3A","N")}{bar(210,500,170,"#B59A6E","P")}{bar(310,500,220,"#D3A21E","K")}
  {bar(550,500,210,"#3C6E3A","N")}{bar(650,500,170,"#B59A6E","P")}{bar(750,500,330,"#D3A21E","K")}
 </g>
 <g font-family="Poppins" text-anchor="middle" font-size="22" font-weight="600" fill="#7A6A52"><text x="238" y="590">bol yeşil büyüme</text><text x="680" y="590">meyve dolumu, tat</text>
 <text x="456" y="630" font-size="20">Çubuklar yalnızca yönü gösterir, ölçü değildir.</text></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Fosfor iki dönemde de gerekir ama</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">"çok fosfor = çok çiçek" demek değildir.</tspan></text>
 </g>
</svg>""", SEMA)

e4 = page("ADIM ADIM", "Geçişi nasıl<br>yaparım?",
   card("👀", "<b>Bitkiyi izle:</b> ilk çiçek tomurcukları görününce generatif döneme geçiyor demektir.")
 + card("🧴", "<b>Gübrenin talimatına bak:</b> çoğu marka \"büyüme\" ve \"çiçek/meyve\" formülü ayrı satar.")
 + card("🔁", "<b>Tek seferde değil, kademeli geç;</b> çözeltiyi değiştirirken yeni formüle geç.")
 + card("📈", "<b>Meyvelilerde EC çoğu zaman</b> yapraklılardan <span class='hl'>daha yüksek</span> tutulur; ürün tablosuna uy.")
 + card("📟", "<b>Her değişiklikten sonra</b> EC ve pH'ı ölç, deftere yaz."), SMALL)

e5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("🌳", "<b>Meyve döneminde fazla azot:</b> bitki gürleşir ama <span class='hl'>çiçek ve meyve azalabilir.</span>")
 + card("💣", "<b>\"Çiçek güçlendirici\" ürünleri üst üste ekleme;</b> EC fırlar, kökler zarar görür.")
 + card("🔒", "<b>Fazla fosfor</b> çinko ve demir gibi mikro elementlerin alımını zorlaştırabilir.")
 + card("🍂", "<b>Azot eksikliği:</b> önce yaşlı (alt) yapraklar düzgünce sararır.")
 + card("🔥", "<b>Potasyum eksikliği:</b> yaşlı yaprakların kenarları kahverengileşip kurur."), SMALL)

e6 = page("ÖZET", "Kısacası…",
   card("🌿", "<b>Yaprak dönemi:</b> azot öne çıkar.", 33, "26px 36px")
 + card("🍅", "<b>Meyve dönemi:</b> potasyum öne çıkar.", 33, "26px 36px")
 + card("🔁", "Geçişi <b>kademeli</b> yap.", 33, "26px 36px")
 + card("📟", "<span class='hl'>Tahmin etme,</span> EC ile ölç.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Tek gübre mi, iki formül mü?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:92px">Pırasanın<br>beyazı ışık<br>görmez 🥬</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Işık almayan kısımda <b>klorofil oluşmaz,</b> bu yüzden gövde <span class="hl">beyaz kalır.</span> Tarlada dibine toprak çekilmesi bundandır.</p>
<svg width="912" height="340" viewBox="0 0 912 340" style="margin-top:30px">
 <g transform="rotate(-90 456 170) translate(0 -90)">{leek(456,420,440,64,1.0)}</g>
</svg>
<div class="card" style="margin-top:40px;padding:40px 44px"><div class="ic">🪣</div><p style="font-size:40px"><b>Topraksızda nasıl yapılır?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([p1, p2, p3, p4, p5, p6], "gun46/pirasa")
    render_post([e1, e2, e3, e4, e5, e6], "gun46/evre")
    render_story(story, "gun46/hikaye")
