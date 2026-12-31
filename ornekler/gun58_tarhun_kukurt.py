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
def nleaf(x, y, ang, L=60, w=9, color="#6FA85A"):
    """Tarhunun dar, mızrak biçimli yaprağı."""
    return (f'<g transform="translate({x} {y}) rotate({ang})">'
            f'<path d="M0 0 C{w} {-L*0.3:.0f} {w} {-L*0.7:.0f} 0 {-L} C{-w} {-L*0.7:.0f} {-w} {-L*0.3:.0f} 0 0 Z" fill="{color}" stroke="#3C6E3A" stroke-width="1.5"/></g>')

def sprig(x, y, h=300, lean=0, color="#6FA85A", leafL=60, flowers=False):
    """Dik bir tarhun dalı: ince gövde, iki yana dar yapraklar."""
    o = f'<g transform="translate({x} {y}) rotate({lean})">'
    o += f'<path d="M0 0 L0 {-h}" stroke="#7A8F4E" stroke-width="5" stroke-linecap="round"/>'
    n = int(h / 34)
    for i in range(1, n + 1):
        yy = -i * 34
        L = leafL * (1 - i / (n + 4))
        o += nleaf(0, yy, 38 if i % 2 else -38, L, 8, color)
    o += nleaf(0, -h, 0, leafL * 0.45, 6, color)
    if flowers:
        for i in range(3):
            o += f'<circle cx="{(-1)**i*12}" cy="{-h + 20 + i*22}" r="7" fill="#D9C46A" stroke="#A99440" stroke-width="2"/>'
    return o + '</g>'

def tarragon(x, y, s=1.0, color="#6FA85A", tall=False, flowers=False):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    hs = (360, 420, 380, 330, 300) if tall else (290, 340, 310, 270, 240)
    leans = (-22, -8, 6, 18, 30)
    for h, ln in zip(hs, leans):
        o += sprig((ln) * 1.5, 0, h, ln, color, 60 if not tall else 52, flowers)
    return o + '</g>'

def cutting(x, y, s=1.0, roots=False):
    """Çelik: 10 cm uç, alt yaprakları temizlenmiş."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    if roots:
        o += '<g stroke="#EADFC2" stroke-width="4" fill="none" stroke-linecap="round"><path d="M0 0 q-18 30 -34 56"/><path d="M0 0 q4 36 -4 70"/><path d="M0 0 q18 28 32 52"/></g>'
    o += '<path d="M0 0 L0 -200" stroke="#7A8F4E" stroke-width="5" stroke-linecap="round"/>'
    for i in range(3, 6):
        o += nleaf(0, -i * 34, 38 if i % 2 else -38, 55, 8)
    o += nleaf(0, -200, 0, 28, 6)
    for i in (1, 2):
        o += f'<circle cx="0" cy="{-i*34}" r="4" fill="#5E7A3E"/>'
    return o + '</g>'

def netpot(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M-60 0 L60 0 L45 90 L-45 90 Z" fill="#6B6B6B" stroke="#4A4A4A" stroke-width="4"/>'
    for i in range(-2, 3):
        o += f'<path d="M{i*20} 12 L{i*16} 80" stroke="#8C8C8C" stroke-width="7"/>'
    for cx, cy in ((-30, 30), (0, 22), (28, 32), (-14, 56), (16, 58)):
        o += f'<circle cx="{cx}" cy="{cy}" r="13" fill="#C98A5A" stroke="#9A6440" stroke-width="2"/>'
    return o + '</g>'

def leaf(x, y, ang, s=1.0, base="#5E9E4E", vein="#3C6E3A", inter=None, w=3.5):
    """Basit yaprak; inter verilirse damar araları o renk, damarlar yeşil kalır."""
    fill = inter or base
    o = f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">'
    o += f'<path d="M0 0 C40 -20 70 -70 0 -150 C-70 -70 -40 -20 0 0 Z" fill="{fill}" stroke="{vein}" stroke-width="3"/>'
    vc = "#3C8A3A" if inter else vein
    vw = 5 if inter else w
    o += f'<path d="M0 0 L0 -140" stroke="{vc}" stroke-width="{vw}" stroke-linecap="round"/>'
    for i, yy in enumerate((-35, -65, -95, -120)):
        l = (32, 36, 28, 16)[i]
        o += f'<path d="M0 {yy} l-{l} -{l*0.7:.0f}" stroke="{vc}" stroke-width="{vw-1}" stroke-linecap="round"/><path d="M0 {yy} l{l} -{l*0.7:.0f}" stroke="{vc}" stroke-width="{vw-1}" stroke-linecap="round"/>'
    return o + '</g>'

def plant(x, y, mode, s=1.0):
    """mode: 's' üst/genç yapraklar tamamen soluk; 'n' alt/yaşlı yapraklar tamamen soluk; 'fe' genç yaprak damar arası sarı."""
    G, Y = "#5E9E4E", "#E6CF5A"
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M0 0 L0 -430" stroke="#5E8E46" stroke-width="12" stroke-linecap="round"/>'
    levels = [(-60, 1), (-60, -1), (-150, 1), (-150, -1), (-240, 1), (-240, -1), (-330, 1), (-330, -1)]
    for i, (yy, d) in enumerate(levels):
        ang = 62 * d if i < 6 else 35 * d
        sc = 1.0 if i < 6 else 0.8
        if mode == "n" and i < 2:
            o += leaf(0, yy, ang, sc, base=Y, vein="#B59A3C")
        elif mode == "n" and i < 4:
            o += leaf(0, yy, ang, sc, base="#B9C964", vein="#9AA85A")
        elif mode == "s" and i >= 6:
            o += leaf(0, yy, ang, sc, base="#E9DF8A", vein="#C9BA60")
        elif mode == "s" and i >= 4:
            o += leaf(0, yy, ang, sc, base="#BFCB6A", vein="#A3AE58")
        elif mode == "fe" and i >= 6:
            o += leaf(0, yy, ang, sc, inter="#F1E7A0")
        elif mode == "fe" and i >= 4:
            o += leaf(0, yy, ang, sc, inter="#EBDD7A")
        else:
            o += leaf(0, yy, ang, sc, base=G)
    if mode == "s":
        o += leaf(0, -425, 0, 0.55, base="#EEE6A6", vein="#C9BA60")
    elif mode == "fe":
        o += leaf(0, -425, 0, 0.55, inter="#F6F0C8")
    else:
        o += leaf(0, -425, 0, 0.55, base=G)
    return o + '</g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ TARHUN ----------
t1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ TARHUN</span>
<h1 style="margin-top:50px">Tohumundan<br>değil,<br>dalından</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Aromalı Fransız tarhunu<br>neredeyse hiç <span class="hl">tohum vermez.</span></p>
<svg width="912" height="430" viewBox="0 0 912 430" style="position:absolute;bottom:110px;left:84px">
 {tarragon(300, 420, 0.95)}
 <path d="M520 260 L610 260" stroke="#3C6E3A" stroke-width="8" stroke-linecap="round"/><path d="M590 240 L615 260 L590 280" stroke="#3C6E3A" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 {cutting(740, 380, 1.3, roots=True)}
</svg></div>"""

