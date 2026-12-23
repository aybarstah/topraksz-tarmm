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
def clove(x, y, s=1.0, rot=0, roots=False, shoot=0):
    """Tek sarımsak dişi: sivri uç yukarı, düz kök tablası aşağı."""
    o = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
    if roots:
        for dx in (-22, -10, 0, 10, 22):
            o += f'<path d="M{dx} 0 q{dx*0.4} 40 {dx*0.6} 80" stroke="#E6D9B8" stroke-width="5" fill="none" stroke-linecap="round"/>'
    if shoot:
        o += f'<path d="M-4 -110 C-14 -{110+shoot*0.5} -30 -{110+shoot*0.8} -36 -{110+shoot}" stroke="#4F8A45" stroke-width="12" fill="none" stroke-linecap="round"/>'
        o += f'<path d="M4 -110 C10 -{110+shoot*0.6} 22 -{110+shoot*0.9} 30 -{105+shoot}" stroke="#5E9A52" stroke-width="12" fill="none" stroke-linecap="round"/>'
    o += '<path d="M-40 0 C-55 -40 -35 -90 0 -120 C30 -90 48 -40 38 0 Z" fill="#FBF3DA" stroke="#C9B68A" stroke-width="5"/>'
    o += '<path d="M-8 -10 C-14 -50 -6 -90 4 -110" stroke="#E3D3B8" stroke-width="5" fill="none" stroke-linecap="round"/>'
    o += '<rect x="-38" y="-6" width="76" height="12" rx="6" fill="#D9C796"/>'
    return o + '</g>'

def bulb(x, y, s=1.0, single=False):
    """Sarımsak başı: dilimli ya da tek parça (yuvarlak) baş."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M-8 -150 C-6 -190 6 -190 8 -150 Z" fill="#D9C796"/>'
    for dx in (-30, -15, 0, 15, 30):
        o += f'<path d="M{dx*0.5} 95 q{dx*0.5} 30 {dx} 55" stroke="#E6D9B8" stroke-width="5" fill="none" stroke-linecap="round"/>'
    o += '<path d="M0 -150 C-120 -110 -135 60 0 100 C135 60 120 -110 0 -150 Z" fill="#FBF3DA" stroke="#C9B68A" stroke-width="6"/>'
    if not single:
        for p in ("M0 -145 C-60 -90 -70 40 -30 96", "M0 -145 C60 -90 70 40 30 96",
                  "M0 -145 C-25 -80 -25 40 0 100", "M-5 -140 C-100 -90 -110 30 -80 80", "M5 -140 C100 -90 110 30 80 80"):
            o += f'<path d="{p}" stroke="#D9C796" stroke-width="4" fill="none"/>'
    o += '<path d="M-60 -60 C-70 -20 -60 20 -45 40" stroke="#FFFFFF" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>'
    o += '<path d="M-110 85 L110 85" stroke="#C9B68A" stroke-width="6" stroke-linecap="round"/>'
    return o + '</g>'

def glass(x, y, w=170, h=170):
    """Kısa bardak: içinde su, dişin yalnızca dibi suya değiyor."""
    o = f'<g transform="translate({x} {y})">'
    o += f'<path d="M0 0 L{w} 0 L{w-16} {h} L16 {h} Z" fill="#FFFFFF" opacity=".55" stroke="#7A6A52" stroke-width="5"/>'
    o += f'<path d="M6 40 L{w-6} 40 L{w-16} {h-3} L16 {h-3} Z" fill="#BFDCE6" opacity=".9"/>'
    return o + '</g>'

def leaf_section(x, y, s=1.0):
    """Yaprak kesiti: mumlu kütikula, hücreler, alt yüzde stoma."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<rect x="0" y="0" width="760" height="22" rx="10" fill="#F7D98B" stroke="#C2A24E" stroke-width="4"/>'
    o += '<rect x="0" y="22" width="760" height="150" fill="#9CC48A" stroke="#4F8A45" stroke-width="4"/>'
    for i in range(10):
        o += f'<rect x="{12+i*75}" y="30" width="62" height="70" rx="18" fill="#7FB06C" stroke="#4F8A45" stroke-width="3"/>'
    for i in range(12):
        o += f'<circle cx="{35+i*62}" cy="{135+(i%2)*10}" r="22" fill="#B4D6A2" stroke="#4F8A45" stroke-width="3"/>'
    o += '<rect x="0" y="172" width="760" height="18" rx="8" fill="#F7D98B" stroke="#C2A24E" stroke-width="4"/>'
    for cx in (190, 520):
        o += f'<ellipse cx="{cx-16}" cy="181" rx="14" ry="20" fill="#5E9A52" stroke="#2F5D2D" stroke-width="3"/>'
        o += f'<ellipse cx="{cx+16}" cy="181" rx="14" ry="20" fill="#5E9A52" stroke="#2F5D2D" stroke-width="3"/>'
    return o + '</g>'

