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
def tops(s=1.0):
    """Havucun ince, tüy gibi yaprakları (0,0 = havucun omzu)."""
    o = f'<g transform="scale({s})">'
    for ang in (-32, -14, 4, 20, 36):
        o += f'<g transform="rotate({ang})"><path d="M0 0 L0 -170" stroke="#5B8F45" stroke-width="6" stroke-linecap="round"/>'
        for k, w in ((-70, 26), (-95, 32), (-120, 28), (-145, 20), (-165, 12)):
            o += f'<path d="M0 {k} L{-w} {k-22} M0 {k} L{w} {k-22}" stroke="#3F7A3A" stroke-width="7" stroke-linecap="round"/>'
        o += '</g>'
    return o + '</g>'

def carrot(x, y, c="#E8842C", d="#B95F16", L=230, w=42, s=1.0, green=False):
    o = f'<g transform="translate({x} {y}) scale({s})">' + tops()
    o += f'<path d="M{-w} 6 C{-w} -14 {w} -14 {w} 6 C{w} {L*0.4} {w*0.4} {L*0.8} 0 {L} C{-w*0.4} {L*0.8} {-w} {L*0.4} {-w} 6 Z" fill="{c}" stroke="{d}" stroke-width="4"/>'
    if green:
        o += f'<path d="M{-w+2} 6 C{-w} -12 {w} -12 {w-2} 6 C{w-2} 20 {w-3} 30 {w-4} 38 C10 48 -10 48 {-w+4} 38 C{-w+3} 30 {-w+2} 20 {-w+2} 6 Z" fill="#7FA24A"/>'
    for a, b, k in ((-0.7, -0.1, .28), (0.15, 0.6, .42), (-0.5, 0, .56), (0, 0.35, .7)):
        o += f'<path d="M{w*a} {L*k} L{w*b} {L*k+3}" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    return o + '</g>'

def forked(x, y):
    return (f'<g transform="translate({x} {y})">' + tops() +
            '<path d="M-42 6 C-42 -14 42 -14 42 6 C44 60 40 80 50 120 C56 150 66 165 74 186 C44 176 22 150 8 118 C0 150 -26 172 -56 180 C-40 150 -36 130 -40 90 Z" fill="#E8842C" stroke="#B95F16" stroke-width="4" stroke-linejoin="round"/></g>')

def leaf(x, y, s=1.0, rot=0, fill="#4E8A3C", marks=""):
    """Kabak/salatalık benzeri loplu yaprak."""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 100 L0 175" stroke="#6C8F4A" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M0 105 C-50 140 -125 110 -112 45 C-150 0 -120 -60 -70 -62 C-55 -110 -20 -125 0 -140 C20 -125 55 -110 70 -62 C120 -60 150 0 112 45 C125 110 50 140 0 105 Z" fill="{fill}" stroke="#2F5D2D" stroke-width="4"/>'
            f'<path d="M0 102 L0 -110 M0 80 L-85 40 M0 80 L85 40 M0 30 L-85 -20 M0 30 L85 -20" stroke="#2F5D2D" stroke-width="4" stroke-linecap="round" opacity=".55"/>{marks}</g>')

