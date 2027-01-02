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
def leaflet(x, y, ang, L=46, w=20, color="#8FB48A"):
    """Baklanın oval, gri-yeşil yaprakçığı."""
    return (f'<g transform="translate({x} {y}) rotate({ang})">'
            f'<ellipse cx="0" cy="{-L/2:.0f}" rx="{w/2:.0f}" ry="{L/2:.0f}" fill="{color}" stroke="#5E7E58" stroke-width="1.8"/></g>')

def compound(x, y, ang, s=1.0):
    """Bileşik yaprak: kısa sap üzerinde 2-3 çift yaprakçık."""
    o = f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">'
    o += '<path d="M0 0 L0 -70" stroke="#6E9A58" stroke-width="4" stroke-linecap="round"/>'
    for yy in (-22, -46, -68):
        o += leaflet(0, yy, 50) + leaflet(0, yy, -50)
    return o + '</g>'

def flower(x, y, s=1.0):
    """Beyaz bakla çiçeği, kanatlarda siyah leke."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M0 0 C-16 -6 -20 -26 -4 -32 C10 -30 16 -12 0 0 Z" fill="#FFFFFF" stroke="#B9B2A4" stroke-width="1.5"/>'
    o += '<ellipse cx="9" cy="-8" rx="9" ry="6" fill="#FFFFFF" stroke="#B9B2A4" stroke-width="1.5"/>'
    o += '<ellipse cx="9" cy="-8" rx="4" ry="3" fill="#2A2A2A"/>'
    return o + '</g>'

def pod(x, y, ang, L=110, w=26, beans=4, color="#7FB35A", dark=False):
    o = f'<g transform="translate({x} {y}) rotate({ang})">'
    o += f'<path d="M0 0 C{w} -{L*0.2:.0f} {w*0.9:.0f} -{L*0.8:.0f} 4 -{L} C-{w*0.9:.0f} -{L*0.8:.0f} -{w} -{L*0.2:.0f} 0 0 Z" fill="{color}" stroke="{"#4A5A2E" if dark else "#4E7A3A"}" stroke-width="3"/>'
    for i in range(beans):
        yy = -L * (0.2 + 0.6 * i / max(beans - 1, 1))
        o += f'<ellipse cx="0" cy="{yy:.0f}" rx="{w*0.32:.0f}" ry="{w*0.42:.0f}" fill="{"#6E7A3E" if dark else "#9CCB70"}" opacity="0.8"/>'
    return o + '</g>'

def bean_plant(x, y, s=1.0, pods=True):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M0 0 L0 -330" stroke="#5E8E46" stroke-width="11" stroke-linecap="round"/>'
    for i, yy in enumerate((-50, -100, -150, -200, -250, -295)):
        d = 1 if i % 2 == 0 else -1
        o += compound(0, yy, 52 * d, 1.0 - i * 0.06)
    for yy in (-130, -180, -230):
        o += flower(10, yy, 1.1) + flower(-10, yy - 14, 1.0)
    if pods:
        o += pod(6, -80, 28, 120, 28) + pod(-6, -95, -24, 110, 26)
    o += compound(0, -330, 0, 0.6)
    return o + '</g>'

def bucket(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M-90 0 L90 0 L72 120 L-72 120 Z" fill="#4A4A4A" stroke="#333" stroke-width="4"/>'
    o += '<rect x="-96" y="-10" width="192" height="16" rx="6" fill="#5C5C5C"/>'
    for cx, cy in ((-50, -14), (-20, -18), (12, -16), (44, -14)):
        o += f'<circle cx="{cx}" cy="{cy}" r="9" fill="#F2EEE6" stroke="#CFC6B6" stroke-width="2"/>'
    o += '<path d="M110 -120 C60 -140 30 -60 20 -22" stroke="#2C7DA0" stroke-width="5" fill="none"/><circle cx="20" cy="-20" r="6" fill="#2C7DA0"/>'
    return o + '</g>'

def leaf(x, y, ang, s=1.0, base="#5E9E4E", vein="#3C6E3A", burn=None, tip=False):
    """Basit yaprak. burn: kenar yanığı rengi; tip: yalnız uç kahverengi."""
    o = f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">'
    o += f'<path d="M0 0 C40 -20 70 -70 0 -150 C-70 -70 -40 -20 0 0 Z" fill="{base}" stroke="{burn or vein}" stroke-width="{11 if burn else 3}"/>'
    if tip:
        o += '<path d="M-14 -128 C-6 -138 6 -138 14 -128 L0 -150 Z" fill="#8A5A32" stroke="#6B4424" stroke-width="3"/>'
    o += f'<path d="M0 0 L0 -140" stroke="{vein}" stroke-width="3.5" stroke-linecap="round"/>'
    for i, yy in enumerate((-35, -65, -95, -120)):
        l = (32, 36, 28, 16)[i]
        o += f'<path d="M0 {yy} l-{l} -{l*0.7:.0f}" stroke="{vein}" stroke-width="2.5" stroke-linecap="round"/><path d="M0 {yy} l{l} -{l*0.7:.0f}" stroke="{vein}" stroke-width="2.5" stroke-linecap="round"/>'
    return o + '</g>'

def tomato(x, y, s=1.0, rot=True):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<circle cx="0" cy="0" r="70" fill="#D9483B" stroke="#A8322A" stroke-width="4"/>'
    o += '<path d="M-26 -62 L0 -50 L26 -62 L12 -70 L0 -84 L-12 -70 Z" fill="#4E8A40"/>'
    if rot:
        o += '<ellipse cx="0" cy="48" rx="34" ry="20" fill="#4A3424" stroke="#2E1F14" stroke-width="3"/>'
    return o + '</g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ BAKLA ----------
k1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ BAKLA</span>
<h1 style="margin-top:50px">Kışın<br>ekilen<br>baklagil</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Bakla serini sever;<br>sıcakta <span class="hl">çiçeğini döker.</span></p>
<svg width="912" height="470" viewBox="0 0 912 470" style="position:absolute;bottom:100px;left:84px">
 {bean_plant(456, 350, 1.0)}
 {bucket(456, 350, 1.0)}
</svg></div>"""

