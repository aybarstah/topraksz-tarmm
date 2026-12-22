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
def leaves(s=1.0, n=7, spread=150, cover=False):
    """Karnabaharın iri, mavimsi yeşil dış yaprakları (0,0 = baş merkezi)."""
    o = f'<g transform="scale({s})">'
    for i in range(n):
        ang = -90 + (i - (n - 1) / 2) * (spread / max(n - 1, 1))
        o += (f'<g transform="rotate({ang + 90})"><path d="M0 20 C-70 -20 -80 -150 0 -210 C80 -150 70 -20 0 20 Z" fill="#5E8F5A" stroke="#2F5D2D" stroke-width="4"/>'
              f'<path d="M0 10 L0 -190" stroke="#CFE0B8" stroke-width="5" stroke-linecap="round"/></g>')
    if cover:
        for ang in (-38, 38):
            o += (f'<g transform="rotate({ang}) translate(0 -10)"><path d="M0 30 C-75 10 -85 -100 0 -150 C85 -100 75 10 0 30 Z" fill="#6E9E63" stroke="#2F5D2D" stroke-width="4"/>'
                  f'<path d="M0 20 L0 -130" stroke="#CFE0B8" stroke-width="5" stroke-linecap="round"/></g>')
    return o + '</g>'

def curd(r=95, c="#FBF3DA", d="#D9C796", loose=False, s=1.0):
    """Baş: sıkı ya da gevşek, küçük yuvarlaklardan oluşan kütle."""
    o = f'<g transform="scale({s})">'
    if loose:
        for ang in range(0, 360, 40):
            o += f'<path d="M0 {r*0.55} L0 0" transform="rotate({ang})" stroke="#BFD39A" stroke-width="10" stroke-linecap="round"/>'
    pts = [(0, 0, r * 0.42)]
    for ring, (rr, k, sz) in enumerate(((r * 0.52, 7, r * 0.3), (r * 0.82, 11, r * 0.22))):
        for i in range(k):
            import math
            a = 2 * math.pi * i / k + ring * 0.3
            f = 1.35 if loose else 1.0
            pts.append((rr * f * math.cos(a), rr * f * 0.8 * math.sin(a) - (6 if ring else 0), sz * (0.75 if loose else 1)))
    for x, y, rr in sorted(pts, key=lambda p: p[1]):
        o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="{c}" stroke="{d}" stroke-width="3"/>'
        o += f'<circle cx="{x - rr*0.3:.1f}" cy="{y - rr*0.3:.1f}" r="{rr*0.28:.1f}" fill="#FFFFFF" opacity=".6"/>'
    return o + '</g>'

def plant(x, y, s=1.0, c="#FBF3DA", d="#D9C796", loose=False, r=95, cover=False, lv=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">{leaves(lv, cover=False)}{curd(r, c, d, loose)}'
            + (leaves(lv * 0.9, n=0, cover=True) if cover else '') + '</g>')

def block(x, y, w=200, h=110):
    o = f'<g transform="translate({x} {y})"><path d="M0 30 L40 0 L{w+40} 0 L{w} 30 Z" fill="#B8865A" stroke="#6E4A2C" stroke-width="4"/>'
    o += f'<rect x="0" y="30" width="{w}" height="{h}" fill="#9C6B43" stroke="#6E4A2C" stroke-width="4"/>'
    o += f'<path d="M{w} 30 L{w+40} 0 L{w+40} {h} L{w} {h+30} Z" fill="#7F5535" stroke="#6E4A2C" stroke-width="4"/>'
    for i in range(9):
        o += f'<path d="M{12+i*21} {44+(i*17)%70} l14 6" stroke="#6E4A2C" stroke-width="3" stroke-linecap="round" opacity=".6"/>'
    return o + '</g>'

def bucket(x, y, w=300, h=250, fill="#9C6B43", water=True):
    o = f'<g transform="translate({x} {y})">'
    o += f'<path d="M0 0 L{w} 0 L{w-30} {h} L30 {h} Z" fill="#E9DCC2" stroke="#7A6A52" stroke-width="6"/>'
    if water:
        o += f'<path d="M10 60 L{w-10} 60 L{w-30} {h-4} L30 {h-4} Z" fill="#BFDCE6" opacity=".85"/>'
    o += f'<path d="M30 {h-6} C60 {h-90} {w-60} {h-90} {w-30} {h-6} Z" fill="{fill}" opacity=".95"/>'
    for i in range(14):
        o += f'<circle cx="{50+(i*53)%(w-100)}" cy="{h-20-(i*29)%60}" r="4" fill="#6E4A2C" opacity=".7"/>'
    return o + '</g>'