def powder():
    o = '<filter id="b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>'
    for cx, cy, r in ((-60, -20, 30), (45, -50, 34), (-20, 40, 26), (70, 30, 24), (-75, 60, 20), (5, -95, 18)):
        o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" opacity=".9" filter="url(#b)"/><circle cx="{cx+14}" cy="{cy+12}" r="{r*0.6}" fill="#FFFFFF" opacity=".8" filter="url(#b)"/>'
    return o

def angular():
    o = ''
    for pts in ("-70,-25 -40,-38 -22,-10 -48,8", "28,-52 62,-44 56,-14 24,-18", "-50,45 -18,36 -14,66 -44,72", "40,18 76,10 82,40 48,46"):
        o += f'<polygon points="{pts}" fill="#E5C445" stroke="#B9962C" stroke-width="2"/>'
    return o

# ---------- GÖNDERİ 1: TOPRAKSIZ HAVUÇ ----------
h1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ HAVUÇ</span>
<h1 style="margin-top:50px">Havuç<br>topraksız<br>olur mu? 🥕</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Olur! Ama suya değil,<br><span class="hl">derin ve gevşek ortama.</span></p>
<svg width="912" height="560" viewBox="0 0 912 560" style="position:absolute;bottom:100px;left:84px">
 <path d="M450 270 L900 270 L878 545 L472 545 Z" fill="#E9DCC2" stroke="#7A6A52" stroke-width="6"/>
 <g fill="#FFFFFF" stroke="#D8C7A4" stroke-width="2">{''.join(f'<circle cx="{496+(i*137)%360}" cy="{292+(i*89)%238}" r="{6+i%4}"/>' for i in range(44))}</g>
 {carrot(550,278,L=215,w=36)}{carrot(668,278,L=235,w=38)}{carrot(786,278,L=210,w=36)}
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="400">Taşsız ortam +</text><text x="0" y="442">derin kap</text><text x="0" y="484" fill="#7A6A52" font-size="26">= düzgün, uzun havuç</text></g>
</svg></div>"""

h2 = page("TANIYALIM", "Yediğimiz şey<br>bir kök", """<p>Havuç (<b><i>Daucus carota</i></b>), maydanoz ve dereotuyla <b>aynı ailedendir.</b> Besinini kalınlaşan <b>kazık kökünde</b> saklar.</p><div style="height:30px"></div>"""
 + card("🎨", "<b>İlk ekilen havuçlar</b> <span class='hl'>mor ve sarıydı;</span> turuncu havuç yüzyıllar sonra Avrupa'da yaygınlaştı.", 30)
 + card("❄️", "<b>Serin mevsim sebzesi:</b> sıcakta kök kısa ve tatsız kalabilir.", 30)
 + card("🌸", "<b>İki yıllık bitki:</b> ilk yıl kök yapar, soğuk dönemden sonra çiçeğe kalkar.", 30)
 + card("🐢", "<b>Sabır ister:</b> çimlenmesi çoğu zaman 1–3 hafta, hasadı 2–4 ay sürer.", 30))

h3 = page("ŞEMA", "Havuç neden<br>çatallanır?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <rect x="50" y="250" width="376" height="290" rx="14" fill="#E9DCC2"/><rect x="486" y="250" width="376" height="290" rx="14" fill="#E9DCC2"/>
 <path d="M456 50 L456 610" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {carrot(238,258,L=250,w=44)}
 {forked(674,258)}
 <ellipse cx="682" cy="432" rx="34" ry="27" fill="#9A9284" stroke="#6F685C" stroke-width="4"/>
 <ellipse cx="560" cy="350" rx="24" ry="18" fill="#9A9284" stroke="#6F685C" stroke-width="4"/><ellipse cx="800" cy="480" rx="28" ry="20" fill="#9A9284" stroke="#6F685C" stroke-width="4"/>
 <g font-family="Poppins" text-anchor="middle"><g font-size="30" font-weight="700"><text x="238" y="588" fill="#2F5D2D">Gevşek ve derin</text><text x="674" y="588" fill="#B5543A">Taşlı ya da sıkışık</text></g>
  <g font-size="22" font-weight="600" fill="#7A6A52"><text x="238" y="624">kök dümdüz iner</text><text x="674" y="624">kök ucu engele çarpar, dallanır</text></g></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Fideyi başka kaba taşımak da kök ucunu zedeler:</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">havucu yerine doğrudan ek.</tspan></text>
 </g>
</svg>""", SEMA)

h4 = page("ADIM ADIM", "Topraksız<br>havuç",
   card("🪣", "<b>Derin kap seç:</b> havucun boyundan daha derin olsun. Altında drenaj deliği bulunsun.")
 + card("⚪", "<b>İnce, gevşek ortam:</b> perlit + cocopeat karışımı. <span class='hl'>İri hidroton uygun değildir.</span>")
 + card("🌱", "<b>Yüzeye yakın ek:</b> tohum küçüktür, üstünü ince ört. Çimlenene kadar yüzeyi nemli tut.")
 + card("✂️", "<b>Seyrelt:</b> fideler arasında yaklaşık 5 cm kalsın. Fazlasını makasla kes.")
 + card("💧", "<b>Damla sulama ver:</b> ortam nemli olsun ama su içinde kalmasın."), SMALL)

h5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("🟢", "<b>Omzu yeşerdiyse</b> ışık görmüştür; tadı acılaşabilir. Üstünü ortamla ört.")
 + card("💥", "<b>Çatlıyorsa:</b> çoğu zaman kuru kalıp birden bol su almıştır. Düzenli sula.")
 + card("🌿", "<b>Fazla azot:</b> gür yaprak, küçük kök.")
 + card("🌊", "<b>NFT ve DWC</b> havuca pek uygun değildir; kök düzgün kalınlaşacak destek bulamaz.")
 + card("🥕", "<b>Kısa çeşitle başla:</b> yuvarlak ve kısa havuçlar sığ kapta da olur."), SMALL)

