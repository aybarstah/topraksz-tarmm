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
def oval(x, y, ang, L=34, w=15, color="#8FAE7E"):
    """Mercanköşkün küçük, oval, gri-yeşil yaprağı."""
    return (f'<g transform="translate({x} {y}) rotate({ang})">'
            f'<ellipse cx="0" cy="{-L/2:.0f}" rx="{w}" ry="{L/2:.0f}" fill="{color}" stroke="#5E7A52" stroke-width="1.6"/></g>')

def knot(x, y, s=1.0):
    """Çiçek 'düğümü': üst üste binmiş yeşilimsi pullar, aralarda küçük beyaz çiçek."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    for i, (dx, dy) in enumerate(((0, 0), (-7, -9), (7, -9), (0, -18), (-5, -26), (5, -26))):
        o += f'<circle cx="{dx}" cy="{dy}" r="8" fill="#B9C99A" stroke="#7E9460" stroke-width="1.5"/>'
    o += '<circle cx="-9" cy="-4" r="3.5" fill="#FFFFFF"/><circle cx="9" cy="-16" r="3.5" fill="#F5E6EE"/><circle cx="0" cy="-32" r="3.5" fill="#FFFFFF"/>'
    return o + '</g>'

def sprig(x, y, h=260, lean=0, knots=False):
    o = f'<g transform="translate({x} {y}) rotate({lean})">'
    o += f'<path d="M0 0 L0 {-h}" stroke="#8A7A5A" stroke-width="4" stroke-linecap="round"/>'
    n = int(h / 30)
    for i in range(1, n + 1):
        yy = -i * 30
        L = 38 * (1 - i / (n + 5))
        o += oval(0, yy, 55, L, L * 0.42) + oval(0, yy, -55, L, L * 0.42)
    if knots:
        o += knot(0, -h - 4, 1.0) + knot(-16, -h + 26, 0.75) + knot(16, -h + 26, 0.75)
    else:
        o += oval(0, -h, 0, 18, 7)
    return o + '</g>'

def marjoram(x, y, s=1.0, knots=False):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    for h, ln in zip((240, 300, 330, 290, 230), (-28, -12, 0, 12, 28)):
        o += sprig(ln * 1.6, 0, h, ln, knots)
    return o + '</g>'

def netpot(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M-60 0 L60 0 L45 90 L-45 90 Z" fill="#6B6B6B" stroke="#4A4A4A" stroke-width="4"/>'
    for i in range(-2, 3):
        o += f'<path d="M{i*20} 12 L{i*16} 80" stroke="#8C8C8C" stroke-width="7"/>'
    for cx, cy in ((-30, 30), (0, 22), (28, 32), (-14, 56), (16, 58)):
        o += f'<circle cx="{cx}" cy="{cy}" r="13" fill="#C98A5A" stroke="#9A6440" stroke-width="2"/>'
    return o + '</g>'

def leaf(x, y, ang, s=1.0, base="#5E9E4E", vein="#3C6E3A", inter=None, edge=None, curl=False, w=3.5):
    """Basit yaprak. inter: damar arası rengi; edge: kenar yanığı rengi; curl: kalın, kıvrık, şekilsiz yaprak (bor)."""
    fill = inter or base
    o = f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">'
    if curl:
        o += f'<path d="M0 0 C55 -10 60 -60 20 -80 C45 -100 10 -125 -8 -110 C-40 -120 -60 -70 -30 -55 C-55 -35 -35 -5 0 0 Z" fill="{fill}" stroke="{vein}" stroke-width="5"/>'
        o += f'<path d="M0 0 C6 -30 -6 -60 4 -100" stroke="{vein}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        return o + '</g>'
    o += f'<path d="M0 0 C40 -20 70 -70 0 -150 C-70 -70 -40 -20 0 0 Z" fill="{fill}" stroke="{edge or vein}" stroke-width="{11 if edge else 3}"/>'
    vc = "#3C8A3A" if inter else vein
    vw = 5 if inter else w
    o += f'<path d="M0 0 L0 -140" stroke="{vc}" stroke-width="{vw}" stroke-linecap="round"/>'
    for i, yy in enumerate((-35, -65, -95, -120)):
        l = (32, 36, 28, 16)[i]
        o += f'<path d="M0 {yy} l-{l} -{l*0.7:.0f}" stroke="{vc}" stroke-width="{vw-1}" stroke-linecap="round"/><path d="M0 {yy} l{l} -{l*0.7:.0f}" stroke="{vc}" stroke-width="{vw-1}" stroke-linecap="round"/>'
    return o + '</g>'

def plant(x, y, mode, s=1.0):
    """mode: 'b' bor – genç yapraklar kıvrık/şekilsiz, uç ölü; 'ca' kalsiyum – genç yaprak kenarı kahverengi; 'fe' demir – genç yaprak damar arası sarı."""
    G = "#5E9E4E"
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M0 0 L0 -430" stroke="#5E8E46" stroke-width="12" stroke-linecap="round"/>'
    levels = [(-60, 1), (-60, -1), (-150, 1), (-150, -1), (-240, 1), (-240, -1), (-330, 1), (-330, -1)]
    for i, (yy, d) in enumerate(levels):
        ang = 62 * d if i < 6 else 35 * d
        sc = 1.0 if i < 6 else 0.8
        if mode == "b" and i >= 6:
            o += leaf(0, yy, ang, sc, base="#4E8A40", vein="#2F5D2D", curl=True)
        elif mode == "ca" and i >= 6:
            o += leaf(0, yy, ang, sc, base=G, edge="#8A5A32")
        elif mode == "fe" and i >= 6:
            o += leaf(0, yy, ang, sc, inter="#F1E7A0")
        elif mode == "fe" and i >= 4:
            o += leaf(0, yy, ang, sc, inter="#EBDD7A")
        else:
            o += leaf(0, yy, ang, sc, base=G)
    if mode == "b":
        o += '<circle cx="0" cy="-436" r="13" fill="#6B4A2E" stroke="#4A321E" stroke-width="3"/>'
    elif mode == "ca":
        o += leaf(0, -425, 0, 0.55, base=G, edge="#8A5A32")
    else:
        o += leaf(0, -425, 0, 0.55, inter="#F6F0C8")
    return o + '</g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ MERCANKÖŞK ----------
m1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ MERCANKÖŞK</span>
<h1 style="margin-top:50px">Oreganonun<br>tatlı<br>kuzeni</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Oreganoyla aynı cinsten,<br>ama aroması <span class="hl">daha yumuşak.</span></p>
<svg width="912" height="430" viewBox="0 0 912 430" style="position:absolute;bottom:110px;left:84px">
 {marjoram(456, 330, 1.0, knots=True)}
 {netpot(456, 330, 1.1)}
</svg></div>"""

