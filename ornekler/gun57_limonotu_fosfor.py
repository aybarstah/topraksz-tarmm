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
def lg_leaf(x0, top, dx, h, w=14, color="#6FA85A"):
    """Limon otunun uzun, kavisli şerit yaprağı."""
    return (f'<path d="M{x0} {top} Q{x0 + dx*0.25:.0f} {top - h:.0f} {x0 + dx:.0f} {top - h*0.55:.0f}" '
            f'stroke="{color}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x0} {top} Q{x0 + dx*0.25:.0f} {top - h:.0f} {x0 + dx:.0f} {top - h*0.55:.0f}" '
            f'stroke="#3C6E3A" stroke-width="2" fill="none" stroke-linecap="round" opacity="0.6"/>')

def stalk(x, y, h=120, w=26):
    """Açık renkli, kalın sap dibi."""
    return (f'<path d="M{x - w/2:.0f} {y} L{x - w/2 + 3:.0f} {y - h} L{x + w/2 - 3:.0f} {y - h} L{x + w/2:.0f} {y} Z" '
            f'fill="#EDE6C3" stroke="#C9B98A" stroke-width="3"/>'
            f'<path d="M{x - w/2:.0f} {y} L{x + w/2:.0f} {y}" stroke="#B98A8A" stroke-width="6" stroke-linecap="round"/>')

def lemongrass(x, y, s=1.0, leaves=True):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    offs = (-30, -10, 10, 30)
    if leaves:
        specs = [(-30, -230, 330), (-30, -150, 280), (-10, -90, 360), (-10, 60, 340),
                 (10, -40, 380), (10, 140, 300), (30, 220, 330), (30, 110, 260)]
        for ox, dx, h in specs:
            o += lg_leaf(ox, -110, dx, h)
    for ox in offs:
        o += stalk(ox, 0, 120, 26)
    return o + '</g>'

def bare_stalk(x, y, s=1.0, roots=False):
    """Market sapı: üstü kesilmiş, dış kuru yaprakları soyulmuş."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    if roots:
        o += '<g stroke="#EADFC2" stroke-width="5" fill="none" stroke-linecap="round"><path d="M-8 0 q-20 40 -40 70"/><path d="M0 0 q4 45 -4 85"/><path d="M8 0 q22 35 40 62"/><path d="M-4 0 q-8 30 -22 50"/></g>'
    o += '<path d="M-20 0 L-16 -230 L16 -230 L20 0 Z" fill="#EDE6C3" stroke="#C9B98A" stroke-width="3"/>'
    o += '<path d="M-16 -230 L-12 -262 L12 -262 L16 -230 Z" fill="#9CC17E" stroke="#6FA85A" stroke-width="3"/>'
    o += '<path d="M-6 -20 L-4 -220 M6 -20 L4 -220" stroke="#D8CBA0" stroke-width="3"/>'
    o += '<path d="M-20 0 L20 0" stroke="#B98A8A" stroke-width="7" stroke-linecap="round"/>'
    return o + '</g>'

def netpot(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M-60 0 L60 0 L45 90 L-45 90 Z" fill="#6B6B6B" stroke="#4A4A4A" stroke-width="4"/>'
    for i in range(-2, 3):
        o += f'<path d="M{i*20} 12 L{i*16} 80" stroke="#8C8C8C" stroke-width="7"/>'
    o += '<g stroke="#EADFC2" stroke-width="5" fill="none" stroke-linecap="round"><path d="M-10 90 q-20 60 -45 110"/><path d="M5 90 q5 70 -5 130"/><path d="M18 90 q25 55 50 100"/></g>'
    return o + '</g>'

def leaf(x, y, ang, s=1.0, mode=None):
    """mode: None sağlıklı, 'p' koyu yeşil + mor (fosfor), 'n' baştan sona soluk (azot), 'k' kenar yanığı (potasyum)."""
    G, V = "#5E9E4E", "#3C6E3A"
    shape = "M0 0 C40 -20 70 -70 0 -150 C-70 -70 -40 -20 0 0 Z"
    o = f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">'
    if mode == "p":
        o += f'<path d="{shape}" fill="#2F5A33" stroke="#6E2F5E" stroke-width="10" stroke-linejoin="round"/>'
        o += f'<g transform="translate(0 -4) scale(0.86)"><path d="{shape}" fill="#3A5E3A"/></g>'
        o += '<path d="M0 0 L0 -140" stroke="#7B3A6B" stroke-width="5" stroke-linecap="round"/>'
        for i, yy in enumerate((-35, -65, -95, -120)):
            l = (32, 36, 28, 16)[i]
            o += f'<path d="M0 {yy} l-{l} -{l*0.7:.0f}" stroke="#7B3A6B" stroke-width="4" stroke-linecap="round"/><path d="M0 {yy} l{l} -{l*0.7:.0f}" stroke="#7B3A6B" stroke-width="4" stroke-linecap="round"/>'
    elif mode == "n":
        o += f'<path d="{shape}" fill="#E3D46E" stroke="#B9A846" stroke-width="3"/>'
        o += '<path d="M0 0 L0 -140" stroke="#C9B955" stroke-width="3.5" stroke-linecap="round"/>'
    elif mode == "k":
        o += f'<path d="{shape}" fill="#E6CF5A" stroke="#8A5A2E" stroke-width="12" stroke-linejoin="round"/>'
        o += f'<g transform="translate(0 -12) scale(0.72)"><path d="{shape}" fill="{G}"/></g>'
        o += f'<path d="M0 0 L0 -140" stroke="{V}" stroke-width="3.5" stroke-linecap="round"/>'
    else:
        o += f'<path d="{shape}" fill="{G}" stroke="{V}" stroke-width="3"/>'
        o += f'<path d="M0 0 L0 -140" stroke="{V}" stroke-width="3.5" stroke-linecap="round"/>'
    return o + '</g>'

def plant(x, y, mode, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    stem = "#6E3A5E" if mode == "p" else "#5E8E46"
    o += f'<path d="M0 0 L0 -430" stroke="{stem}" stroke-width="12" stroke-linecap="round"/>'
    levels = [(-60, 1), (-60, -1), (-150, 1), (-150, -1), (-240, 1), (-240, -1), (-330, 1), (-330, -1)]
    for i, (yy, d) in enumerate(levels):
        ang = 62 * d if i < 6 else 35 * d
        sc = 1.0 if i < 6 else 0.8
        m = mode if i < 4 else None
        o += leaf(0, yy, ang, sc, m)
    o += leaf(0, -425, 0, 0.55)
    return o + '</g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ LİMON OTU ----------
l1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ LİMON OTU</span>
<h1 style="margin-top:50px">Marketteki<br>saptan<br>bitki çıkar</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Limon kokulu bu çim,<br>bir bardak <span class="hl">suda</span> kök salar.</p>
<svg width="912" height="430" viewBox="0 0 912 430" style="position:absolute;bottom:110px;left:84px">
 {lemongrass(300, 420, 0.95)}
 {bare_stalk(700, 400, 1.2, roots=False)}
 <path d="M520 260 L610 260" stroke="#3C6E3A" stroke-width="8" stroke-linecap="round"/><path d="M528 240 L505 260 L528 280" stroke="#3C6E3A" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</svg></div>"""