k2 = page("TANIYALIM", "Bakla<br>nedir?", """<p><b><i>Vicia faba</i></b>, <b>baklagiller</b> ailesindendir; bezelye ve fasulyenin akrabasıdır. İnsanlığın en eski kültür bitkilerinden biridir.</p><div style="height:26px"></div>"""
 + card("🌿", "<b>Görünüşü:</b> dik, köşeli, içi boş gövde; gri-yeşil oval yaprakçıklar. Bezelye gibi sülükle tırmanmaz.", 28)
 + card("🤍", "<b>Çiçeği:</b> çoğu çeşitte beyaz, kanatlarında belirgin siyah leke var. Arılar çok sever.", 28)
 + card("❄️", "<b>Mevsimi:</b> serin mevsim bitkisi. Sıcak havada çiçek döker, bakla tutumu azalır.", 28)
 + card("🍽️", "<b>Mutfakta:</b> genç bakla kabuğuyla (zeytinyağlı), iri taneler içi ayıklanarak; kurusu da pişirilir.", 28), SMALL)

k3 = page("ŞEMA", "Ne zaman<br>toplamalı?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <line x1="310" y1="50" x2="310" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <line x1="602" y1="50" x2="602" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {pod(165, 430, 0, 250, 52, 4, "#9CCB70")}
 {pod(456, 440, 0, 320, 80, 4, "#7FB35A")}
 {pod(747, 440, 0, 320, 84, 4, "#A9A46A", dark=True)}
 <g font-family="Poppins" text-anchor="middle">
  <g font-size="29" font-weight="800"><text x="165" y="505" fill="#2F5D2D">Genç</text><text x="456" y="505" fill="#2F5D2D">Taze iç</text><text x="747" y="505" fill="#7A6A52">Geç kalmış</text></g>
  <g font-size="21" font-weight="600" fill="#7A6A52">
   <text x="165" y="545">parmak kalınlığında,</text><text x="165" y="573">taneler küçük:</text><text x="165" y="601">kabuğuyla pişer</text>
   <text x="456" y="545">kabuk dolgun, yeşil;</text><text x="456" y="573">taneler iri ve yumuşak:</text><text x="456" y="601">içi ayıklanır</text>
   <text x="747" y="545">kabuk sararır, kurur;</text><text x="747" y="573">taneler sert ve unlu:</text><text x="747" y="601">kuru bakla olur</text>
  </g>
 </g>
 <g font-family="Poppins" font-size="27" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">Alttaki baklalar önce olgunlaşır; alttan yukarı topla.</text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Düzenli hasat, yeni baklayı teşvik eder.</tspan></text>
 </g>
</svg>""", SEMA)

k4 = page("ADIM ADIM", "Topraksız<br>yetiştirme",
   card("🫘", "<b>Tohum:</b> iri tohumu birkaç saat suda bekletebilirsin; çok uzun bekletirsen çürüyebilir.", 27)
 + card("🌱", "<b>Ekim:</b> kökü derine iner, taşınmayı sevmez. Tohumu doğrudan kalıcı kaba ek ya da fideyi erken aktar.", 27)
 + card("🪣", "<b>Sistem:</b> derin kova + perlit/cocopeat + damla ya da Hollanda kovası. NFT ve Kratky için fazla iri.", 27)
 + card("🪢", "<b>Destek:</b> uzun çeşitler devrilir; ip ya da kazıkla baştan destek kur. Bodur çeşitler daha kolay.", 27)
 + card("🌬️", "<b>Ortam:</b> serin ve aydınlık yer, bol LED ışığı, hava akışı. pH 5,5–6,5.", 27), SMALL)

k5 = page("İPUCU &amp; HATALAR", "Dikkat et…",
   card("🐜", "<b>Siyah yaprak biti:</b> taze sürgün uçlarında toplanır. İlk baklalar tutunca tepeyi kesmek biti azaltır.", 26)
 + card("🐝", "<b>Tozlaşma:</b> kendi kendine bakla bağlayabilir ama arılar verimi artırır. Kapalı alanda çiçekleri hafifçe salla.", 26)
 + card("🍫", "<b>\"Çikolata lekesi\":</b> nemli, durgun havada yaprakta kahverengi lekeler (bir mantar). Fan ve aralık bırak.", 26)
 + card("🔥", "<b>Sıcak ortam:</b> kalorifer yanında ya da yazın çiçek dökülür. Serin oda seç.", 26)
 + card("⚠️", "<b>Favizm:</b> G6PD enzim eksikliği olanlarda bakla ciddi kansızlığa yol açabilir. Bu kişiler yememeli.", 26), SMALL)

k6 = page("ÖZET", "Kısacası…",
   card("❄️", "Bakla <b>serin</b> sever.", 33, "26px 36px")
 + card("🪣", "<b>Derin kova</b> ister, taşınmayı sevmez.", 33, "26px 36px")
 + card("✂️", "Bakla tutunca <b>tepeyi kes</b>, bit azalır.", 33, "26px 36px")
 + card("🫘", "Genç topla: <span class='hl'>kabuğuyla</span> yenir.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Baklayı kabuğuyla mı seversin, içini mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: KALSİYUM EKSİKLİĞİ ----------
c1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">BESİN</span>
<h1 style="margin-top:50px">Domatesin<br>dibi kararıyor<br>mu?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Marulun ucu da yanıyorsa<br>ortak şüpheli: <span class="hl">kalsiyum</span>.</p>
<svg width="912" height="400" viewBox="0 0 912 400" style="position:absolute;bottom:110px;left:84px">
 {tomato(250, 210, 2.0)}
 {leaf(660, 370, -14, 2.2, base="#8CC46E", vein="#4E8A40", burn="#8A5A32")}
</svg></div>"""

c2 = page("TANIYALIM", "Kalsiyum ne<br>işe yarar?", """<p>Kalsiyum (Ca) bir <b>makro besindir</b>. Bitki onu çoğunlukla kalsiyum nitrattan alır.</p><div style="height:24px"></div>"""
 + card("🧱", "<b>Hücre duvarı:</b> hücreleri birbirine bağlayan \"harcın\" parçasıdır; dokuyu sağlam tutar.", 28)
 + card("🛡️", "<b>Hücre zarı:</b> zarın sağlam kalmasına yardım eder.", 28)
 + card("💧", "<b>Suyla taşınır:</b> kökten yukarı, bitkinin terlemesiyle çekilen suyla gider.", 28)
 + card("🐌", "<b>Hareketsizdir:</b> yaşlı yapraktan gence taşınmaz. Belirti <span class='hl'>genç yaprakta, uçta ve meyvede</span> çıkar.", 28), SMALL)

c3 = page("ŞEMA", "Kalsiyum<br>nereye gider?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M456 600 L456 150" stroke="#5E8E46" stroke-width="16" stroke-linecap="round"/>
 {leaf(456, 470, -62, 1.5)}
 {leaf(456, 400, 62, 1.5)}
 {leaf(456, 200, -30, 0.75, base="#8CC46E", vein="#4E8A40", tip=True)}
 {leaf(456, 180, 30, 0.7, base="#8CC46E", vein="#4E8A40", tip=True)}
 <path d="M456 300 C520 290 590 280 640 262" stroke="#5E8E46" stroke-width="6" fill="none"/>
 {tomato(690, 300, 0.6)}
 <path d="M400 600 C380 620 360 630 330 640 M456 600 L456 640 M512 600 C532 620 552 630 582 640" stroke="#C9B48A" stroke-width="7" fill="none" stroke-linecap="round"/>
 <g stroke="#2C7DA0" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="M430 560 C360 520 280 460 230 400"/><path d="M228 428 L228 396 L258 402"/>
  <path d="M482 520 C560 470 640 420 690 360"/><path d="M664 358 L692 356 L690 386"/>
 </g>
 <g stroke="#2C7DA0" stroke-width="4" fill="none" stroke-dasharray="4 12" stroke-linecap="round">
  <path d="M440 360 L440 250"/><path d="M480 306 C540 296 590 288 630 276"/>
 </g>
 <g font-family="Poppins" font-weight="700">
  <text x="60" y="110" font-size="26" fill="#2C7DA0">bol terleyen büyük</text><text x="60" y="142" font-size="26" fill="#2C7DA0">yapraklar: çok Ca</text>
  <text x="610" y="110" font-size="26" fill="#8A5A32">genç yaprak, uç</text><text x="610" y="142" font-size="26" fill="#8A5A32">ve meyve: az Ca</text>
  <text x="600" y="630" font-size="24" fill="#7A6A52">kök: su + Ca alır</text>
 </g>
 <g font-family="Poppins" font-size="27" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">Az terleyen genç doku, suyla birlikte az Ca alır.</text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Çoğu zaman sorun taşınmada, gübrede değil.</tspan></text>
 </g>
</svg>""", SEMA)

c4 = page("BELİRTİ &amp; NEDEN", "Nerede görülür,<br>neden olur?",
   card("🍅", "<b>Belirtiler:</b> domates ve biberde çiçek burnu çürüklüğü, marul ve çilekte uç yanığı, kerevizde göbek kararması; kök uçları kısa ve kahverengi.", 24)
 + card("🌫️", "<b>Az terleme:</b> çok nemli, durgun hava ve gece; su (ve Ca) genç dokuya yetmez.", 24)
 + card("🌊", "<b>Düzensiz sulama:</b> ortamın bir kuruyup bir ıslanması, özellikle meyvede sorunu artırır.", 24)
 + card("🧂", "<b>Yüksek EC, hızlı büyüme:</b> su alımı zorlaşır, Ca büyümeye yetişemez.", 24)
 + card("⚖️", "<b>Rekabet ve gerçek eksiklik:</b> fazla potasyum, magnezyum ya da amonyum Ca alımını baskılar; RO suyu + Ca'sız gübre de eksik bırakır.", 24), SMALL)

c5 = page("ÇÖZÜM", "Ne yapmalı?",
   card("📏", "<b>Önce ölç:</b> EC'yi ve pH'ı (5,5–6,5) kontrol et; EC'yi gereksiz yükseltme.", 27)
 + card("🧪", "<b>Gübre:</b> A+B tam gübre kullan. Kalsiyum nitratı sülfat ve fosfatlı tuzlarla aynı yoğun kapta karıştırma: çöker.", 27)
 + card("🌬️", "<b>Hava akışı:</b> fan ve havalandırma terlemeyi artırır; uç yanığına karşı en etkili adım budur.", 27)
 + card("💧", "<b>Düzenli su:</b> ortamı kurutup ıslatma; damlada küçük ve sık sulama daha iyidir.", 27)
 + card("👀", "<b>Takip et:</b> çürüyen meyve ve yanık uç düzelmez; kopar. Yeni çıkanlar sağlamsa doğru yoldasın.", 27), SMALL)

c6 = page("ÖZET", "Kısacası…",
   card("🍅", "Dipte kararma, uçta yanık → <b>Ca?</b>", 33, "26px 36px")
 + card("💧", "Kalsiyum <b>suyla</b> taşınır.", 33, "26px 36px")
 + card("🌬️", "Nemi dengele, <b>havayı oynat.</b>", 33, "26px 36px")
 + card("🧪", "Tahmin etme: <span class='hl'>ölç, tam gübre kullan.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Domatesinde dip kararması gördün mü?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:90px">Baklayı<br>herkes<br>yiyemez!</h1>
<p style="font-size:42px;margin-top:50px;line-height:1.45">G6PD enzim eksikliği olanlarda bakla ciddi kansızlığa yol açabilir. Buna <span class="hl">favizm</span> denir.</p>
<svg width="912" height="470" viewBox="0 0 912 470" style="margin-top:10px">
 {bean_plant(456, 460, 1.25)}
</svg>
<div class="card" style="margin-top:20px;padding:36px 44px"><div class="ic">🫘</div><p style="font-size:40px"><b>Topraksız bakla nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([k1, k2, k3, k4, k5, k6], "gun60/bakla")
    render_post([c1, c2, c3, c4, c5, c6], "gun60/kalsiyum")
    render_story(story, "gun60/hikaye")