def particle(cx, cy, ions, col):
    o = f'<circle cx="{cx}" cy="{cy}" r="120" fill="#9C6B43" stroke="#6E4A2C" stroke-width="5"/>'
    o += f'<path d="M{cx-70} {cy-30} q30 -20 60 0 M{cx+10} {cy+40} q30 -20 55 5 M{cx-60} {cy+50} q20 -14 40 0" stroke="#6E4A2C" stroke-width="5" fill="none" stroke-linecap="round"/>'
    import math
    for i, ion in enumerate(ions):
        a = 2 * math.pi * i / len(ions) - math.pi / 2
        x, y = cx + 150 * math.cos(a), cy + 150 * math.sin(a)
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="38" fill="{col}" stroke="#FFF9EE" stroke-width="4"/>'
        o += f'<text x="{x:.0f}" y="{y+10:.0f}" font-family="Poppins" font-size="26" font-weight="800" fill="#FFF9EE" text-anchor="middle">{ion}</text>'
    return o

# ---------- GÖNDERİ 1: TOPRAKSIZ KARNABAHAR ----------
h1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ KARNABAHAR</span>
<h1 style="margin-top:50px">Karnabahar<br>topraksız<br>yetişir mi?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Yetişir! Sırrı:<br><span class="hl">serin hava, stressiz fide.</span></p>
<svg width="912" height="520" viewBox="0 0 912 520" style="position:absolute;bottom:100px;left:84px">
 <path d="M520 330 L860 330 L835 515 L545 515 Z" fill="#E9DCC2" stroke="#7A6A52" stroke-width="6"/>
 {plant(690, 300, 1.05)}
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="380">Bitki başına</text><text x="0" y="422">bir kova +</text><text x="0" y="464" fill="#7A6A52" font-size="26">serin, aydınlık ortam</text></g>
</svg></div>"""

h2 = page("TANIYALIM", "Beyaz baş<br>aslında ne?", """<p>Karnabahar (<b><i>Brassica oleracea</i></b>) lahana, brokoli ve karalahana ile <b>aynı türdür.</b> Yediğimiz baş, <b>sıkışmış çiçek başlangıçlarından</b> oluşur.</p><div style="height:30px"></div>"""
 + card("🥦", "<b>Brokoliden farkı:</b> brokolide açmamış tomurcukları yeriz; karnabaharda gelişim <span class='hl'>tomurcuktan da önce</span> durur.", 30)
 + card("❄️", "<b>Serin mevsim sebzesi:</b> sıcakta baş gevşer, dağılır.", 30)
 + card("🎨", "<b>Renkli çeşitler:</b> mor, turuncu, yeşil; spiral desenli <b>Romanesko</b> da bu türdendir.", 30)
 + card("✂️", "<b>Çoğu zaman tek hasat:</b> ana baş kesilince brokoli gibi bol yan baş beklenmez.", 30))

h3 = page("ŞEMA", "Başına<br>bakıp anla", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M310 50 L310 610 M602 50 L602 610" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {plant(165, 330, 0.62)}
 {plant(456, 330, 0.62, c="#F3E3B0", d="#C9AE6A", loose=True)}
 <g transform="translate(747 330) scale(0.62)">{leaves(1.0)}{curd(38)}</g>
 <g font-family="Poppins" text-anchor="middle"><g font-size="29" font-weight="700"><text x="165" y="500" fill="#2F5D2D">Sıkı, düzgün</text><text x="456" y="500" fill="#B5543A">Gevşek, dağınık</text><text x="747" y="500" fill="#B5543A">Minik "düğme"</text></g>
  <g font-size="22" font-weight="600" fill="#7A6A52"><text x="165" y="540">hasat zamanı</text><text x="165" y="574">dibinden kes</text>
  <text x="456" y="540">sıcak ya da</text><text x="456" y="574">geç kalınmış hasat</text>
  <text x="747" y="540">fide stres yemiş:</text><text x="747" y="574">yaşlı fide, susuzluk</text></g></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Baş görününce her gün bak:</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">sıkıyken kes, beklersen dağılır.</tspan></text>
 </g>
</svg>""", SEMA)