def drop(x, y, s=1.0, c="#7FB8CC"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 -40 C14 -18 26 -4 26 12 C26 28 14 38 0 38 C-14 38 -26 28 -26 12 C-26 -4 -14 -18 0 -40 Z" fill="{c}" stroke="#4C8AA0" stroke-width="4"/>'

def sprayer(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<rect x="0" y="60" width="120" height="190" rx="28" fill="#3C6E3A" stroke="#2F5D2D" stroke-width="5"/>'
    o += '<rect x="20" y="110" width="80" height="70" rx="12" fill="#F4EBDD"/>'
    o += '<rect x="30" y="20" width="60" height="44" rx="8" fill="#B59A6E" stroke="#7A6A52" stroke-width="4"/>'
    o += '<path d="M30 30 L-40 30 L-40 48 L30 48 Z" fill="#B59A6E" stroke="#7A6A52" stroke-width="4"/>'
    o += '<path d="M60 64 L95 110" stroke="#7A6A52" stroke-width="10" stroke-linecap="round"/>'
    for i, (dx, dy) in enumerate(((-70, 30), (-95, 10), (-95, 52), (-120, 30), (-125, -5), (-125, 66))):
        o += f'<circle cx="{dx}" cy="{dy+9}" r="{7-i*0.6:.1f}" fill="#7FB8CC"/>'
    return o + '</g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ SARIMSAK ----------
s1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ SARIMSAK</span>
<h1 style="margin-top:50px">Bir diş<br>sarımsaktan<br>koca baş?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Olur! Ama önce<br><span class="hl">soğuğu görmesi</span> gerek.</p>
<svg width="912" height="480" viewBox="0 0 912 480" style="position:absolute;bottom:110px;left:84px">
 {clove(150, 330, 1.25, roots=True)}
 <path d="M300 260 L470 260" stroke="#3C6E3A" stroke-width="10" stroke-linecap="round"/><path d="M450 235 L480 260 L450 285" stroke="#3C6E3A" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 {bulb(680, 250, 1.25)}
 <g font-family="Poppins" font-size="28" font-weight="700" fill="#7A6A52" text-anchor="middle"><text x="150" y="470">1 diş</text><text x="680" y="470">1 baş, birçok diş</text></g>
</svg></div>"""

s2 = page("TANIYALIM", "Sarımsak<br>nasıl çoğalır?", """<p>Sarımsak (<b><i>Allium sativum</i></b>) soğan, pırasa ve frenk soğanı ile <b>aynı cinstendir.</b> Genellikle tohumdan değil, <b>dişten</b> yetiştirilir.</p><div style="height:30px"></div>"""
 + card("🧄", "<b>Her diş bir fide:</b> diktiğin diş kök salar, büyür ve yeni bir baş oluşturur.", 30)
 + card("❄️", "<b>Soğuk ister:</b> çoğu çeşit, baş bağlayıp dişlere ayrılmak için bir <span class='hl'>soğuk dönem</span> geçirmelidir.", 30)
 + card("🌞", "<b>Uzayan günler:</b> ilkbaharda gündüzler uzayınca baş büyümeye başlar.", 30)
 + card("⏳", "<b>Sabır ister:</b> sonbaharda dikilen sarımsak genelde yaz başında hasat edilir.", 30))

s3 = page("ŞEMA", "Hızlı yol:<br>yeşil sarımsak", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M310 50 L310 610 M602 50 L602 610" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {glass(80, 330)}{clove(165, 372, 0.85)}
 {glass(371, 330)}{clove(456, 372, 0.85, roots=True, shoot=90)}
 {glass(662, 330)}{clove(747, 372, 0.85, roots=True, shoot=190)}
 <path d="M690 150 L800 150" stroke="#B5543A" stroke-width="5" stroke-dasharray="10 8"/><text x="812" y="160" font-family="Poppins" font-size="32">✂️</text>
 <g font-family="Poppins" text-anchor="middle"><g font-size="29" font-weight="700" fill="#2F5D2D"><text x="165" y="560">Diki</text><text x="456" y="560">Kök + filiz</text><text x="747" y="560">Kes, ye</text></g>
  <g font-size="22" font-weight="600" fill="#7A6A52"><text x="165" y="598">yalnızca dibi suda</text>
  <text x="456" y="598">önce kök, sonra filiz</text>
  <text x="747" y="598">yeşilini makasla al</text></g></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Dişi tamamen suya batırma,</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">çürür. Suyu sık sık tazele.</tspan></text>
 </g>
</svg>""", SEMA)

s4 = page("ADIM ADIM", "Baş için<br>topraksız",
   card("🧄", "<b>Sağlam, iri dişler seç.</b> Market sarımsağı filizlenmesin diye işlem görmüş olabilir; mümkünse tohumluk sarımsak al.")
 + card("🧊", "<b>Soğuk ver:</b> sıcak bir ortamda yetiştireceksen dişleri dikimden önce <span class='hl'>birkaç hafta buzdolabında</span> beklet.")
 + card("🪣", "<b>Derin, süzek kap:</b> perlit ya da cocopeat + perlit; damla veya gel-git sulama. Ortam sürekli sırılsıklam kalmasın.")
 + card("⬆️", "<b>Sivri uç yukarı</b>, kök tablası aşağı; dişi ortama gömüp ucunu az açıkta bırak.")
 + card("🍂", "<b>Hasat:</b> alttaki yapraklar sararıp kurumaya başlayınca. Gölgede, havadar yerde kurut."), SMALL)

s5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat", f"""<svg width="912" height="250" viewBox="0 0 912 250" style="margin-bottom:10px">
 {bulb(200, 150, 0.62)}{bulb(650, 150, 0.62, single=True)}
 <g font-family="Poppins" font-size="25" font-weight="700" text-anchor="middle"><text x="200" y="245" fill="#2F5D2D">dişlere ayrılmış</text><text x="650" y="245" fill="#B5543A">tek parça kalmış</text></g>
</svg>"""
 + card("🥶", "<b>Baş dişlere ayrılmadı mı?</b> Bitki yeterince soğuk görmemiş olabilir.", 28, "16px 30px")
 + card("💧", "<b>Hep ıslak ortam</b> dişi ve kökü çürütür. Süzülmeyen kap kullanma.", 28, "16px 30px")
 + card("🌸", "<b>Kıvrık çiçek sapı</b> çıkarsa kopar: enerji başa gider, sap da yenir.", 28, "16px 30px")
 + card("🔍", "<b>Thrips</b> yaprakta gümüşi lekeler yapar; mavi yapışkan tuzak as.", 28, "16px 30px"), "font-size:60px;margin:22px 0 10px")

s6 = page("ÖZET", "Kısacası…",
   card("🧄", "<b>Dişten</b> yetiştir.", 33, "26px 36px")
 + card("🧊", "Baş için <b>soğuk</b> dönem şart.", 33, "26px 36px")
 + card("🥛", "Yeşil için <span class='hl'>dibi suda</span> yeter.", 33, "26px 36px")
 + card("🪣", "Süzek ortam, <b>sırılsıklam değil.</b>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sarımsağı suda filizlendirdin mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: YAPRAKTAN BESLEME ----------
y1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">BESLENME</span>
<h1 style="margin-top:50px">Gübreyi<br>yaprağa<br>püskürtmek?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Bazen işe yarar,<br><span class="hl">ama kökün yerini tutmaz.</span></p>
<svg width="912" height="460" viewBox="0 0 912 460" style="position:absolute;bottom:110px;left:84px">
 <path d="M640 440 C640 340 640 260 640 170" stroke="#4F8A45" stroke-width="12" stroke-linecap="round"/>
 <path d="M640 300 C560 250 500 250 450 280 C520 320 590 320 640 300 Z" fill="#7FB06C" stroke="#2F5D2D" stroke-width="5"/>
 <path d="M640 230 C720 170 790 170 850 200 C780 250 700 255 640 230 Z" fill="#7FB06C" stroke="#2F5D2D" stroke-width="5"/>
 <path d="M640 170 C600 110 610 60 640 30 C670 60 680 110 640 170 Z" fill="#8FBE7A" stroke="#2F5D2D" stroke-width="5"/>
 <g transform="translate(260 150) scale(-1 1)">{sprayer(0, 0, 1.0)}</g>
 <g font-family="Poppins" font-size="26" font-weight="700" fill="#7A6A52" text-anchor="middle"><text x="200" y="445">yaprak gübresi</text></g>
</svg></div>"""

y2 = page("TANIYALIM", "Yapraktan<br>besleme nedir?", """<p>Suda çözünmüş besini <b>ince damlalarla yaprağa</b> püskürtmektir. Yaprak bir miktar besini alabilir; ama bitkinin <b>asıl beslendiği yer köktür.</b></p><div style="height:30px"></div>"""
 + card("⚖️", "<b>Miktar sorunu:</b> azot, potasyum gibi çok gereken besinleri yapraktan yeterince vermek mümkün değil.", 30)
 + card("⚡", "<b>Hızlı yama:</b> demir, mangan, çinko gibi az gereken <span class='hl'>mikro elementlerde</span> hızlı ve geçici destek olabilir.", 30)
 + card("🌱", "<b>Topraksızda:</b> çözelti zaten tam beslediği için çoğu zaman gerekmez.", 30)
 + card("🔍", "<b>Önce neden:</b> eksiklik belirtisi çoğu zaman yanlış pH ya da EC'den gelir.", 30))

y3 = page("ŞEMA", "Yaprak besini<br>nereden alır?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 {drop(200, 130, 1.0)}{drop(420, 120, 0.8)}{drop(640, 135, 1.1)}
 {leaf_section(76, 190)}
 <path d="M266 400 L266 470" stroke="#3C6E3A" stroke-width="6" stroke-linecap="round"/><path d="M596 400 L596 470" stroke="#3C6E3A" stroke-width="6" stroke-linecap="round"/>
 <g font-family="Poppins" font-weight="700">
  <text x="96" y="80" font-size="27" fill="#B5543A">Mumlu tabaka (kütikula) damlayı zor geçirir</text>
  <text x="96" y="510" font-size="27" fill="#2F5D2D">Gözenekler (stomalar)</text>
  <text x="96" y="548" font-size="22" fill="#7A6A52" font-weight="600">Çoğu bitkide daha çok yaprağın alt yüzündedir;</text>
  <text x="96" y="582" font-size="22" fill="#7A6A52" font-weight="600">bu yüzden yaprağın altını da ıslatmak işe yarar.</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Damla kuruyunca alım büyük ölçüde durur.</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">Bu yüzden serin saatlerde püskürt.</tspan></text>
 </g>
</svg>""", SEMA)

y4 = page("ADIM ADIM", "Doğru<br>uygulama",
   card("🧪", "<b>Önce ölç:</b> çözeltinin pH ve EC'si doğruysa sorun büyük ihtimalle başka yerdedir.")
 + card("🏷️", "<b>Yaprak dozuna uy:</b> etikette yazan yaprak dozunu kullan; kök çözeltisini olduğu gibi püskürtme.")
 + card("🍃", "<b>Önce dene:</b> birkaç yaprağa sık ve 1–2 gün bekle; yanık yoksa tümüne uygula.")
 + card("🌅", "<b>Sabah erken ya da akşamüstü:</b> damla yavaş kurur, yaprak daha çok alır.")
 + card("💨", "<b>İnce sis:</b> yaprağın altını ve üstünü hafifçe ıslat; damla damla akıtma."), SMALL)

y5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("🔥", "<b>Sıcakta, güneşte:</b> damla hızla kurur, tuz yoğunlaşır ve <span class='hl'>yaprağı yakabilir.</span>")
 + card("🍄", "<b>Gece ıslak kalan yaprak</b> mantar hastalıklarına kapı açar. Akşam çok geç püskürtme.")
 + card("🦴", "<b>Kalsiyum:</b> yaprakta pek taşınmaz, yalnızca ıslanan dokuya etki eder. Uç yanığına kalıcı çözüm değildir.")
 + card("🥬", "<b>Hasada yakın</b> yenen yaprağa püskürtme; etiketteki bekleme süresine uy.")
 + card("💡", "<b>Çadırda</b> lambayı, fişi, fanı ıslatma; püskürtürken cihazları kapat."), SMALL)

y6 = page("ÖZET", "Kısacası…",
   card("🌱", "Asıl beslenme <b>kökten.</b>", 33, "26px 36px")
 + card("⚡", "Yaprak: <b>mikro</b> eksikliğe hızlı yama.", 33, "26px 36px")
 + card("🧪", "Önce <span class='hl'>pH ve EC</span> kontrol.", 33, "26px 36px")
 + card("🌅", "Serin saat, <b>yaprak dozu.</b>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Yapraktan gübre denedin mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:92px">Sarımsak<br>tohumdan değil<br>dişten yetişir!</h1>
<p style="font-size:44px;margin-top:50px;line-height:1.45">Diktiğin her diş kök salar ve yeni bir baş yapar. Ama çoğu çeşit, <span class="hl">soğuk görmeden</span> dişlere ayrılmaz.</p>
<svg width="912" height="470" viewBox="0 0 912 470" style="margin-top:20px">
 {clove(200, 330, 1.3, roots=True)}
 <path d="M340 250 L500 250" stroke="#3C6E3A" stroke-width="10" stroke-linecap="round"/><path d="M480 225 L510 250 L480 275" stroke="#3C6E3A" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 {bulb(700, 240, 1.25)}
 <g font-family="Poppins" font-size="30" font-weight="700" text-anchor="middle"><text x="200" y="460" fill="#2F5D2D">1 diş</text><text x="700" y="460" fill="#2F5D2D">yeni baş</text></g>
</svg>
<div class="card" style="margin-top:30px;padding:36px 44px"><div class="ic">🧄</div><p style="font-size:40px"><b>Topraksızda nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([s1, s2, s3, s4, s5, s6], "gun50/sarimsak")
    render_post([y1, y2, y3, y4, y5, y6], "gun50/yapraktan")
    render_story(story, "gun50/hikaye")
