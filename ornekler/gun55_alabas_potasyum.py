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
def oval_leaf(ang, length, color="#6FA85A", vein="#3C6E3A"):
    L = length
    o = f'<g transform="rotate({ang})">'
    o += f'<path d="M0 0 L0 {-L*0.45:.0f}" stroke="{vein}" stroke-width="7" stroke-linecap="round"/>'
    o += f'<path d="M0 {-L*0.4:.0f} C{L*0.32:.0f} {-L*0.5:.0f} {L*0.3:.0f} {-L*0.95:.0f} 0 {-L:.0f} C{-L*0.3:.0f} {-L*0.95:.0f} {-L*0.32:.0f} {-L*0.5:.0f} 0 {-L*0.4:.0f} Z" fill="{color}" stroke="{vein}" stroke-width="3"/>'
    o += f'<path d="M0 {-L*0.42:.0f} L0 {-L*0.95:.0f}" stroke="#DCEBC8" stroke-width="4" stroke-linecap="round"/>'
    return o + '</g>'

def kohlrabi(x, y, s=1.0, purple=False, cut=False, root=True):
    body = "#7B4B8C" if purple else "#B5D98A"
    edge = "#53305F" if purple else "#6E9A4A"
    stalk = "#8E5AA0" if purple else "#7FAE5A"
    o = f'<g transform="translate({x} {y}) scale({s})">'
    if root:
        o += '<path d="M0 70 L0 150" stroke="#B08850" stroke-width="10" stroke-linecap="round"/>'
        o += '<g stroke="#D9C9A3" stroke-width="4" fill="none" stroke-linecap="round"><path d="M0 120 q-40 10 -60 50"/><path d="M0 130 q40 10 58 48"/><path d="M0 150 q-10 30 -4 60"/></g>'
    # yaprak sapları (yumrunun üstünden ve yanlarından çıkar)
    for sx, sy, ang, L in ((-60, -40, -55, 210), (-28, -70, -25, 240), (0, -82, 0, 250), (28, -70, 25, 240), (60, -40, 55, 210)):
        o += f'<g transform="translate({sx} {sy})">' + f'<path d="M0 0 L0 -1" stroke="{stalk}"/>' + oval_leaf(ang, L, "#6FA85A") + '</g>'
        o += f'<path d="M{sx} {sy} l0 0" stroke="{stalk}" stroke-width="8"/>'
    if cut:
        o += f'<path d="M-95 0 A95 85 0 0 1 95 0 Z" fill="{body}" stroke="{edge}" stroke-width="5"/>'
        o += '<path d="M-95 0 A95 85 0 0 0 95 0 Z" fill="#F6F0D8" stroke="#CDBF8E" stroke-width="5"/>'
        o += '<path d="M-95 0 L95 0" stroke="#CDBF8E" stroke-width="5"/>'
    else:
        o += f'<ellipse cx="0" cy="0" rx="95" ry="85" fill="{body}" stroke="{edge}" stroke-width="5"/>'
        for dx, dy in ((-50, 15), (40, -25), (5, 45), (60, 30)):
            o += f'<path d="M{dx-10} {dy-4} L{dx+10} {dy+4}" stroke="{edge}" stroke-width="4" stroke-linecap="round" opacity="0.7"/>'
        o += '<ellipse cx="-30" cy="-30" rx="22" ry="12" fill="#FFFFFF" opacity="0.25"/>'
    return o + '</g>'