h4 = page("ADIM ADIM", "Topraksız<br>karnabahar",
   card("🌱", "<b>Küpe 1–2 tohum ek.</b> Tohum çoğu zaman birkaç günde çimlenir.")
 + card("⏱️", "<b>Fideyi bekletme:</b> kök küpten çıkınca aktar. <span class='hl'>Yaşlı, sıkışmış fide</span> erken ve küçük baş yapar.")
 + card("🪣", "<b>Bitki başına bir kova:</b> hava taşlı DWC ya da damla + cocopeat/perlit. NFT kanalı bu iri bitkiye dar gelir.")
 + card("☀️", "<b>Bol ışık, serin ortam</b> ve düzenli su; büyümesi hiç duraklamasın.")
 + card("🍃", "<b>Baş görününce</b> dış yaprakları üstüne kapat, mandalla tuttur; baş güneşte sararmasın."), SMALL)

h5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("🔘", "<b>Düğme baş:</b> susuzluk, ani soğuk ya da yaşlı fide gibi bir stres yaşamıştır.")
 + card("🌡️", "<b>Sıcakta</b> baş gevşer, pütürlü ve yapraklı olur. Yazın değil, serin dönemde yetiştir.")
 + card("🪶", "<b>Yapraklar kamçı gibi daraldıysa</b> molibden eksikliği olabilir; pH çok düşükse artar.")
 + card("🟤", "<b>Gövde içi boş, baş kahverengi</b> ise bor eksikliği olabilir. Mikro elementli tam gübre kullan.")
 + card("🐛", "<b>Lahana kelebeği tırtılı</b> yaprağı deler. Böcek tülü en kolay önlemdir."), SMALL)

h6 = page("ÖZET", "Kısacası…",
   card("❄️", "<b>Serin</b> mevsim, <b>bol</b> ışık.", 33, "26px 36px")
 + card("⏱️", "Fideyi <b>genç</b> aktar.", 33, "26px 36px")
 + card("🍃", "Başı <b>yapraklarla</b> ört.", 33, "26px 36px")
 + card("✂️", "<span class='hl'>Sıkıyken</span> hasat et.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Beyaz mı, mor mu, Romanesko mu?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: COCOPEAT HAZIRLAMA ----------
c1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">YETİŞTİRME ORTAMI</span>
<h1 style="margin-top:50px">Cocopeat'i<br>paketten<br>çıkar, kullan?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Önce bir dur:<br><span class="hl">yıka, sonra tamponla.</span></p>
<svg width="912" height="470" viewBox="0 0 912 470" style="position:absolute;bottom:110px;left:84px">
 {block(20, 200)}
 <path d="M300 280 L420 280" stroke="#3C6E3A" stroke-width="10" stroke-linecap="round"/><path d="M400 255 L430 280 L400 305" stroke="#3C6E3A" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 {bucket(480, 160, 320, 270)}
 <g font-family="Poppins" font-size="26" font-weight="700" fill="#7A6A52" text-anchor="middle"><text x="140" y="420">pres blok</text><text x="640" y="460">ıslanınca kat kat şişer</text></g>
</svg></div>"""

c2 = page("TANIYALIM", "Cocopeat<br>nedir?", """<p>Hindistan cevizinin <b>lifli dış kabuğundan</b> elde edilen bir yan üründür. Suyu iyi tutar, gözenekli yapısıyla köke <b>hava</b> da bırakır.</p><div style="height:30px"></div>"""
 + card("🧂", "<b>Gizli sorun:</b> doğal olarak <span class='hl'>sodyum ve potasyum</span> taşıyabilir.", 30)
 + card("🧲", "<b>Tutma eğilimi:</b> ham cocopeat, çözeltideki <b>kalsiyum ve magnezyumu</b> kendine bağlar.", 30)
 + card("🌱", "<b>Sonuç:</b> çözeltin doğru olsa bile genç bitki ilk haftalarda bu besinlerden yeterince alamayabilir.", 30)
 + card("📦", "<b>Satış şekli:</b> çoğunlukla sıkıştırılmış blok; suyla açılır.", 30))

c3 = page("ŞEMA", "Tamponlama<br>ne demek?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 {particle(230, 270, ["Na⁺", "K⁺", "Na⁺", "K⁺", "Na⁺", "K⁺"], "#B5543A")}
 {particle(682, 270, ["Ca²⁺", "Mg²⁺", "Ca²⁺", "Mg²⁺", "Ca²⁺", "Ca²⁺"], "#3C6E3A")}
 <path d="M420 270 L490 270" stroke="#7A6A52" stroke-width="8" stroke-linecap="round"/><path d="M472 250 L496 270 L472 290" stroke="#7A6A52" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 <g font-family="Poppins" text-anchor="middle"><g font-size="30" font-weight="700"><text x="230" y="510" fill="#B5543A">Ham cocopeat</text><text x="682" y="510" fill="#2F5D2D">Tamponlanmış</text></g>
  <g font-size="22" font-weight="600" fill="#7A6A52"><text x="230" y="550">tutma yerlerinde sodyum,</text><text x="230" y="584">potasyum var</text>
  <text x="682" y="550">yerleri kalsiyum ve</text><text x="682" y="584">magnezyum doldurdu</text></g></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Yerler dolunca cocopeat, bitkinin</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">kalsiyumunu ve magnezyumunu çalmaz.</tspan></text>
 </g>
</svg>""", SEMA)

c4 = page("ADIM ADIM", "Kullanıma<br>hazırla",
   card("🪣", "<b>Şişir:</b> bloğu büyük bir kaba koy, suyu azar azar ekle. Hacmi birkaç katına çıkar.")
 + card("🚿", "<b>Yıka:</b> bol suyla durula, süzülen suyun <b>EC'sini ölç;</b> değer düşüp sabitlenene kadar sürdür.")
 + card("🧪", "<b>Tamponla:</b> kalsiyum (ve magnezyum) içeren gübreyle hazırlanan çözeltide bekletip ıslat; oranı ürünün önerisine göre ayarla.")
 + card("💧", "<b>Tekrar süzdür:</b> fazla çözeltiyi akıt, gerekirse bir kez daha durula.")
 + card("⚪", "<b>Havalandır:</b> perlitle karıştır, dikimden önce EC ve pH'ı kontrol et."), SMALL)

c5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("🏷️", "<b>Etiketi oku:</b> \"yıkanmış\" ve \"tamponlanmış (buffered)\" yazan ürünlerde bu işlem <span class='hl'>yapılmış olabilir.</span>")
 + card("🍂", "<b>İlk haftalarda sararma</b> ve kalsiyum-magnezyum eksikliği belirtisi görürsen ortamı şüpheli say.")
 + card("🏜️", "<b>Tamamen kurutma:</b> kuruyan ortamda tuz yoğunlaşır, yeniden ıslatmak da zorlaşabilir.")
 + card("🌫️", "<b>Çok ince toz</b> tek başına sıkışıp havasız kalabilir; lif/cips ya da perlit ekle.")
 + card("♻️", "<b>Tekrar kullanılabilir:</b> yıkayıp yeniden hazırla. Hastalık çıkan ortamı ise kullanma."), SMALL)

