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
def frond(x, y, ang, L=120):
    """Saç gibi ince rezene yaprağı: bir eksen + kısa ince çizgiler."""
    o = f'<g transform="translate({x} {y}) rotate({ang})" stroke="#6FA85E" stroke-width="3.5" stroke-linecap="round" fill="none">'
    o += f'<path d="M0 0 L0 -{L}"/>'
    for i in range(1, 7):
        yy = -L * i / 7
        l = 26 - i * 2
        o += f'<path d="M0 {yy:.0f} l-{l} -{l*0.8:.0f}"/><path d="M0 {yy:.0f} l{l} -{l*0.8:.0f}"/>'
    return o + '</g>'

def fennel(x, y, s=1.0, bolt=False):
    """Floransa rezenesi: yerden yukarıda şişkin baş, yukarı sap, saçak yaprak."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    # kökler
    o += '<g stroke="#E6D9B8" stroke-width="5" fill="none" stroke-linecap="round"><path d="M0 0 q-6 40 -4 80"/><path d="M-20 -2 q-25 30 -40 60"/><path d="M20 -2 q25 30 40 60"/></g>'
    if bolt:
        # uzamış, incelmiş baş + çiçek sapı
        o += '<path d="M-38 0 C-48 -60 -26 -130 -14 -170 L14 -170 C26 -130 48 -60 38 0 Z" fill="#EEF3DC" stroke="#7FA06A" stroke-width="5"/>'
        o += '<path d="M0 -170 L0 -380" stroke="#6FA85E" stroke-width="9" stroke-linecap="round"/>'
        for dx in (-60, -30, 0, 30, 60):
            o += f'<path d="M0 -380 L{dx} -420" stroke="#6FA85E" stroke-width="4"/><circle cx="{dx}" cy="-424" r="10" fill="#F2C94C" stroke="#B59A6E" stroke-width="3"/>'
        o += frond(-8, -210, -40, 90) + frond(8, -230, 40, 90)
    else:
        # şişkin baş (üst üste binen yaprak dipleri)
        o += '<path d="M-95 -10 C-115 -70 -80 -125 -30 -140 L30 -140 C80 -125 115 -70 95 -10 Q0 15 -95 -10 Z" fill="#F3F6E4" stroke="#7FA06A" stroke-width="5"/>'
        o += '<path d="M-55 -5 C-75 -60 -50 -115 -15 -140" stroke="#B7CC98" stroke-width="5" fill="none"/>'
        o += '<path d="M55 -5 C75 -60 50 -115 15 -140" stroke="#B7CC98" stroke-width="5" fill="none"/>'
        # saplar
        for dx, top in ((-28, -300), (0, -330), (28, -300)):
            o += f'<path d="M{dx*0.6:.0f} -138 L{dx*1.6:.0f} {top}" stroke="#8DBA6E" stroke-width="12" stroke-linecap="round"/>'
        for dx, top, a in ((-45, -300, -25), (0, -330, 0), (45, -300, 25)):
            o += frond(dx, top + 10, a, 110)
            o += frond(dx, top + 40, a - 35, 85) + frond(dx, top + 40, a + 35, 85)
    return o + '</g>'

def bulb_cut(x, y, s=1.0):
    """Başın enine kesiti: iç içe yaprak dipleri halkalar."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    for i, (rx, ry) in enumerate(((130, 100), (104, 80), (78, 60), (52, 40), (26, 20))):
        fill = "#F3F6E4" if i % 2 == 0 else "#FBFCF3"
        o += f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" fill="{fill}" stroke="#7FA06A" stroke-width="5"/>'
    return o + '</g>'

def tube(x1, y1, x2, y2, c="#8CC0B8"):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{c}" stroke-width="14" stroke-linecap="round"/>'

def filt(x, y, label, sub, fill="#FFFFFF", band="#B59A6E"):
    o = f'<g transform="translate({x} {y})">'
    o += f'<rect x="0" y="0" width="120" height="230" rx="22" fill="{fill}" stroke="#7A6A52" stroke-width="5"/>'
    o += f'<rect x="0" y="80" width="120" height="70" fill="{band}"/>'
    o += f'<text x="60" y="126" font-family="Poppins" font-size="27" font-weight="800" fill="#FFF9EE" text-anchor="middle">{label}</text>'
    o += f'<text x="60" y="-14" font-family="Poppins" font-size="24" font-weight="700" fill="#2F5D2D" text-anchor="middle">{sub}</text>'
    return o + '</g>'

