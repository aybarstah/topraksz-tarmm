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
def mizuna_leaf(ang, L, color="#5E9E4E", red=False):
    """İnce beyaz saplı, derin tırtıklı (parçalı) mizuna yaprağı."""
    if red:
        color = "#8E3B5A"
    o = f'<g transform="rotate({ang})">'
    o += f'<path d="M0 0 L0 {-L:.0f}" stroke="#F2EEDC" stroke-width="9" stroke-linecap="round"/>'
    n = 6
    for i in range(n):
        t = 0.35 + 0.65 * i / (n - 1)
        y = -L * t
        sz = 34 * (1.1 - 0.55 * i / (n - 1))
        for d in (-1, 1):
            o += (f'<g transform="translate(0 {y:.0f}) rotate({d*55})">'
                  f'<path d="M0 0 C{sz*0.35:.0f} {-sz*0.3:.0f} {sz*0.3:.0f} {-sz:.0f} 0 {-sz*1.25:.0f} '
                  f'C{-sz*0.3:.0f} {-sz:.0f} {-sz*0.35:.0f} {-sz*0.3:.0f} 0 0 Z" fill="{color}" stroke="#3C6E3A" stroke-width="2.5"/></g>')
    o += f'<ellipse cx="0" cy="{-L-14:.0f}" rx="14" ry="22" fill="{color}" stroke="#3C6E3A" stroke-width="2.5"/>'
    o += f'<path d="M0 {-L*0.3:.0f} L0 {-L:.0f}" stroke="#F2EEDC" stroke-width="5" stroke-linecap="round"/>'
    return o + '</g>'

def mizuna(x, y, s=1.0, red=False, cut=False):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    angs = (-62, -42, -22, -6, 8, 24, 44, 64)
    for i, a in enumerate(angs):
        L = 230 + (40 if abs(a) < 30 else 0) - (i % 2) * 20
        if cut:
            L = 70 if abs(a) > 30 else 85
        o += mizuna_leaf(a, L, red=(red and i % 2 == 0))
    o += '<ellipse cx="0" cy="6" rx="34" ry="14" fill="#E9E1C8" stroke="#CDBF8E" stroke-width="3"/>'
    return o + '</g>'