c6 = page("ÖZET", "Kısacası…",
   card("🪣", "<b>Şişir</b> ve bol suyla <b>yıka.</b>", 33, "26px 36px")
 + card("📏", "Süzülen suyun <b>EC'sine</b> bak.", 33, "26px 36px")
 + card("🧪", "Kalsiyumla <span class='hl'>tamponla.</span>", 33, "26px 36px")
 + card("⚪", "<b>Perlit</b> ekle, kurutma.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sen cocopeat\'i hazırlıyor musun?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:92px">Karnabahar<br>neden bu<br>kadar beyaz?</h1>
<p style="font-size:44px;margin-top:50px;line-height:1.45">Çünkü güneşi pek görmez! Dış yapraklar başı örter, üretici de çoğu zaman yaprakları üstüne bağlar. <span class="hl">Işık alan baş</span> kremleşip sararabilir.</p>
<svg width="912" height="470" viewBox="0 0 912 470" style="margin-top:20px">
 {plant(250, 300, 0.95, cover=True)}{plant(662, 300, 0.95, c="#F1DC92", d="#C2A24E")}
 <g font-family="Poppins" font-size="30" font-weight="700" text-anchor="middle"><text x="250" y="460" fill="#2F5D2D">yaprak örtüsü</text><text x="662" y="460" fill="#B5543A">güneş görmüş</text></g>
</svg>
<div class="card" style="margin-top:30px;padding:36px 44px"><div class="ic">🪣</div><p style="font-size:40px"><b>Topraksızda nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([h1, h2, h3, h4, h5, h6], "gun49/karnabahar")
    render_post([c1, c2, c3, c4, c5, c6], "gun49/cocopeat")
    render_story(story, "gun49/hikaye")