def leaf(x, y, ang, s=1.0, mode=None):
    """mode: None sağlıklı, 'k' kenardan sararıp kahverengi kuruma, 'mg' damar arası sarı, 'ca' uçta kahverengi yanık."""
    G, V = "#5E9E4E", "#3C6E3A"
    shape = "M0 0 C40 -20 70 -70 0 -150 C-70 -70 -40 -20 0 0 Z"
    o = f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">'
    if mode == "k":
        o += f'<path d="{shape}" fill="#E6CF5A" stroke="#8A5A2E" stroke-width="12" stroke-linejoin="round"/>'
        o += f'<path d="{shape}" fill="#9C6B3A" opacity="0.0"/>'
        o += f'<g transform="translate(0 -12) scale(0.72)"><path d="{shape}" fill="{G}"/></g>'
        o += f'<path d="M0 0 L0 -140" stroke="{V}" stroke-width="3.5" stroke-linecap="round"/>'
    elif mode == "mg":
        o += f'<path d="{shape}" fill="#E6CF5A" stroke="{V}" stroke-width="3"/>'
        o += '<path d="M0 0 L0 -140" stroke="#3C8A3A" stroke-width="5" stroke-linecap="round"/>'
        for i, yy in enumerate((-35, -65, -95, -120)):
            l = (32, 36, 28, 16)[i]
            o += f'<path d="M0 {yy} l-{l} -{l*0.7:.0f}" stroke="#3C8A3A" stroke-width="4" stroke-linecap="round"/><path d="M0 {yy} l{l} -{l*0.7:.0f}" stroke="#3C8A3A" stroke-width="4" stroke-linecap="round"/>'
    else:
        o += f'<path d="{shape}" fill="{G}" stroke="{V}" stroke-width="3"/>'
        o += f'<path d="M0 0 L0 -140" stroke="{V}" stroke-width="3.5" stroke-linecap="round"/>'
        if mode == "ca":
            o += '<path d="M-17 -118 C-10 -128 10 -128 17 -118 C12 -132 6 -142 0 -150 C-6 -142 -12 -132 -17 -118 Z" fill="#8A5A2E"/>'
    return o + '</g>'

def plant(x, y, mode, s=1.0):
    """mode: 'k' alt yaprak kenar yanığı; 'mg' alt yaprak damar arası sarı; 'ca' genç yaprak uç yanığı."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M0 0 L0 -430" stroke="#5E8E46" stroke-width="12" stroke-linecap="round"/>'
    levels = [(-60, 1), (-60, -1), (-150, 1), (-150, -1), (-240, 1), (-240, -1), (-330, 1), (-330, -1)]
    for i, (yy, d) in enumerate(levels):
        ang = 62 * d if i < 6 else 35 * d
        sc = 1.0 if i < 6 else 0.8
        m = None
        if mode in ("k", "mg") and i < 4:
            m = mode
        if mode == "ca" and i >= 6:
            m = "ca"
        o += leaf(0, yy, ang, sc, m)
    o += leaf(0, -425, 0, 0.55, "ca" if mode == "ca" else None)
    return o + '</g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ ALABAŞ (KOLRABİ) ----------
a1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ ALABAŞ</span>
<h1 style="margin-top:50px">Bu top<br>kök değil,<br>gövde!</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Alabaş (kolrabi) kışın<br><span class="hl">suda</span> da yetişir.</p>
<svg width="912" height="470" viewBox="0 0 912 470" style="position:absolute;bottom:110px;left:84px">
 {kohlrabi(250, 300, 0.75)}
 {kohlrabi(660, 300, 0.75, True)}
</svg></div>"""

a2 = page("TANIYALIM", "Alabaş<br>nedir?", """<p><b><i>Brassica oleracea</i></b>, <b>lahanagiller</b> ailesindendir. Lahana, brokoli, karnabahar ve karalahana ile <b>aynı türdür</b>.</p><div style="height:30px"></div>"""
 + card("🥬", "<b>Adı ipucu verir:</b> Almanca <i>Kohlrabi</i>, “lahana” ve “şalgam” sözcüklerinden gelir.", 30)
 + card("🟢", "<b>Yenen kısım:</b> toprağın üstünde şişkinleşen <span class='hl'>gövdedir</span>; kökler bu topun altındadır.", 30)
 + card("🟣", "<b>İki renk:</b> yeşil ve mor çeşitleri vardır; ikisinin de içi açık renkli ve tadı benzerdir.", 30)
 + card("🥗", "<b>Tadı:</b> lahana sapı ile turp arası, tatlımsı ve gevrek. Çiğ de pişmiş de yenir; genç yaprakları da yenir.", 30))