def netpot(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M-60 0 L60 0 L45 90 L-45 90 Z" fill="#6B6B6B" stroke="#4A4A4A" stroke-width="4"/>'
    for i in range(-2, 3):
        o += f'<path d="M{i*20} 12 L{i*16} 80" stroke="#8C8C8C" stroke-width="7"/>'
    o += '<g stroke="#EADFC2" stroke-width="5" fill="none" stroke-linecap="round"><path d="M-10 90 q-20 60 -45 110"/><path d="M5 90 q5 70 -5 130"/><path d="M18 90 q25 55 50 100"/></g>'
    return o + '</g>'

def leaf(x, y, ang, s=1.0, mode=None):
    """mode: None sağlıklı, 'n' tamamen soluk sarı (damar dahil), 'mg' damar arası sarı (yaşlı), 'fe' damar arası sarı (genç)."""
    G, V = "#5E9E4E", "#3C6E3A"
    shape = "M0 0 C40 -20 70 -70 0 -150 C-70 -70 -40 -20 0 0 Z"
    o = f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">'
    if mode == "n":
        o += f'<path d="{shape}" fill="#E3D46E" stroke="#B9A846" stroke-width="3"/>'
        o += '<path d="M0 0 L0 -140" stroke="#C9B955" stroke-width="3.5" stroke-linecap="round"/>'
        for i, yy in enumerate((-35, -65, -95, -120)):
            l = (32, 36, 28, 16)[i]
            o += f'<path d="M0 {yy} l-{l} -{l*0.7:.0f}" stroke="#C9B955" stroke-width="3" stroke-linecap="round"/><path d="M0 {yy} l{l} -{l*0.7:.0f}" stroke="#C9B955" stroke-width="3" stroke-linecap="round"/>'
    elif mode in ("mg", "fe"):
        o += f'<path d="{shape}" fill="#E6CF5A" stroke="{V}" stroke-width="3"/>'
        o += '<path d="M0 0 L0 -140" stroke="#3C8A3A" stroke-width="5" stroke-linecap="round"/>'
        for i, yy in enumerate((-35, -65, -95, -120)):
            l = (32, 36, 28, 16)[i]
            o += f'<path d="M0 {yy} l-{l} -{l*0.7:.0f}" stroke="#3C8A3A" stroke-width="4" stroke-linecap="round"/><path d="M0 {yy} l{l} -{l*0.7:.0f}" stroke="#3C8A3A" stroke-width="4" stroke-linecap="round"/>'
    else:
        o += f'<path d="{shape}" fill="{G}" stroke="{V}" stroke-width="3"/>'
        o += f'<path d="M0 0 L0 -140" stroke="{V}" stroke-width="3.5" stroke-linecap="round"/>'
    return o + '</g>'

def plant(x, y, mode, s=1.0):
    """mode: 'n' alt yapraklar baştan sona soluk; 'mg' alt yaprak damar arası; 'fe' genç yaprak damar arası."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M0 0 L0 -430" stroke="#5E8E46" stroke-width="12" stroke-linecap="round"/>'
    levels = [(-60, 1), (-60, -1), (-150, 1), (-150, -1), (-240, 1), (-240, -1), (-330, 1), (-330, -1)]
    for i, (yy, d) in enumerate(levels):
        ang = 62 * d if i < 6 else 35 * d
        sc = 1.0 if i < 6 else 0.8
        m = None
        if mode in ("n", "mg") and i < 4:
            m = mode
        if mode == "fe" and i >= 6:
            m = "fe"
        o += leaf(0, yy, ang, sc, m)
    o += leaf(0, -425, 0, 0.55, "fe" if mode == "fe" else None)
    return o + '</g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ MİZUNA ----------
m1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ MİZUNA</span>
<h1 style="margin-top:50px">Kestikçe<br>yeniden<br>çıkan yeşillik</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Japon hardal yeşili mizuna<br>kışın <span class="hl">suda</span> çok rahat yetişir.</p>
<svg width="912" height="430" viewBox="0 0 912 430" style="position:absolute;bottom:110px;left:84px">
 {mizuna(250, 400, 1.0)}
 {mizuna(660, 400, 1.0, True)}
</svg></div>"""

m2 = page("TANIYALIM", "Mizuna<br>nedir?", """<p><b><i>Brassica rapa</i></b>, <b>lahanagiller</b> ailesindendir. Şalgam ve pak choi ile <b>aynı türdür</b>.</p><div style="height:30px"></div>"""
 + card("🇯🇵", "<b>Adı:</b> Japonca “su” (<i>mizu</i>) ve “yeşillik” (<i>na</i>) sözcüklerinden gelir; Japonya'da uzun zamandır yetiştirilir.", 29)
 + card("🌿", "<b>Görünüşü:</b> ince, beyaz saplar ve <span class='hl'>derin tırtıklı</span> yapraklar. Kırmızı-mor yapraklı çeşitleri de var.", 29)
 + card("🌶️", "<b>Tadı:</b> hafif hardalımsı, biberimsi; rokadan daha yumuşak. Salata karışımlarında sık kullanılır.", 29)
 + card("🍜", "<b>Mutfakta:</b> çiğ salatada, çorbada ya da son anda sotelenerek yenir.", 29))

m3 = page("ŞEMA", "Kes, yeniden<br>sürsün", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 {mizuna(240, 380, 0.95)}
 {netpot(240, 384, 0.9)}
 {mizuna(672, 380, 0.95, cut=True)}
 {netpot(672, 384, 0.9)}
 <path d="M410 300 L500 300" stroke="#3C6E3A" stroke-width="8" stroke-linecap="round"/><path d="M482 280 L505 300 L482 320" stroke="#3C6E3A" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 <g stroke="#C0392B" stroke-width="4" stroke-dasharray="10 8"><path d="M560 300 L784 300"/></g>
 <text x="790" y="292" font-family="Poppins" font-size="34">✂️</text>
 <g font-family="Poppins" font-size="25" font-weight="700" fill="#2F5D2D" text-anchor="middle">
  <text x="240" y="625">hasat zamanı</text>
  <text x="672" y="250" fill="#C0392B" font-size="23">tabandan birkaç cm yukarı</text>
  <text x="672" y="625">büyüme noktası kalır</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">Ortadaki büyüme noktasını kesme.</text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Ya dış yaprakları topla ya da tepeden biç.</tspan></text>
 </g>
</svg>""", SEMA)

m4 = page("ADIM ADIM", "Topraksız<br>yetiştirme",
   card("🌱", "<b>Çimlendir:</b> kaya yünü küpüne birkaç tohum koy; çoğu zaman birkaç günde çimlenir.")
 + card("🪴", "<b>Sistem:</b> NFT, DWC ya da Kratky çok uygundur. Birkaç gerçek yaprak çıkınca fideyi file saksıyla sisteme aktar.")
 + card("🧪", "<b>Besleme:</b> yapraklı yeşillik dozu yeterli; pH'ı 5,5–6,5 arasında tut.")
 + card("💡", "<b>Işık:</b> kışın pencere önü yetmez; 12–14 saat LED iyi gelir.")
 + card("✂️", "<b>Hasat:</b> genç yaprakları birkaç hafta içinde toplamaya başlayabilirsin; kestikçe yeniden sürer."), SMALL)

m5 = page("İPUCU &amp; HATALAR", "Acılaşmasın<br>diye…",
   card("🌡️", "<b>Serin sever:</b> sıcakta ve çok uzun günlerde çiçeğe kalkar; yapraklar sertleşir, tadı keskinleşir.")
 + card("🌼", "<b>Çiçek sapı görürsen:</b> hasadı hızlandır; çiçeğe kalkan bitki yaprak vermeyi yavaşlatır.")
 + card("📏", "<b>Sık ekim:</b> bebek yaprak için küpe birkaç tohum olur; büyük bitki istiyorsan aralığı aç.")
 + card("🐞", "<b>Zararlılar:</b> yaprak biti, pire böceği ve lahana tırtılı sever. Yaprak altına bak, böcek tülü kullan.")
 + card("🥶", "<b>Ilık durgun su:</b> kök çürümesine açık; DWC'de hava taşını çalıştır."), SMALL)

m6 = page("ÖZET", "Kısacası…",
   card("🥬", "Mizuna, <b>şalgamla aynı tür.</b>", 33, "26px 36px")
 + card("🌿", "Tırtıklı yaprak, <b>yumuşak acı.</b>", 33, "26px 36px")
 + card("❄️", "Kış için <b>serin ve hızlı</b> bir yeşillik.", 33, "26px 36px")
 + card("✂️", "Kes, <span class='hl'>yeniden sürsün.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Mizunayı daha önce duymuş muydun?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: AZOT EKSİKLİĞİ ----------
n1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">BESİN</span>
<h1 style="margin-top:50px">Alt yapraklar<br>baştan sona<br>soluk mu?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Damarlar dahil sararıyorsa<br>şüpheli: <span class="hl">azot</span>.</p>
<svg width="912" height="430" viewBox="0 0 912 430" style="position:absolute;bottom:110px;left:84px">
 {leaf(250, 410, 0, 2.5, "n")}
 <path d="M440 240 L560 240" stroke="#3C6E3A" stroke-width="8" stroke-linecap="round"/><path d="M540 218 L565 240 L540 262" stroke="#3C6E3A" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 {leaf(720, 410, 0, 2.5)}
</svg></div>"""

n2 = page("TANIYALIM", "Azot ne<br>işe yarar?", """<p>Azot (N), N-P-K'deki <b>N</b>'dir ve bitkinin en çok ihtiyaç duyduğu besindir.</p><div style="height:24px"></div>"""
 + card("🟩", "<b>Yeşil renk:</b> klorofilin yapısında bulunur; azot azalınca yaprak solar.", 29)
 + card("🧬", "<b>Büyüme:</b> protein ve amino asitlerin yapı taşıdır; yeni yaprak ve sürgün için gerekir.", 29)
 + card("💧", "<b>Topraksızda çoğu nitrattır:</b> gübrelerde azot çoğunlukla nitrat, az miktarda amonyum hâlinde bulunur.", 29)
 + card("🚚", "<b>Hareketlidir:</b> eksik kalınca yaşlı yapraktan gence taşınır; belirti <span class='hl'>önce alt yapraklarda</span> çıkar.", 29), SMALL)

n3 = page("ŞEMA", "Üç sararmayı<br>ayırt et", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <line x1="310" y1="50" x2="310" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <line x1="602" y1="50" x2="602" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {plant(165, 490, "n", 0.9)}
 {plant(456, 490, "mg", 0.9)}
 {plant(747, 490, "fe", 0.9)}
 <g font-family="Poppins" text-anchor="middle">
  <g font-size="29" font-weight="800"><text x="165" y="548" fill="#2F5D2D">Azot</text><text x="456" y="548" fill="#7A6A52">Magnezyum</text><text x="747" y="548" fill="#7A6A52">Demir</text></g>
  <g font-size="21" font-weight="600" fill="#7A6A52">
   <text x="165" y="584">alt yaprak,</text><text x="165" y="612">damarlar dahil soluk</text>
   <text x="456" y="584">alt yaprak,</text><text x="456" y="612">damar arası sarı</text>
   <text x="747" y="584">genç yaprak,</text><text x="747" y="612">damar arası sarı</text>
  </g>
 </g>
 <g font-family="Poppins" font-size="27" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">En alttaki 1–2 yaprağın yaşlanıp sararması normaldir.</text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Sararma yukarı tırmanıyorsa dikkat et.</tspan></text>
 </g>
</svg>""", SEMA)

n4 = page("NEDENLER", "Azot neden<br>eksilir?",
   card("📉", "<b>Çözelti çok seyreltik:</b> EC düşük; depoya hep düz su eklemek çözeltiyi zamanla sulandırır.", 27)
 + card("🧪", "<b>Eksik karışım:</b> A+B gübrenin yalnızca bir parçasını kullanmak ya da dozu atlamak.", 27)
 + card("🍃", "<b>Hızlı büyüme:</b> bitki büyüdükçe azotu hızla tüketir; uzun süre değişmeyen çözeltide oran bozulur.", 27)
 + card("🥶", "<b>Soğuk ve havasız kök:</b> alım yavaşlar; çözeltide azot olsa da bitki yeterince alamaz.", 27)
 + card("🟤", "<b>Kök çürümesi:</b> bitki yine sararır; kahverengi, kaygan kök varsa sorun gübre değil köktür.", 27), SMALL)

n5 = page("ÇÖZÜM", "Ne yapmalı?",
   card("📏", "<b>Önce ölç:</b> EC'yi ve pH'ı kontrol et (pH 5,5–6,5). Gübre etiketinde azot (N) oranına bak.")
 + card("🔄", "<b>Çözeltiyi tazele:</b> çok eskiyse depoyu boşaltıp etiketteki dozla yeniden hazırla.")
 + card("🧂", "<b>Kaynaklar:</b> kalsiyum nitrat ve potasyum nitrat azot taşır; ölçerek, etiketteki dozla ekle.")
 + card("⚖️", "<b>Abartma:</b> fazla azot koyu, yumuşak, gür yaprak yapar; yaprak biti çeker, meyvelilerde çiçeği azaltır.")
 + card("👀", "<b>Takip et:</b> çok sararmış alt yapraklar genelde geri dönmez; yeni yapraklar yeşil çıkıyorsa doğru yoldasın."), SMALL)

n6 = page("ÖZET", "Kısacası…",
   card("⬇️", "Alt yaprak baştan sona soluk → <b>N?</b>", 33, "26px 36px")
 + card("🟩", "Mg'de damarlar <b>yeşil kalır.</b>", 33, "26px 36px")
 + card("📉", "Düşük EC'ye ve <b>eski çözeltiye</b> bak.", 33, "26px 36px")
 + card("⚖️", "Fazlası da zarar: <span class='hl'>ölçerek ekle.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Bitkinde sararma altta mı üstte mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:90px">Bu tırtıklı<br>yeşillik<br>şalgamla aynı tür!</h1>
<p style="font-size:42px;margin-top:50px;line-height:1.45">Mizuna da şalgam da <i>Brassica rapa</i>'dır. Adı Japonca <span class="hl">“su yeşilliği”</span> anlamına gelir.</p>
<svg width="912" height="460" viewBox="0 0 912 460" style="margin-top:10px">
 {mizuna(456, 430, 1.25, True)}
</svg>
<div class="card" style="margin-top:20px;padding:36px 44px"><div class="ic">🪴</div><p style="font-size:40px"><b>Mizuna suda nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([m1, m2, m3, m4, m5, m6], "gun56/mizuna")
    render_post([n1, n2, n3, n4, n5, n6], "gun56/azot")
    render_story(story, "gun56/hikaye")