h6 = page("ÖZET", "Kısacası…",
   card("🪣", "<b>Derin</b> kap, <b>gevşek</b> ortam.", 33, "26px 36px")
 + card("🌱", "<b>Doğrudan ek,</b> taşıma.", 33, "26px 36px")
 + card("💧", "<b>Düzenli</b> sula, çatlatma.", 33, "26px 36px")
 + card("🟢", "Omzunu <span class='hl'>ışıktan koru.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Turuncu mu, mor mu denerdin?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: KÜLLEME ----------
k1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">BİTKİ SAĞLIĞI</span>
<h1 style="margin-top:50px">Yaprağa<br>un mu<br>serpildi? 🍃</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Hayır, bu bir mantar:<br><span class="hl">külleme.</span></p>
<svg width="912" height="500" viewBox="0 0 912 500" style="position:absolute;bottom:110px;left:84px">
 {leaf(270,250,1.25,-10)}{leaf(650,250,1.25,10,marks=powder())}
 <g font-family="Poppins" font-size="26" font-weight="700" fill="#7A6A52" text-anchor="middle"><text x="270" y="40">sağlıklı</text><text x="650" y="40">külleme</text></g>
</svg></div>"""

k2 = page("TANIYALIM", "Külleme<br>nedir?", """<p>Yaprağın <b>üstünde yaşayan</b> bir mantar hastalığıdır. Beyaz, un gibi lekeler yapar; lekeler büyüyüp birleşir.</p><div style="height:30px"></div>"""
 + card("💧", "<b>Şaşırtan yanı:</b> çoğu mantarın aksine yaprağın <span class='hl'>ıslak olması gerekmez.</span>", 30)
 + card("🌡️", "<b>Sevdiği koşullar:</b> ılık hava (yaklaşık 15–27 °C), gölge, sıkışık ve havasız ortam.", 30)
 + card("🥒", "<b>En çok:</b> salatalık, kabak, kavun; domates, biber ve fesleğende de görülür.", 30)
 + card("🔎", "<b>Türü çoktur:</b> salatalıktaki külleme genelde komşu marula geçmez; her tür belli bitkileri sever.", 30))

k3 = page("ŞEMA", "Külleme mi,<br>mildiyö mü?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M456 50 L456 610" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {leaf(238,220,1.15,marks=powder())}
 {leaf(674,220,1.15,marks=angular())}
 <g font-family="Poppins" text-anchor="middle"><g font-size="32" font-weight="700"><text x="238" y="485" fill="#2F5D2D">Külleme</text><text x="674" y="485" fill="#B5543A">Mildiyö</text></g>
  <g font-size="23" font-weight="600" fill="#7A6A52"><text x="238" y="530">beyaz, un gibi lekeler</text><text x="238" y="564">silince elde toz kalır</text><text x="238" y="598">ıslak yaprak gerekmez</text>
  <text x="674" y="530">üstte sarı lekeler</text><text x="674" y="564">altta gri-mor küf</text><text x="674" y="598">ıslak yaprağı sever</text></g></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Karıştırma: ikisinin çözümü aynı değildir.</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">Yaprağın altına da mutlaka bak.</tspan></text>
 </g>
</svg>""", SEMA)

k4 = page("ADIM ADIM", "Görünce<br>ne yapmalı?",
   card("✂️", "<b>Lekeli yaprakları kes,</b> sallamadan poşete koy ve ortamdan uzaklaştır.")
 + card("🌬️", "<b>Hava akımı ver:</b> küçük bir fan çalıştır, sık yaprakları seyrelt.")
 + card("☀️", "<b>Işığı artır:</b> gölgede kalan alt yapraklar <span class='hl'>ilk hedeftir.</span>")
 + card("🧴", "<b>Gerekirse ilaç:</b> o bitki için ruhsatlı bir ürünü etiketine göre, erken dönemde kullan.")
 + card("🧼", "<b>Aletleri temizle:</b> makası ve ellerini diğer bitkilere geçmeden yıka."), SMALL)

k5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("⏰", "<b>\"Birkaç leke, geçer\" deme;</b> sporlar havayla hızla yayılır.")
 + card("🔥", "<b>Kükürdü sıcakta atma:</b> 32 °C'ye yaklaşınca yaprağı yakabilir. Bazı kabak ve kavun çeşitleri de hassastır.")
 + card("🚫", "<b>Kükürt ve yağı</b> peş peşe kullanma; arada en az 2 hafta olsun.")
 + card("🌿", "<b>Fazla azot</b> taze ve yumuşak yaprak yapar; külleme bunu sever.")
 + card("🛡️", "<b>En kolay yol:</b> tohum alırken küllemeye dayanıklı çeşit seç."), SMALL)

k6 = page("ÖZET", "Kısacası…",
   card("🍃", "Beyaz toz = <b>külleme.</b>", 33, "26px 36px")
 + card("✂️", "Lekeli yaprağı <b>hemen</b> al.", 33, "26px 36px")
 + card("🌬️", "<b>Hava + ışık</b> en iyi önlem.", 33, "26px 36px")
 + card("🛡️", "<span class='hl'>Dayanıklı çeşit</span> seç.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Senin bitkinde de çıktı mı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:92px">Havuç eskiden<br>turuncu<br>değildi! 🥕</h1>
<p style="font-size:44px;margin-top:50px;line-height:1.45">Bilinen ilk ekili havuçlar <span class="hl">mor ve sarıydı.</span> Turuncu havuç yüzyıllar sonra Avrupa'da ortaya çıktı.</p>
<svg width="912" height="470" viewBox="0 0 912 470" style="margin-top:20px">
 {carrot(200,200,"#6B3A78","#43204E",L=250,w=46)}{carrot(456,200,"#EDC24A","#B98F1E",L=250,w=46)}{carrot(712,200,L=250,w=46)}
</svg>
<div class="card" style="margin-top:30px;padding:36px 44px"><div class="ic">🪣</div><p style="font-size:40px"><b>Topraksızda nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([h1, h2, h3, h4, h5, h6], "gun48/havuc")
    render_post([k1, k2, k3, k4, k5, k6], "gun48/kulleme")
    render_story(story, "gun48/hikaye")