def glass(x, y, s=1.0, fill="#BFDCE6", dots=0, label=""):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M0 0 L120 0 L106 170 L14 170 Z" fill="#FFFFFF" stroke="#7A6A52" stroke-width="5"/>'
    o += f'<path d="M7 40 L113 40 L105 166 L15 166 Z" fill="{fill}"/>'
    pts = [(30, 70), (75, 60), (50, 100), (90, 110), (35, 135), (70, 145), (95, 80), (55, 130), (25, 105), (85, 140)]
    for (dx, dy) in pts[:dots]:
        o += f'<circle cx="{dx}" cy="{dy}" r="7" fill="#B5543A" opacity=".75"/>'
    if label:
        o += f'<text x="60" y="215" font-family="Poppins" font-size="26" font-weight="700" fill="#2F5D2D" text-anchor="middle">{label}</text>'
    return o + '</g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ REZENE ----------
r1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ REZENE</span>
<h1 style="margin-top:50px">Bu beyaz baş<br>kök değil!</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Rezeneyi evde<br><span class="hl">topraksız</span> yetiştirmek mümkün.</p>
<svg width="912" height="560" viewBox="0 0 912 560" style="position:absolute;bottom:130px;left:84px">
 {fennel(330, 470, 1.15)}
 <path d="M520 400 L640 400" stroke="#3C6E3A" stroke-width="8" stroke-linecap="round"/><path d="M620 378 L645 400 L620 422" stroke="#3C6E3A" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 {bulb_cut(770, 370, 0.85)}
 <g font-family="Poppins" font-size="26" font-weight="700" fill="#7A6A52" text-anchor="middle"><text x="770" y="480">üst üste</text><text x="770" y="512">yaprak dipleri</text></g>
</svg></div>"""

r2 = page("TANIYALIM", "Rezene<br>nedir?", """<p><b><i>Foeniculum vulgare</i></b>, <b>maydanozgiller</b> ailesindendir; dereotu, havuç ve kerevizle akrabadır.</p><div style="height:30px"></div>"""
 + card("🧅", "<b>Baş kök değildir:</b> toprağın üstünde, <span class='hl'>şişkinleşen yaprak diplerinin</span> üst üste binmesiyle oluşur.", 30)
 + card("🔍", "<b>İki tip var:</b> baş bağlayan <b>Floransa rezenesi</b> ve yaprağı/tohumu için yetiştirilen, baş bağlamayan rezene.", 30)
 + card("🌿", "<b>Hepsi yenir:</b> baş, sap ve saç gibi ince yapraklar. Anason benzeri kokusu <b>anetol</b>den gelir.", 30)
 + card("🌤️", "<b>Ilıman havayı sever:</b> sıcakta ve uzun günde çiçeğe kalkmaya yatkındır.", 30))

r3 = page("ŞEMA", "Başı mı,<br>çiçeği mi?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M456 50 L456 610" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {fennel(238, 470, 0.95)}
 {fennel(674, 470, 0.95, bolt=True)}
 <g font-family="Poppins" text-anchor="middle"><g font-size="30" font-weight="800"><text x="238" y="575" fill="#2F5D2D">Hasada hazır</text><text x="674" y="575" fill="#B5543A">Çiçeğe kalktı</text></g>
  <g font-size="23" font-weight="600" fill="#7A6A52"><text x="238" y="612">baş geniş, sıkı, beyaz</text><text x="674" y="612">baş uzar, incelir, sertleşir</text></g></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Baş uzamaya ve ortasından sap çıkarmaya başladıysa</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">beklemeden hasat et; lezzeti hızla düşer.</tspan></text>
 </g>
</svg>""", SEMA)

r4 = page("ADIM ADIM", "Topraksız<br>yetiştirme",
   card("🌱", "<b>Doğrudan küpe ek:</b> kazık köklüdür, taşınmayı sevmez. Kaya yünü küpe 2-3 tohum, sonra en güçlüsünü bırak.")
 + card("⏳", "<b>Sabırlı ol:</b> çimlenme çoğu zaman <b>1-2 hafta</b> sürer. Küpü kurutma.")
 + card("🪴", "<b>Sistem:</b> hava taşlı DWC, NFT ya da damla + perlit/cocopeat. Fideyi küpüyle birlikte erken aktar.")
 + card("💡", "<b>Bol ışık ve geniş yer:</b> kışın içeride LED şart. Baş genişler; sık dikme.")
 + card("🔪", "<b>Hasat:</b> baş yumruk büyüklüğüne gelince köke yakın kes. Saç yaprakları dereotu gibi kullan."), SMALL)