a3 = page("ŞEMA", "Alabaşın<br>anatomisi", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 {kohlrabi(240, 390, 0.82)}
 {kohlrabi(672, 390, 0.82, True, True)}
 <g font-family="Poppins" font-size="25" font-weight="700" fill="#2F5D2D">
  <path d="M456 92 L262 300" stroke="#B59A6E" stroke-width="3"/><text x="456" y="80" text-anchor="middle">yaprak sapları</text>
  <path d="M318 400 L400 470" stroke="#B59A6E" stroke-width="3"/><text x="345" y="500" text-anchor="start">şişkin gövde</text>
  <path d="M225 520 L150 580" stroke="#B59A6E" stroke-width="3"/><text x="60" y="612">kökler</text>
  <text x="672" y="625" text-anchor="middle" fill="#7A6A52" font-size="23">kesit: içi açık renkli</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">Yaprak sapları doğrudan topun üstünden çıkar.</text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Bu yüzden top ortamın üstünde kalmalı.</tspan></text>
 </g>
</svg>""", SEMA)

a4 = page("ADIM ADIM", "Topraksız<br>yetiştirme",
   card("🌱", "<b>Çimlendir:</b> kaya yünü küpüne 1–2 tohum koy; birkaç gerçek yaprak çıkınca sisteme aktar.")
 + card("🪴", "<b>Sistem:</b> DWC, NFT, Hollanda kovası ya da damla + perlit olur. Fideyi <b>derine gömme</b>; top, file saksının üstünde oluşur.")
 + card("📏", "<b>Aralık:</b> geniş yaprak yapar; bitkiler arasında yaklaşık 20–25 cm bırak.")
 + card("🌡️", "<b>Serin tut:</b> serin havayı sever. Sıcakta top sertleşip lifleşebilir; bol LED ışığı ver.")
 + card("✂️", "<b>Hasat:</b> top yaklaşık <span class='hl'>tenis topu</span> boyuna (5–8 cm) gelince kökün hemen üstünden kes."), SMALL)

a5 = page("İPUCU &amp; HATALAR", "Odunsu olmasın<br>diye…",
   card("⏰", "<b>Geç hasat hata:</b> top büyüdükçe dışı ve içi odunsu, lifli olur. Küçükken topla.")
 + card("💥", "<b>Çatlama:</b> uzun beklemek ve dalgalı beslenme topu çatlatabilir; EC'yi ve su seviyesini düzenli tut.")
 + card("🥶", "<b>Fide soğukta kalmasın:</b> genç bitki uzun süre soğuk görürse erken çiçeğe kalkıp top bağlamayabilir.")
 + card("🐛", "<b>Zararlılar:</b> lahana kelebeği tırtılı, yaprak biti ve beyaz sinek sever. Yaprak altına bak, böcek tülü kullan.")
 + card("🍃", "<b>Yaprak koparma:</b> birkaç yaprak alınabilir ama hepsini kesme; topu yapraklar besler."), SMALL)

a6 = page("ÖZET", "Kısacası…",
   card("🥬", "Alabaş, <b>lahanayla aynı tür.</b>", 33, "26px 36px")
 + card("🟢", "Yenen top <b>şişkin gövde.</b>", 33, "26px 36px")
 + card("🪴", "Top <b>ortamın üstünde</b> kalsın.", 33, "26px 36px")
 + card("✂️", "Tenis topu boyunda <span class='hl'>hasat et.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Alabaşı hiç tattın mı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: POTASYUM EKSİKLİĞİ ----------
k1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">BESİN</span>
<h1 style="margin-top:50px">Yaprak<br>kenarı neden<br>yanıyor?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Alt yapraklarda başladıysa<br>şüpheli: <span class="hl">potasyum</span>.</p>
<svg width="912" height="430" viewBox="0 0 912 430" style="position:absolute;bottom:110px;left:84px">
 {leaf(250, 410, 0, 2.5, "k")}
 <path d="M440 240 L560 240" stroke="#3C6E3A" stroke-width="8" stroke-linecap="round"/><path d="M540 218 L565 240 L540 262" stroke="#3C6E3A" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 {leaf(720, 410, 0, 2.5)}
</svg></div>"""

k2 = page("TANIYALIM", "Potasyum ne<br>işe yarar?", """<p>Potasyum (K), N-P-K'deki <b>K</b>'dir ve bitkinin en çok kullandığı besinlerden biridir.</p><div style="height:24px"></div>"""
 + card("💧", "<b>Su dengesi:</b> yapraktaki gözeneklerin (stoma) açılıp kapanmasını yönetir.", 29)
 + card("🍬", "<b>Şeker taşıma:</b> yaprakta yapılan şekerin meyveye ve köke taşınmasına yardım eder.", 29)
 + card("🍅", "<b>Meyve kalitesi:</b> tat, renk ve düzgün olgunlaşmada rol oynar; meyve döneminde ihtiyaç artar.", 29)
 + card("🚚", "<b>Hareketlidir:</b> eksik kalınca yaşlı yapraktan gence taşınır; belirti <span class='hl'>önce alt yapraklarda</span> çıkar.", 29), SMALL)

k3 = page("ŞEMA", "Üç yanığı<br>ayırt et", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <line x1="310" y1="50" x2="310" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <line x1="602" y1="50" x2="602" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {plant(165, 490, "k", 0.9)}
 {plant(456, 490, "mg", 0.9)}
 {plant(747, 490, "ca", 0.9)}
 <g font-family="Poppins" text-anchor="middle">
  <g font-size="29" font-weight="800"><text x="165" y="548" fill="#2F5D2D">Potasyum</text><text x="456" y="548" fill="#7A6A52">Magnezyum</text><text x="747" y="548" fill="#7A6A52">Kalsiyum</text></g>
  <g font-size="21" font-weight="600" fill="#7A6A52">
   <text x="165" y="584">alt yaprak,</text><text x="165" y="612">kenardan yanık</text>
   <text x="456" y="584">alt yaprak,</text><text x="456" y="612">damar arası sarı</text>
   <text x="747" y="584">genç yaprak,</text><text x="747" y="612">uçta yanık</text>
  </g>
 </g>
 <g font-family="Poppins" font-size="27" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">Yüksek EC (tuz) de uç ve kenarları yakabilir.</text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Karar vermeden önce pH ve EC'yi ölç.</tspan></text>
 </g>
</svg>""", SEMA)

k4 = page("NEDENLER", "Potasyum<br>neden eksilir?",
   card("🧪", "<b>Çözeltide az:</b> yalnız azotlu gübre ya da eksik formül. Tek parça “çiçek gübresi” de yetmeyebilir.", 27)
 + card("🍅", "<b>Meyve dönemi:</b> domates, biber, salatalık meyve yüklenince çok potasyum çeker; formül güncellenmezse eksilir.", 27)
 + card("⚔️", "<b>Rekabet:</b> fazla kalsiyum, magnezyum, amonyum ya da sodyum (tuzlu su) potasyum alımını zorlaştırır.", 27)
 + card("🥶", "<b>Soğuk ve havasız kök:</b> kök alımı yavaşlar; çözeltide potasyum olsa da bitki yeterince alamaz.", 27)
 + card("📉", "<b>Uzun süre değişmeyen çözelti:</b> bitki bazı besinleri hızla tüketir, oran bozulur.", 27), SMALL)

k5 = page("ÇÖZÜM", "Ne yapmalı?",
   card("📏", "<b>Önce ölç:</b> pH'ı 5,5–6,5 aralığında tut, EC'yi kontrol et. Gübre etiketinde K₂O oranına bak.")
 + card("🧂", "<b>Kaynaklar:</b> potasyum nitrat ya da potasyum sülfat. Etiketteki dozla, ölçerek ekle.")
 + card("⚠️", "<b>Karıştırma hatası:</b> potasyum sülfatı kalsiyum nitratla aynı yoğun kapta karıştırma; alçı gibi çöker.")
 + card("⚖️", "<b>Abartma:</b> fazla potasyum bu kez magnezyum ve kalsiyum alımını baskılar. Oranı düşün.")
 + card("👀", "<b>Takip et:</b> kurumuş kenarlar geri yeşermez; yeni yapraklar sağlıklı çıkıyorsa doğru yoldasın."), SMALL)

k6 = page("ÖZET", "Kısacası…",
   card("⬇️", "Alt yaprakta kenar yanığı → <b>K?</b>", 33, "26px 36px")
 + card("🍅", "Meyve döneminde <b>ihtiyaç artar.</b>", 33, "26px 36px")
 + card("⚔️", "Fazlası <b>Mg ve Ca'yı kovar.</b>", 33, "26px 36px")
 + card("🧂", "Çare: <span class='hl'>potasyum nitrat / sülfat.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Bitkinde yanık kenarda mı uçta mı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:90px">Alabaşın topu<br>kök değil,<br>gövdedir!</h1>
<p style="font-size:42px;margin-top:50px;line-height:1.45">Alabaş lahanayla aynı türdür. Yediğimiz top toprağın <span class="hl">üstünde</span> şişkinleşen gövdedir; kökler onun altındadır.</p>
<svg width="912" height="520" viewBox="0 0 912 520" style="margin-top:10px">
 {kohlrabi(456, 330, 0.88, True)}
</svg>
<div class="card" style="margin-top:20px;padding:36px 44px"><div class="ic">🪴</div><p style="font-size:40px"><b>Alabaş suda nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([a1, a2, a3, a4, a5, a6], "gun55/alabas")
    render_post([k1, k2, k3, k4, k5, k6], "gun55/potasyum")
    render_story(story, "gun55/hikaye")