l2 = page("TANIYALIM", "Limon otu<br>nedir?", """<p><b><i>Cymbopogon citratus</i></b>, <b>buğdaygiller</b> ailesindendir. Yani bir çimdir; mısır ve buğdayla akrabadır.</p><div style="height:26px"></div>"""
 + card("🍋", "<b>Kokusu:</b> limon kabuğunda da bulunan <span class='hl'>sitral</span> adlı bileşikten gelir; limonla akraba değildir.", 29)
 + card("🌏", "<b>Kökeni:</b> tropik Asya. Tayland ve Vietnam mutfağının temel aromalarından biridir.", 29)
 + card("🌾", "<b>Görünüşü:</b> uzun, şerit gibi yapraklar; dipte kalın, açık renkli saplar. Zamanla öbek oluşturur.", 29)
 + card("🍵", "<b>Mutfakta:</b> sapın alt kısmı ince doğranır ya da ezilip çorbaya atılır; yaprakları çay yapılır.", 29), SMALL)

l3 = page("ŞEMA", "Saptan bitkiye<br>3 adım", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <line x1="310" y1="50" x2="310" y2="560" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <line x1="602" y1="50" x2="602" y2="560" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {bare_stalk(165, 420, 1.0)}
 <g stroke="#C0392B" stroke-width="4" stroke-dasharray="10 8"><path d="M95 150 L235 150"/></g>
 <text x="240" y="160" font-family="Poppins" font-size="30">✂️</text>
 <rect x="386" y="230" width="140" height="250" rx="16" fill="#E8F1F4" stroke="#9DB7C2" stroke-width="5" opacity="0.9"/>
 <rect x="390" y="370" width="132" height="106" rx="12" fill="#BFD9E3"/>
 {bare_stalk(456, 450, 0.95, roots=True)}
 {lemongrass(747, 340, 0.5)}
 {netpot(747, 344, 0.85)}
 <g font-family="Poppins" text-anchor="middle">
  <g font-size="29" font-weight="800" fill="#2F5D2D"><text x="165" y="590">1. Hazırla</text><text x="456" y="590">2. Suya koy</text><text x="747" y="590">3. Aktar</text></g>
  <g font-size="21" font-weight="600" fill="#7A6A52">
   <text x="165" y="622">soy ve üstünü kes</text><text x="456" y="622">dibi birkaç cm suda</text><text x="747" y="622">kök birkaç cm olunca</text>
  </g>
 </g>
 <g font-family="Poppins" font-size="27" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">Dibi sağlam, taze ve sert sap seç.</text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Kurumuş ya da kesilmiş dip kök vermez.</tspan></text>
 </g>
</svg>""", SEMA)

l4 = page("ADIM ADIM", "Topraksız<br>yetiştirme",
   card("🛒", "<b>Sap seç:</b> dibi (kök tablası) yerinde, dolgun ve taze saplar. Birkaç tane al; hepsi köklenmeyebilir.", 27)
 + card("✂️", "<b>Hazırla:</b> dıştaki kuru yaprakları soy, üst yeşil kısmı kısalt.", 27)
 + card("🥛", "<b>Suya koy:</b> dibi birkaç cm suda, aydınlık ve ılık yerde. Suyu 1–2 günde bir değiştir.", 27)
 + card("⏳", "<b>Bekle:</b> kökler çoğu zaman 1–3 haftada çıkar. Birkaç cm olunca aktarmaya hazırdır.", 27)
 + card("🪴", "<b>Sistem:</b> DWC kova + hava taşı ya da damla + cocopeat/perlit. pH'ı 5,5–6,5 arasında tut.", 27), SMALL)

l5 = page("İPUCU &amp; HATALAR", "Dikkat et…",
   card("🌡️", "<b>Sıcak sever:</b> soğukta büyüme durur, dona dayanmaz. Kışın ılık oda ve ek LED ister.", 27)
 + card("🧤", "<b>Yaprak kenarı keskin:</b> eli kesebilir; hasatta ve bölmede eldiven giy.", 27)
 + card("🟤", "<b>Kayganlaşan dip çürümüştür:</b> suyu sık değiştir; sistemde durgun, havasız su bırakma.", 27)
 + card("🕷️", "<b>Kuru oda havası:</b> kırmızı örümceği çeker. Yaprak altlarına düzenli bak.", 27)
 + card("🔪", "<b>Hasat:</b> en kalın dış sapları dipten kes; ortadaki genç sürgünler büyümeye devam etsin.", 27), SMALL)

l6 = page("ÖZET", "Kısacası…",
   card("🌾", "Limon otu bir <b>çimdir.</b>", 33, "26px 36px")
 + card("🍋", "Limon kokusu <b>sitralden</b> gelir.", 33, "26px 36px")
 + card("🥛", "Market sapı <b>suda kök salar.</b>", 33, "26px 36px")
 + card("🌡️", "Kışın <span class='hl'>ılık ve aydınlık</span> yer ister.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sen hiç saptan bitki yetiştirdin mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: FOSFOR EKSİKLİĞİ ----------
p1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">BESİN</span>
<h1 style="margin-top:50px">Alt yapraklar<br>koyulaşıp<br>morarıyor mu?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Bitki de bodur kaldıysa<br>şüpheli: <span class="hl">fosfor</span>.</p>
<svg width="912" height="430" viewBox="0 0 912 430" style="position:absolute;bottom:110px;left:84px">
 {leaf(250, 410, 0, 2.5, "p")}
 <path d="M440 240 L560 240" stroke="#3C6E3A" stroke-width="8" stroke-linecap="round"/><path d="M540 218 L565 240 L540 262" stroke="#3C6E3A" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 {leaf(720, 410, 0, 2.5)}
</svg></div>"""

p2 = page("TANIYALIM", "Fosfor ne<br>işe yarar?", """<p>Fosfor (P), N-P-K'deki <b>P</b>'dir. Azot kadar çok gerekmez ama yerini hiçbir besin tutmaz.</p><div style="height:24px"></div>"""
 + card("⚡", "<b>Enerji:</b> bitkinin enerji taşıyıcısı ATP'nin yapısında bulunur.", 29)
 + card("🧬", "<b>Yapı taşı:</b> DNA, RNA ve hücre zarlarında yer alır.", 29)
 + card("🌱", "<b>Kök ve gelişim:</b> kök büyümesi, fide gelişimi, çiçek ve tohum için gerekir.", 29)
 + card("🚚", "<b>Hareketlidir:</b> eksik kalınca yaşlı yapraktan gence taşınır; belirti <span class='hl'>önce alt yapraklarda</span> çıkar.", 29), SMALL)

p3 = page("ŞEMA", "Alt yaprakta<br>üç belirti", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <line x1="310" y1="50" x2="310" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <line x1="602" y1="50" x2="602" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {plant(165, 490, "p", 0.9)}
 {plant(456, 490, "n", 0.9)}
 {plant(747, 490, "k", 0.9)}
 <g font-family="Poppins" text-anchor="middle">
  <g font-size="29" font-weight="800"><text x="165" y="548" fill="#2F5D2D">Fosfor</text><text x="456" y="548" fill="#7A6A52">Azot</text><text x="747" y="548" fill="#7A6A52">Potasyum</text></g>
  <g font-size="21" font-weight="600" fill="#7A6A52">
   <text x="165" y="584">koyu, mat yeşil;</text><text x="165" y="612">sap ve damar morumsu</text>
   <text x="456" y="584">damarlar dahil</text><text x="456" y="612">soluk sarı</text>
   <text x="747" y="584">kenardan sararıp</text><text x="747" y="612">kahverengi kuruma</text>
  </g>
 </g>
 <g font-family="Poppins" font-size="27" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">Soğuk ve kırmızı yapraklı çeşitler de mor renk verir.</text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Mor renk tek başına teşhis değildir.</tspan></text>
 </g>
</svg>""", SEMA)

p4 = page("NEDENLER", "Fosfor neden<br>yetmez?",
   card("🥶", "<b>Soğuk çözelti:</b> kökler fosforu yavaş alır. Kışın en sık sebep budur; çözeltide fosfor olsa bile.", 27)
 + card("📉", "<b>Seyreltik ya da eksik karışım:</b> EC düşük, A+B'nin bir parçası unutulmuş ya da doz atlanmış.", 27)
 + card("⬆️", "<b>pH yüksek:</b> fosfat kalsiyumla birleşip çökebilir; depoda beyaz tortu görülebilir.", 27)
 + card("⚗️", "<b>A ve B'yi derişik hâlde karıştırmak:</b> kalsiyum ve fosfat çöker, bitkiye geçmez.", 27)
 + card("🟤", "<b>Zayıf ya da çürük kök:</b> kök iyi çalışmazsa besin yeterince alınamaz.", 27), SMALL)

p5 = page("ÇÖZÜM", "Ne yapmalı?",
   card("📏", "<b>Önce ölç:</b> EC'yi, pH'ı (5,5–6,5) ve su sıcaklığını kontrol et.", 27)
 + card("🌡️", "<b>Çözeltiyi ılıt:</b> kışın akvaryum ısıtıcısıyla 18–22°C civarında tutmak alımı kolaylaştırır.", 27)
 + card("🔄", "<b>Tazele:</b> çözelti çok eskiyse depoyu boşaltıp etiketteki dozla yeniden hazırla.", 27)
 + card("⚖️", "<b>Abartma:</b> monopotasyum fosfat (MKP) fosfor taşır ama fazlası çinko ve demir alımını zorlaştırabilir.", 27)
 + card("👀", "<b>Takip et:</b> morarmış yapraklar genelde düzelmez; yeni yapraklar sağlıklı çıkıyorsa doğru yoldasın.", 27), SMALL)

p6 = page("ÖZET", "Kısacası…",
   card("🟣", "Alt yaprak koyu yeşil + mor → <b>P?</b>", 33, "26px 36px")
 + card("🥶", "Kışın önce <b>su sıcaklığına</b> bak.", 33, "26px 36px")
 + card("⬆️", "Yüksek pH'ta fosfat <b>çöker.</b>", 33, "26px 36px")
 + card("⚖️", "Fazlası da zarar: <span class='hl'>ölçerek ekle.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Senin bitkilerinde morarma oldu mu?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:90px">Limon otu<br>aslında<br>bir çimdir!</h1>
<p style="font-size:42px;margin-top:50px;line-height:1.45">Buğdaygiller ailesindendir; mısır ve buğdayla akrabadır. Limon kokusu <span class="hl">sitral</span> adlı bileşikten gelir.</p>
<svg width="912" height="460" viewBox="0 0 912 460" style="margin-top:10px">
 {lemongrass(456, 440, 1.0)}
</svg>
<div class="card" style="margin-top:20px;padding:36px 44px"><div class="ic">🥛</div><p style="font-size:40px"><b>Marketteki saptan nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([l1, l2, l3, l4, l5, l6], "gun57/limonotu")
    render_post([p1, p2, p3, p4, p5, p6], "gun57/fosfor")
    render_story(story, "gun57/hikaye")