r5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("🌡️", "<b>Sıcak ve uzun gün</b> çiçeğe kalkmayı hızlandırır. Serin bir köşe ve <b>geç tohuma kalkan çeşit</b> seç.")
 + card("😣", "<b>Stres de tetikler:</b> susuz kalma ya da kök zedelenmesi bitkiyi erken çiçeğe itebilir.")
 + card("💧", "<b>Baş suya değmesin:</b> yalnızca kökler çözeltide olsun; ıslak kalan baş çürüyebilir.")
 + card("🐛", "<b>Yaprak biti</b> ince yapraklarda saklanır; sık kontrol et, yapışkan tuzak as.")
 + card("🤍", "<b>Baş biraz yeşillenirse</b> sorun değil; toprakta beyaz kalsın diye dibine toprak çekilir, topraksızda gerekmez."), SMALL)

r6 = page("ÖZET", "Kısacası…",
   card("🧅", "Baş <b>kök değil,</b> yaprak dibi.", 33, "26px 36px")
 + card("🌱", "Küpe <b>doğrudan</b> ek.", 33, "26px 36px")
 + card("🌤️", "Serin + <b>bol ışık.</b>", 33, "26px 36px")
 + card("🔪", "Baş uzamadan <span class='hl'>hasat et.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Rezeneyi en çok nasıl seversin?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: TERS OZMOZ (RO) SUYU ----------
o1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">SU</span>
<h1 style="margin-top:50px">Ters ozmoz<br>suyu şart mı?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Herkese değil. Önce<br><span class="hl">kendi suyunu</span> ölç.</p>
<svg width="912" height="440" viewBox="0 0 912 440" style="position:absolute;bottom:110px;left:84px">
 {glass(120, 150, 1.25, "#BFDCE6", 10)}
 <path d="M340 300 L520 300" stroke="#3C6E3A" stroke-width="10" stroke-linecap="round"/><path d="M500 275 L530 300 L500 325" stroke="#3C6E3A" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 {glass(610, 150, 1.25, "#DCEFF4", 0)}
 <g font-family="Poppins" font-size="26" font-weight="700" fill="#7A6A52" text-anchor="middle"><text x="195" y="430">musluk suyu</text><text x="685" y="430">RO suyu</text></g>
</svg></div>"""

o2 = page("TANIYALIM", "RO suyu<br>nedir?", """<p><b>Ters ozmoz (RO)</b>, suyu basınçla çok ince gözenekli bir <b>zardan (membran)</b> geçirip çözünmüş tuzların büyük kısmını ayıran arıtmadır.</p><div style="height:30px"></div>"""
 + card("⚡", "<b>EC sıfıra yakın çıkar:</b> gübreyi temiz bir sayfaya eklemiş olursun.", 30)
 + card("🧂", "<b>Ayırdıkları:</b> kalsiyum, magnezyum, sodyum, klorür, bikarbonat gibi suda çözünmüş maddeler.", 30)
 + card("🚰", "<b>Atık su çıkar:</b> arıtılan suyun bir kısmı tuzlarla birlikte gidere akar; oran cihaza göre değişir.", 30)
 + card("🧪", "<b>Tamponu yoktur:</b> alkalinite neredeyse sıfır olduğu için pH kolay oynar.", 30))

o3 = page("ŞEMA", "Su nereden<br>geçiyor?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 {tube(80, 160, 130, 160)}{tube(250, 160, 300, 160)}{tube(420, 160, 470, 160)}
 <text x="34" y="180" font-family="Poppins" font-size="50">🚰</text>
 {filt(130, 80, "TORTU", "1. Tortu")}
 {filt(300, 80, "KARBON", "2. Karbon", "#FFFFFF", "#4A4A4A")}
 <g transform="translate(470 80)">
  <rect x="0" y="0" width="200" height="230" rx="22" fill="#FFFFFF" stroke="#7A6A52" stroke-width="5"/>
  <rect x="0" y="80" width="200" height="70" fill="#3C6E3A"/>
  <text x="100" y="126" font-family="Poppins" font-size="27" font-weight="800" fill="#FFF9EE" text-anchor="middle">MEMBRAN</text>
  <text x="100" y="-14" font-family="Poppins" font-size="24" font-weight="700" fill="#2F5D2D" text-anchor="middle">3. Ters ozmoz</text>
 </g>
 {tube(670, 140, 735, 140, "#8CC0B8")}{tube(735, 140, 735, 380, "#8CC0B8")}
 {tube(570, 310, 570, 425, "#C9B48F")}
 {glass(690, 380, 0.75, "#DCEFF4", 0)}
 {glass(520, 420, 0.75, "#E9DFC8", 6)}
 <g font-family="Poppins" text-anchor="middle"><g font-size="26" font-weight="800"><text x="735" y="555" fill="#2F5D2D">Temiz su</text><text x="565" y="580" fill="#B5543A">Atık su</text></g>
  <g font-size="21" font-weight="600" fill="#7A6A52"><text x="735" y="590">depoya</text><text x="565" y="612">gidere</text></g></g>
 <g font-family="Poppins" font-size="21" font-weight="600" fill="#7A6A52" text-anchor="middle"><text x="190" y="350">kum, pas,</text><text x="190" y="378">tortu</text><text x="360" y="350">klor ve</text><text x="360" y="378">koku</text></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Karbon filtre, klorun membrana zarar</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">vermesini önler. Ön filtreleri zamanında değiştir.</tspan></text>
 </g>
</svg>""", SEMA)

o4 = page("ADIM ADIM", "Gerekli mi,<br>nasıl bakılır?",
   card("📏", "<b>Önce musluk suyunun EC'sini ölç:</b> düşükse ve analiz temizse çoğu zaman RO'ya gerek yoktur.")
 + card("🧂", "<b>RO işe yarar:</b> su sert, EC yüksek ya da sodyum/klorür/bor fazlaysa.")
 + card("🥛", "<b>Kalsiyum ve magnezyum:</b> RO bunları da alır. Gübre etiketinde <b>“yumuşak su/RO”</b> önerisine bak; gerekirse Ca-Mg takviyesi kullan.")
 + card("🔀", "<b>Karıştırabilirsin:</b> RO ile musluk suyunu karıştırıp başlangıç EC'sini istediğin düzeye çekebilirsin.")
 + card("🧪", "<b>pH'a dikkat:</b> tamponsuz suda birkaç damla asit bile pH'ı çok oynatır; azar azar ekle, bekle, ölç."), SMALL)

o5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("💦", "<b>Atık suyu boşa akıtma:</b> temizlik ya da yer yıkama için kullanabilirsin; tuzu yüksek olduğu için bitkiye verme.")
 + card("🪨", "<b>Mineral ekleyen filtre:</b> içme suyu cihazlarındaki bu son kademe EC'yi yükseltir; ölçmeden kullanma.")
 + card("🗓️", "<b>Ön filtreler tıkanır:</b> su yavaşladıysa ve EC yükseldiyse filtre ya da membran değişim zamanı gelmiştir.")
 + card("🌧️", "<b>Alternatif:</b> yağmur suyu da çoğu zaman çok düşük EC'lidir; temiz toplanırsa işe yarar.")
 + card("🚫", "<b>Saf RO suyunu</b> gübresiz kullanma; içinde bitkinin ihtiyacı olan hiçbir besin kalmaz."), SMALL)