t2 = page("TANIYALIM", "Tarhun<br>nedir?", """<p><b><i>Artemisia dracunculus</i></b>, <b>papatyagiller</b> ailesinden çok yıllık bir baharat otudur. Pelin otu ile aynı cinstendir.</p><div style="height:26px"></div>"""
 + card("🐉", "<b>Adı:</b> Latince <i>dracunculus</i> \"küçük ejderha\" demektir. Fransızca <i>estragon</i> da buradan gelir.", 29)
 + card("🌿", "<b>Görünüşü:</b> ince dallar, dar ve uzun, parlak yeşil yapraklar.", 29)
 + card("👅", "<b>Tadı:</b> anason ve meyan kökünü andırır; bu aroma büyük ölçüde <span class='hl'>estragol</span> adlı bileşikten gelir.", 29)
 + card("🍳", "<b>Mutfakta:</b> tavuk, yumurta, salata sosu ve tarhunlu sirke. Klasik Fransız sosu béarnaise'in temel otudur.", 29), SMALL)

t3 = page("ŞEMA", "Hangi tarhun<br>sende?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <line x1="456" y1="50" x2="456" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {tarragon(238, 440, 0.95, "#4F9A48")}
 {tarragon(674, 440, 0.95, "#9DB97A", tall=True, flowers=True)}
 <g font-family="Poppins" text-anchor="middle">
  <g font-size="31" font-weight="800"><text x="238" y="500" fill="#2F5D2D">Fransız tarhunu</text><text x="674" y="500" fill="#7A6A52">Rus tarhunu</text></g>
  <g font-size="22" font-weight="600" fill="#7A6A52">
   <text x="238" y="540">koyu yeşil, parlak yaprak</text><text x="238" y="572">güçlü anason aroması</text><text x="238" y="604">çelik veya kök bölme</text>
   <text x="674" y="540">daha uzun, kaba bitki</text><text x="674" y="572">aroması çok daha zayıf</text><text x="674" y="604">tohumdan kolay yetişir</text>
  </g>
 </g>
 <g font-family="Poppins" font-size="27" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">Satılan "tarhun tohumu" çoğu zaman Rus tarhunudur.</text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Aroma için fide ya da çelik al; yaprağı tadıp dene.</tspan></text>
 </g>
</svg>""", SEMA)

t4 = page("ADIM ADIM", "Topraksız<br>yetiştirme",
   card("✂️", "<b>Çelik al:</b> sağlıklı bitkinin çiçeksiz, taze yeşil ucundan yaklaşık 10 cm kes.", 27)
 + card("🍃", "<b>Hazırla:</b> alt yarıdaki yaprakları temizle; çıplak boğumlar kök verecek yerlerdir.", 27)
 + card("💧", "<b>Köklendir:</b> nemli perlit ya da kaya yünü küpe dik; aydınlık ama doğrudan güneş almayan yerde tut. Kök çoğu zaman birkaç haftada gelir.", 27)
 + card("🪴", "<b>Sistem:</b> süzek ortam (perlit, hidroton) + damla ya da gel-git. Kök hep suda kalırsa çürüyebilir.", 27)
 + card("☀️", "<b>Işık:</b> bol ışık ister; içeride LED olmadan uzar, aroması zayıflar. pH 5,5–6,5.", 27), SMALL)

t5 = page("İPUCU &amp; HATALAR", "Dikkat et…",
   card("🌊", "<b>Sürekli ıslak kök:</b> en sık hata. DWC ve Kratky'de risk yüksektir; seçersen hava taşı ve serin su şart.", 27)
 + card("🍂", "<b>Kışın gerileme normal:</b> çok yıllıktır; soğukta toprak üstü kısmı zayıflayabilir, ilkbaharda dipten yeniden sürer.", 27)
 + card("✂️", "<b>Uçlardan hasat:</b> dal uçlarını kesmek bitkiyi dallandırır. Bir seferde bitkinin üçte birinden fazlasını alma.", 27)
 + card("🌼", "<b>Çiçek:</b> küçük sarımsı çiçekler açabilir; yaprak aroması için çiçek saplarını kes.", 27)
 + card("🔁", "<b>Yaşlanma:</b> birkaç yılda bir kök öbeğini bölerek ya da yeni çelikle bitkiyi gençleştir.", 27), SMALL)

t6 = page("ÖZET", "Kısacası…",
   card("🐉", "Adı <b>\"küçük ejderha\"</b> demek.", 33, "26px 36px")
 + card("🇫🇷", "Aromalı olan <b>Fransız tarhunu.</b>", 33, "26px 36px")
 + card("✂️", "Tohumla değil, <b>çelikle</b> çoğalır.", 33, "26px 36px")
 + card("🌊", "Kökü <span class='hl'>sürekli ıslak</span> kalmasın.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Tarhunu hangi yemekte kullanırsın?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: KÜKÜRT EKSİKLİĞİ ----------
k1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">BESİN</span>
<h1 style="margin-top:50px">Yeni yapraklar<br>baştan sona<br>soluk mu?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Damarlar da sararıyorsa<br>şüpheli: <span class="hl">kükürt</span>.</p>
<svg width="912" height="430" viewBox="0 0 912 430" style="position:absolute;bottom:110px;left:84px">
 {leaf(250, 410, 0, 2.5, base="#E9DF8A", vein="#C9BA60")}
 <path d="M440 240 L560 240" stroke="#3C6E3A" stroke-width="8" stroke-linecap="round"/><path d="M540 218 L565 240 L540 262" stroke="#3C6E3A" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 {leaf(720, 410, 0, 2.5)}
</svg></div>"""

k2 = page("TANIYALIM", "Kükürt ne<br>işe yarar?", """<p>Kükürt (S), N-P-K kadar bilinmez ama bitkinin ihtiyaç duyduğu ana besinlerdendir. Kökler onu <b>sülfat</b> olarak alır.</p><div style="height:24px"></div>"""
 + card("🧱", "<b>Protein:</b> sistein ve metiyonin gibi amino asitlerin yapısında bulunur.", 29)
 + card("🟢", "<b>Yeşil renk:</b> klorofil oluşumu için gereklidir; eksikliğinde yaprak solar.", 29)
 + card("🧄", "<b>Koku ve tat:</b> soğan, sarımsak ve lahanagillerin keskin aroması kükürtlü bileşiklerden gelir.", 29)
 + card("🐌", "<b>Az hareketlidir:</b> yaşlı yapraktan gence kolay taşınmaz; belirti <span class='hl'>önce genç yapraklarda</span> çıkar.", 29), SMALL)

k3 = page("ŞEMA", "Soluk yaprak:<br>hangisi?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <line x1="310" y1="50" x2="310" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <line x1="602" y1="50" x2="602" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {plant(165, 490, "s", 0.9)}
 {plant(456, 490, "n", 0.9)}
 {plant(747, 490, "fe", 0.9)}
 <g font-family="Poppins" text-anchor="middle">
  <g font-size="29" font-weight="800"><text x="165" y="548" fill="#2F5D2D">Kükürt</text><text x="456" y="548" fill="#7A6A52">Azot</text><text x="747" y="548" fill="#7A6A52">Demir</text></g>
  <g font-size="21" font-weight="600" fill="#7A6A52">
   <text x="165" y="584">üst yapraklar, damarlar</text><text x="165" y="612">dahil tümden soluk</text>
   <text x="456" y="584">alt yapraklar, damarlar</text><text x="456" y="612">dahil tümden soluk</text>
   <text x="747" y="584">üst yapraklar, damar</text><text x="747" y="612">arası sarı, damar yeşil</text>
  </g>
 </g>
 <g font-family="Poppins" font-size="27" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">Kükürt ve azot benzer görünür; fark yerdedir.</text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Önce hangi yapraklar soldu, ona bak.</tspan></text>
 </g>
</svg>""", SEMA)

k4 = page("NEDENLER", "Kükürt neden<br>yetmez?",
   card("🧪", "<b>Sülfatsız gübre karışımı:</b> yalnız nitratlı tuzlarla kendi karışımını yapanlarda görülür. Magnezyum sülfat ya da potasyum sülfat yoksa kükürt de yoktur.", 26)
 + card("💧", "<b>Çok saf su:</b> RO veya yağmur suyu neredeyse hiç sülfat taşımaz; her şey gübreden gelmelidir.", 26)
 + card("📉", "<b>Seyreltik çözelti:</b> EC düşük, A+B'nin bir parçası unutulmuş ya da hep düz su eklenmiş.", 26)
 + card("🥶", "<b>Soğuk, havasız kök:</b> kök iyi çalışmazsa besin alımı her açıdan yavaşlar.", 26)
 + card("✅", "<b>İyi haber:</b> hazır topraksız gübrelerin çoğu sülfat içerdiği için bu eksiklik seyrek görülür.", 26), SMALL)

k5 = page("ÇÖZÜM", "Ne yapmalı?",
   card("📏", "<b>Önce ölç:</b> EC'yi ve pH'ı (5,5–6,5) kontrol et; sorun çoğu zaman genel besin azlığıdır.", 27)
 + card("🏷️", "<b>Etikete bak:</b> gübrede S ya da SO₃ yazıyor mu? Kendi karışımında sülfatlı bir tuz var mı?", 27)
 + card("🧂", "<b>Sülfat kaynağı:</b> magnezyum sülfat (Epsom tuzu) ya da potasyum sülfat, etiketteki dozla.", 27)
 + card("⚗️", "<b>Kalsiyum nitratla</b> sülfatları derişik hâlde aynı kapta karıştırma; alçı gibi çöker.", 27)
 + card("👀", "<b>Takip et:</b> yeni çıkan yapraklar yeşil geliyorsa doğru yoldasın. Fazla sülfat EC'yi gereksiz yükseltir.", 27), SMALL)

k6 = page("ÖZET", "Kısacası…",
   card("🌱", "Genç yaprak tümden soluk → <b>S?</b>", 33, "26px 36px")
 + card("🍂", "Yaşlı yaprak tümden soluk → <b>N?</b>", 33, "26px 36px")
 + card("🧂", "Kükürt çözeltiye <b>sülfatla</b> gelir.", 33, "26px 36px")
 + card("⚖️", "Tahmin etme: <span class='hl'>ölç ve etikete bak.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Gübrenin etiketinde kükürt var mı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:90px">Tarhunun adı<br>"küçük<br>ejderha"dır!</h1>
<p style="font-size:42px;margin-top:50px;line-height:1.45">Bilimsel adı <i>Artemisia dracunculus</i>. Latince <span class="hl">dracunculus</span> "küçük ejderha" demektir.</p>
<svg width="912" height="460" viewBox="0 0 912 460" style="margin-top:10px">
 {tarragon(456, 440, 1.0)}
</svg>
<div class="card" style="margin-top:20px;padding:36px 44px"><div class="ic">✂️</div><p style="font-size:40px"><b>Neden tohumdan değil, dalından?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([t1, t2, t3, t4, t5, t6], "gun58/tarhun")
    render_post([k1, k2, k3, k4, k5, k6], "gun58/kukurt")
    render_story(story, "gun58/hikaye")