m2 = page("TANIYALIM", "Mercanköşk<br>nedir?", """<p><b><i>Origanum majorana</i></b>, <b>ballıbabagiller</b> ailesinden Doğu Akdeniz kökenli bir baharat otudur. Nane ve fesleğenle aynı ailedendir.</p><div style="height:26px"></div>"""
 + card("🌿", "<b>Akrabaları:</b> oregano (<i>Origanum vulgare</i>) ve İzmir kekiği (<i>Origanum onites</i>) ile aynı cinstendir.", 28)
 + card("🍃", "<b>Görünüşü:</b> küçük, oval, gri-yeşil ve yumuşak yapraklar; çiçekleri küçük \"düğümler\" içinden açar.", 28)
 + card("👃", "<b>Aroması:</b> oreganodan daha tatlı ve hafif. Pişen yemeğe sona doğru eklenir.", 28)
 + card("🍲", "<b>Mutfakta:</b> çorba, et, köfte, sosis ve domates sosu; taze ya da kurutulmuş.", 28), SMALL)

m3 = page("ŞEMA", "Mercanköşk mü,<br>oregano mu?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <line x1="456" y1="50" x2="456" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <g transform="translate(238 250) scale(3.2)">{oval(0, 40, 0, 50, 22, "#9DB58C")}</g>
 <g transform="translate(674 250) scale(3.2)">{oval(0, 40, 0, 50, 17, "#4F8A44")}</g>
 <g font-family="Poppins" text-anchor="middle">
  <g font-size="31" font-weight="800"><text x="238" y="420" fill="#2F5D2D">Mercanköşk</text><text x="674" y="420" fill="#7A6A52">Oregano</text></g>
  <g font-size="22" font-weight="600" fill="#7A6A52">
   <text x="238" y="462">gri-yeşil, yumuşak, tüylü</text><text x="238" y="494">tatlı ve hafif aroma</text><text x="238" y="526">dona dayanıksız</text><text x="238" y="558">soğukta tek yıllık gibi</text>
   <text x="674" y="462">daha koyu yeşil yaprak</text><text x="674" y="494">keskin, daha acımsı tat</text><text x="674" y="526">soğuğa daha dayanıklı</text><text x="674" y="558">çok yıllık</text>
  </g>
 </g>
 <g font-family="Poppins" font-size="27" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">İkisi de <tspan font-style="italic">Origanum</tspan> cinsindendir; karıştırılması normal.</text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Emin değilsen yaprağı ezip kokla.</tspan></text>
 </g>
</svg>""", SEMA)

m4 = page("ADIM ADIM", "Topraksız<br>yetiştirme",
   card("🌱", "<b>Tohum:</b> çok küçüktür. Nemli kaya yünü küpe birkaç tane koy, üstünü örtme ya da çok ince ört.", 27)
 + card("🌡️", "<b>Çimlenme:</b> ılık ortamda (yaklaşık 20–25 °C) genelde 1–2 haftada çimlenir. Sabırlı ol.", 27)
 + card("✂️", "<b>Çelik de olur:</b> çiçeksiz taze uçtan kesilen dallar nemli perlitte köklenebilir.", 27)
 + card("🪴", "<b>Sistem:</b> süzek ortam (perlit, hidroton) + damla, gel-git ya da NFT. Kökü sürekli ıslak kalmasın.", 27)
 + card("☀️", "<b>Işık:</b> bol ışık sever; içeride günde 12–14 saat LED iyi gelir. pH 5,5–6,5.", 27), SMALL)

m5 = page("İPUCU &amp; HATALAR", "Dikkat et…",
   card("🥶", "<b>Soğuk:</b> dona dayanıksızdır. Kışın balkonda değil, ılık ve aydınlık içeride tut.", 27)
 + card("🌊", "<b>Fazla su:</b> en sık hata. Durgun, ılık suda kök çürüyebilir; hava akışı ve süzek ortam şart.", 27)
 + card("✂️", "<b>Hasat:</b> dalı bir yaprak çiftinin hemen üstünden kes; dallanır. Bir seferde üçte birden fazlasını alma.", 27)
 + card("🌼", "<b>Çiçek düğümleri:</b> en yoğun aroma çiçek açmadan hemen önce. Yaprak için düğümleri erken kes.", 27)
 + card("🕷️", "<b>Zararlı:</b> kuru iç mekân havasında kırmızı örümcek, yaprak biti. Yaprak altlarına bak.", 27), SMALL)

m6 = page("ÖZET", "Kısacası…",
   card("🌿", "<b>Oregano ve İzmir kekiğinin</b> kuzeni.", 31, "26px 36px")
 + card("🍯", "Aroması <b>tatlı ve hafif.</b>", 33, "26px 36px")
 + card("🥶", "Soğuğu <b>sevmez</b>, ışığı sever.", 33, "26px 36px")
 + card("🌊", "Kökü <span class='hl'>sürekli ıslak</span> kalmasın.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Mercanköşkü hiç denedin mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: BOR EKSİKLİĞİ ----------
b1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">BESİN</span>
<h1 style="margin-top:50px">Uçtaki yeni<br>yapraklar<br>kıvrık mı?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Kalın, gevrek ve şekilsizse<br>şüpheli: <span class="hl">bor</span>.</p>
<svg width="912" height="430" viewBox="0 0 912 430" style="position:absolute;bottom:110px;left:84px">
 {leaf(250, 400, 0, 2.6, base="#4E8A40", vein="#2F5D2D", curl=True)}
 <path d="M440 240 L560 240" stroke="#3C6E3A" stroke-width="8" stroke-linecap="round"/><path d="M540 218 L565 240 L540 262" stroke="#3C6E3A" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 {leaf(720, 410, 0, 2.5)}
</svg></div>"""

b2 = page("TANIYALIM", "Bor ne<br>işe yarar?", """<p>Bor (B) bir <b>mikro besindir</b>: çok az gerekir ama yokluğu büyümeyi durdurabilir. Kökler onu çoğunlukla <b>borik asit</b> olarak alır.</p><div style="height:24px"></div>"""
 + card("🧱", "<b>Hücre duvarı:</b> duvarın sağlam ve esnek kurulmasında rol oynar.", 28)
 + card("🌱", "<b>Büyüme noktaları:</b> kök ve sürgün uçlarındaki yeni dokunun gelişimi için gereklidir.", 28)
 + card("🌸", "<b>Çiçek ve meyve:</b> polen tüpü gelişimini etkiler; eksikliğinde meyve tutumu azalabilir.", 28)
 + card("🐌", "<b>Az hareketlidir:</b> yaşlı yapraktan gence kolay taşınmaz; belirti <span class='hl'>önce uçlarda ve genç dokuda</span> çıkar.", 28), SMALL)

b3 = page("ŞEMA", "Genç yaprakta<br>sorun: hangisi?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <line x1="310" y1="50" x2="310" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <line x1="602" y1="50" x2="602" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {plant(165, 490, "b", 0.9)}
 {plant(456, 490, "ca", 0.9)}
 {plant(747, 490, "fe", 0.9)}
 <g font-family="Poppins" text-anchor="middle">
  <g font-size="29" font-weight="800"><text x="165" y="548" fill="#2F5D2D">Bor</text><text x="456" y="548" fill="#7A6A52">Kalsiyum</text><text x="747" y="548" fill="#7A6A52">Demir</text></g>
  <g font-size="21" font-weight="600" fill="#7A6A52">
   <text x="165" y="584">kalın, kıvrık, gevrek</text><text x="165" y="612">yaprak; uç ölebilir</text>
   <text x="456" y="584">genç yaprak kenarı</text><text x="456" y="612">kahverengi yanık</text>
   <text x="747" y="584">genç yaprak damar</text><text x="747" y="612">arası sarı, damar yeşil</text>
  </g>
 </g>
 <g font-family="Poppins" font-size="27" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">Üçü de önce genç yapraklarda görünür.</text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Fark, yaprağın şeklinde ve renginde.</tspan></text>
 </g>
</svg>""", SEMA)

b4 = page("BELİRTİ &amp; NEDEN", "Nerede görülür,<br>neden olur?",
   card("🥦", "<b>Ürüne göre:</b> brokoli ve karnabaharda içi boş gövde, kerevizde sap çatlağı, pancarda içte kararma olabilir.", 25)
 + card("🧪", "<b>Eksik gübre:</b> yalnız makro tuzlarla (N-P-K, Ca, Mg) yapılan kendi karışımında mikro elementler unutulur.", 25)
 + card("💧", "<b>Çok saf su:</b> RO ya da yağmur suyu bor taşımaz; her şey gübreden gelmelidir.", 25)
 + card("📈", "<b>Yüksek pH:</b> pH yükseldikçe bor alımı zorlaşır.", 25)
 + card("🌫️", "<b>Düşük terleme:</b> bor suyla taşınır. Çok nemli, durgun havada uçlara yetmeyebilir.", 25), SMALL)

b5 = page("ÇÖZÜM", "Ne yapmalı?",
   card("📏", "<b>Önce ölç:</b> EC'yi ve pH'ı (5,5–6,5) kontrol et; uç sorunlarında hava akışına da bak.", 27)
 + card("🏷️", "<b>Etikete bak:</b> gübrede B (bor) yazıyor mu? Mikro elementli tam gübre kullan.", 27)
 + card("⚠️", "<b>Göz kararı bor ekleme:</b> eksiklik ile zehirlilik arası dardır. Fazlası önce yaşlı yaprakların uç ve kenarlarını sarartıp kurutur.", 27)
 + card("🚰", "<b>Suyunu tanı:</b> bazı kuyu ve şebeke sularında bor olabilir. Emin değilsen su analizi yaptır.", 27)
 + card("👀", "<b>Takip et:</b> bozulan yaprak düzelmez; yeni çıkan uçlar düzgün geliyorsa doğru yoldasın.", 27), SMALL)

b6 = page("ÖZET", "Kısacası…",
   card("🌱", "Genç yaprak kıvrık, gevrek → <b>B?</b>", 33, "26px 36px")
 + card("🤏", "Bor <b>çok az</b> ama mutlaka gerekir.", 33, "26px 36px")
 + card("⚖️", "Az da zararlı, <b>fazla da.</b>", 33, "26px 36px")
 + card("🏷️", "Tahmin etme: <span class='hl'>ölç ve etikete bak.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Gübrende mikro elementler yazıyor mu?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:90px">Mercanköşk,<br>oreganonun<br>kuzenidir!</h1>
<p style="font-size:42px;margin-top:50px;line-height:1.45">Oregano ve İzmir kekiğiyle aynı cinsten: <span class="hl"><i>Origanum</i></span>. Ama mercanköşkün aroması daha tatlı ve hafiftir.</p>
<svg width="912" height="480" viewBox="0 0 912 420" style="margin-top:10px">
 {marjoram(456, 400, 1.05, knots=True)}
</svg>
<div class="card" style="margin-top:20px;padding:36px 44px"><div class="ic">🌿</div><p style="font-size:40px"><b>Topraksız nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([m1, m2, m3, m4, m5, m6], "gun59/mercankosk")
    render_post([b1, b2, b3, b4, b5, b6], "gun59/bor")
    render_story(story, "gun59/hikaye")