o6 = page("ÖZET", "Kısacası…",
   card("📏", "Önce <b>suyunu ölç.</b>", 33, "26px 36px")
 + card("🧂", "Sert, tuzlu suya <b>RO</b>.", 33, "26px 36px")
 + card("🥛", "RO'da <span class='hl'>Ca + Mg eksik.</span>", 33, "26px 36px")
 + card("🧪", "pH'ı <b>azar azar</b> ayarla.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sen musluk suyu mu, RO mu kullanıyorsun?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:92px">Rezenenin<br>başı kök<br>değil!</h1>
<p style="font-size:44px;margin-top:50px;line-height:1.45">O beyaz baş, toprağın üstünde <span class="hl">üst üste binen yaprak diplerinden</span> oluşur.</p>
<svg width="912" height="560" viewBox="0 0 912 560" style="margin-top:10px">
 {fennel(300, 450, 1.15)}
 {bulb_cut(720, 380, 0.85)}
 <g font-family="Poppins" font-size="28" font-weight="700" fill="#7A6A52" text-anchor="middle"><text x="720" y="500">kesince halka halka</text></g>
</svg>
<div class="card" style="margin-top:20px;padding:36px 44px"><div class="ic">🌿</div><p style="font-size:40px"><b>Topraksızda nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([r1, r2, r3, r4, r5, r6], "gun52/rezene")
    render_post([o1, o2, o3, o4, o5, o6], "gun52/ozmoz")
    render_story(story, "gun52/hikaye")
