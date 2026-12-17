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
def flower(x, y, s=1.0):
    """Bamya çiçeği: açık sarı 5 taç yaprak, bordo göbek."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    for a in range(0, 360, 72):
        o += f'<ellipse cx="0" cy="-34" rx="27" ry="36" fill="#F6E39A" stroke="#D9BE5E" stroke-width="2.5" transform="rotate({a})"/>'
    return o + '<circle r="19" fill="#7B2438"/><circle r="7" fill="#FFF3C4"/></g>'

def pod(x, y, L=90, w=17, rot=0):
    """Bamya: (x,y) sap dibi, yukarı doğru sivrilir."""
    return f'''<g transform="translate({x} {y}) rotate({rot})"><path d="M0 0 L0 -16" stroke="#6C8F4A" stroke-width="8" stroke-linecap="round"/>
 <path d="M{-w} -18 C{-w-3} {-L*.55} {-w*.45} {-L*.85} 0 {-L-14} C{w*.45} {-L*.85} {w+3} {-L*.55} {w} -18 Z" fill="#7FB053" stroke="#4E7F33" stroke-width="3" stroke-linejoin="round"/>
 <path d="M{-w*.35} -22 C{-w*.4} {-L*.55} {-w*.2} {-L*.8} 0 {-L-6} M{w*.35} -22 C{w*.4} {-L*.55} {w*.2} {-L*.8} 0 {-L-6}" stroke="#4E7F33" stroke-width="2" fill="none"/>
 <rect x="{-w-2}" y="-22" width="{2*w+4}" height="9" rx="4" fill="#4E7F33"/></g>'''

def leaf(x, y, rot=0, s=1.0):
    """Loplu bamya yaprağı: (x,y) yaprak sapının ucu."""
    o = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" fill="#4E8A3C">'
    for a, ry in ((-75, 30), (-38, 40), (0, 48), (38, 40), (75, 30)):
        o += f'<ellipse cx="0" cy="{-ry}" rx="16" ry="{ry}" transform="rotate({a})"/>'
    return o + '<circle r="14"/></g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ BAMYA ----------
b1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ BAMYA</span>
<h1 style="margin-top:50px">Bamya<br>pamuğun<br>akrabası! 🌼</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Üstelik <span class="hl">topraksız da yetişir.</span></p>
<svg width="912" height="530" viewBox="0 -30 912 530" style="position:absolute;bottom:105px;left:84px">
 <path d="M690 385 L690 60" stroke="#6C8F4A" stroke-width="15" stroke-linecap="round"/>
 <g stroke="#6C8F4A" stroke-width="7" fill="none" stroke-linecap="round"><path d="M690 290 C650 280 610 262 580 250"/><path d="M690 225 C735 215 775 205 805 190"/><path d="M690 140 C655 130 620 115 598 98"/></g>
 {leaf(580,250,-55,.95)}{leaf(805,190,50,.95)}{leaf(598,98,-45,.85)}
 {pod(702,285,92,17,24)}{pod(678,212,82,15,-20)}
 {flower(700,66,1.12)}
 <path d="M580 385 L800 385 L778 495 L602 495 Z" fill="#5B4A3A"/><rect x="566" y="372" width="248" height="28" rx="10" fill="#47392C"/>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="385">Sıcak + bol ışık +</text><text x="0" y="427">derin kova</text><text x="0" y="469" fill="#7A6A52" font-size="26">= taze bamya</text></g>
</svg></div>"""

b2 = page("TANIYALIM", "Ebegümeci<br>ailesinden", """<p>Bamya (<b><i>Abelmoschus esculentus</i></b>), <b>ebegümecigiller</b> ailesindendir. Pamuk ve hibiskus da bu aileden.</p><div style="height:30px"></div>"""
 + card("☀️", "<b>Sıcak mevsim bitkisi:</b> ısıyı ve güneşi çok sever, soğukta durur, donda ölür.", 30)
 + card("🌼", "<b>Çiçeği hibiskusa benzer:</b> açık sarı, göbeği bordo. Genelde <span class='hl'>tek gün açık kalır.</span>", 30)
 + card("🫛", "<b>Yediğimiz kısım</b> genç, tohumları henüz sertleşmemiş meyvedir.", 30)
 + card("💧", "<b>“Salyası”</b> bitkisel bir lif jeli (müsilaj); kesilince suyla birlikte akar.", 30))

b3 = page("ŞEMA", "Bamya bitkide<br>nasıl oluşur?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M430 520 L430 85" stroke="#6C8F4A" stroke-width="17" stroke-linecap="round"/>
 <g stroke="#6C8F4A" stroke-width="8" fill="none" stroke-linecap="round"><path d="M430 450 C380 440 330 425 290 405"/><path d="M430 360 C375 345 325 330 290 305"/><path d="M430 265 C380 250 340 232 305 205"/><path d="M430 175 C395 160 365 142 345 120"/></g>
 {leaf(290,405,-60,.95)}{leaf(290,305,-55,.95)}{leaf(305,205,-50,.85)}{leaf(345,120,-40,.65)}
 {pod(442,460,150,21,42)}{pod(442,362,92,17,42)}
 <path d="M434 262 L470 236" stroke="#6C8F4A" stroke-width="8" stroke-linecap="round"/>{flower(498,216,.82)}
 <path d="M434 165 L456 146" stroke="#6C8F4A" stroke-width="7" stroke-linecap="round"/><ellipse cx="468" cy="132" rx="14" ry="22" fill="#A9C57E" stroke="#4E7F33" stroke-width="3" transform="rotate(38 468 132)"/>
 <ellipse cx="430" cy="78" rx="14" ry="20" fill="#7FB053"/>
 <path d="M335 520 L525 520 L505 625 L355 625 Z" fill="#5B4A3A"/><rect x="322" y="507" width="216" height="26" rx="10" fill="#47392C"/>
 <g stroke="#7A6A52" stroke-width="3" fill="none"><path d="M640 127 L490 130"/><path d="M640 215 L552 215"/><path d="M640 305 L512 300"/><path d="M640 400 L540 380"/></g>
 <g font-family="Poppins" font-size="25" font-weight="700"><text x="650" y="125" fill="#4E8A3C">tomurcuk</text><text x="650" y="152" fill="#7A6A52" font-size="20" font-weight="600">sırada bekler</text>
  <text x="650" y="213" fill="#A8851E">çiçek</text><text x="650" y="240" fill="#7A6A52" font-size="20" font-weight="600">kendini tozlar</text>
  <text x="650" y="303" fill="#2F5D2D">✔ genç bamya</text><text x="650" y="330" fill="#7A6A52" font-size="20" font-weight="600">tam hasatlık</text>
  <text x="650" y="398" fill="#C0392B">✘ geç kalmış</text><text x="650" y="425" fill="#7A6A52" font-size="20" font-weight="600">lifli ve sert</text></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Meyveler yaprak diplerinden çıkar:</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">hasat alttan başlar, yukarı doğru ilerler.</tspan></text>
 </g>
</svg>""", SEMA)

b4 = page("ADIM ADIM", "Kovada<br>bamya",
   card("💧", "<b>Tohumu bir gece ılık suda beklet;</b> kabuğu serttir, çimlenmesi kolaylaşır.")
 + card("🌡️", "<b>Ilık yerde çimlendir;</b> soğuk ortamda tohum çıkmadan çürüyebilir.")
 + card("🌱", "<b>Küçükken aktar:</b> kazık köklüdür, <span class='hl'>kökünün bozulmasını sevmez.</span>")
 + card("🪣", "<b>Derin kova + damla:</b> perlit veya cocopeat doldur, fazla su alttan aksın.")
 + card("🧪", "<b>Çözelti:</b> EC 2,0–2,4 mS/cm ve pH 6,5 civarı öneriliyor. Fidede daha hafif başla."), SMALL)

b5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("⏰", "<b>En sık hata geç hasat:</b> çiçekten birkaç gün sonra hazırdır, 5–8 cm'yi geçirme.")
 + card("✂️", "<b>Sık sık topla;</b> dalda yaşlanan bamya <span class='hl'>yeni ürünü yavaşlatır.</span>")
 + card("🧤", "<b>Eldiven tak:</b> yaprak ve meyvedeki ince tüyler cildi kaşındırabilir.")
 + card("💡", "<b>Kışın ışıksız olmaz:</b> içeride güçlü LED ve sıcak ortam ister.")
 + card("🐛", "<b>Yaprak altına bak:</b> yaprak biti, beyaz sinek ve kırmızı örümcek gelebilir."), SMALL)

b6 = page("ÖZET", "Kısacası…",
   card("☀️", "<b>Sıcak</b> ve bol ışık.", 33, "26px 36px")
 + card("🪣", "<b>Derin kova,</b> süzek ortam, damla.", 33, "26px 36px")
 + card("🌱", "Köküne dokunmadan <b>erken aktar.</b>", 33, "26px 36px")
 + card("✂️", "<span class='hl'>Küçükken,</span> sık sık topla.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Bamya sever misin, sevmez misin?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: TOPRAKTAN TOPRAKSIZA GEÇİŞ ----------
def sprout(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L0 -105" stroke="#4E8A3C" stroke-width="10" stroke-linecap="round"/><g fill="#4E8A3C">'
    for cx, cy, r in ((-42,-48,25),(42,-56,-25),(-38,-92,35),(38,-98,-35),(0,-125,90)):
        o += f'<ellipse cx="{cx}" cy="{cy}" rx="38" ry="19" transform="rotate({r} {cx} {cy})"/>'
    return o + '</g></g>'

def roots(x, y, s=1.0, c="#F3E6CB", line="#B59A6E"):
    d = "M0 0 C-5 40 5 80 0 125 M0 15 C-25 40 -35 70 -38 110 M0 15 C25 40 35 70 38 110 M0 30 C-12 60 -18 90 -18 122 M0 30 C12 60 18 90 18 122"
    return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke-linecap="round"><path d="{d}" stroke="{line}" stroke-width="8"/><path d="{d}" stroke="{c}" stroke-width="4.5"/></g>'

def dirt(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})"><path d="M-62 0 L62 0 L48 125 L-48 125 Z" fill="#6B4E35"/><g fill="#8A6A4A">'
    for a, b in ((-35,25),(10,18),(38,45),(-15,55),(22,80),(-32,92),(5,108)):
        o += f'<circle cx="{a}" cy="{b}" r="6"/>'
    return o + '</g></g>'

def netpot(x, y, s=1.0):
    """File saksı + hidroton; (x,y) ağız ortası."""
    o = f'<g transform="translate({x} {y}) scale({s})"><path d="M-55 0 L55 0 L40 75 L-40 75 Z" fill="#E9DFCC"/><g fill="#B5673E" stroke="#8C4A28" stroke-width="2">'
    for a, b in ((-38,12),(-14,10),(12,11),(37,12),(-28,33),(-3,32),(23,33),(-22,55),(2,55),(25,54)):
        o += f'<circle cx="{a}" cy="{b}" r="11"/>'
    return o + '</g><path d="M-55 0 L55 0 L40 75 L-40 75 Z M-50 25 L50 25 M-45 50 L45 50" fill="none" stroke="#47392C" stroke-width="5"/><rect x="-66" y="-9" width="132" height="13" rx="6" fill="#47392C"/></g>'

t1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKTAN SUYA</span>
<h1 style="margin-top:50px">Saksıdaki<br>bitki suya<br>geçer mi? 🪴</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Geçer, ama önce<br><span class="hl">kökünü yıkaman şart.</span></p>
<svg width="912" height="400" viewBox="0 0 912 400" style="position:absolute;bottom:115px;left:84px">
 {sprout(170,190,1.15)}<path d="M85 190 L255 190 L232 370 L108 370 Z" fill="#C98E62"/><rect x="72" y="176" width="196" height="34" rx="10" fill="#B57A4F"/>
 <path d="M350 270 L520 270 M490 235 L525 270 L490 305" stroke="#3C6E3A" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 <text x="435" y="225" text-anchor="middle" font-family="Poppins" font-size="28" font-weight="700" fill="#7A6A52">toprağı bırak</text>
 <path d="M595 300 L845 300 L845 385 L595 385 Z" fill="#CFE2E9"/><path d="M595 212 L595 385 L845 385 L845 212" fill="#FFF9EE" fill-opacity=".35" stroke="#7FA7B5" stroke-width="5"/>
 <rect x="580" y="190" width="280" height="20" rx="8" fill="#7A6A52"/>
 {roots(720,255,1.0)}{sprout(720,195,1.15)}{netpot(720,196,.95)}
</svg></div>"""

t2 = page("ÖNCE KARAR", "Her bitki<br>uygun değil", """<p>Toprakta oluşan kök suya alışık değildir. Bitki, <b>yeni kökler çıkarana kadar</b> zorlanır.</p><div style="height:30px"></div>"""
 + card("✅", "<b>Şansı yüksek:</b> genç, küçük, sağlıklı bitkiler. Marul ve fesleğen fidesi gibi.", 30)
 + card("⚠️", "<b>Zor:</b> dereotu, kişniş, havuç gibi <b>kazık köklüler;</b> kök zedelenince zor toparlanır.", 30)
 + card("🚫", "<b>Değmez:</b> büyümüş, çiçekte veya meyvede olan bitki. Stres ürünü döktürür.", 30)
 + card("✂️", "<b>En temiz yol çelik:</b> nane, fesleğen, melisa için <span class='hl'>bir dal kes, suda köklendir.</span>", 30))

t3 = page("ŞEMA", "Üç adımda<br>geçiş", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"><path d="M311 50 L311 610"/><path d="M601 50 L601 610"/></g>
 {sprout(165,215,1.0)}{roots(165,325,.95)}{dirt(165,215,1.15)}
 <g fill="#6B4E35"><circle cx="105" cy="395" r="7"/><circle cx="222" cy="405" r="8"/><circle cx="130" cy="425" r="5"/><circle cx="205" cy="435" r="5"/></g>
 {sprout(456,215,1.0)}
 <path d="M355 245 L557 245 L537 440 L375 440 Z" fill="#CFE2E9" stroke="#7FA7B5" stroke-width="6" stroke-linejoin="round"/>
 {roots(456,215,1.25)}
 <g fill="#8A6A4A"><circle cx="400" cy="425" r="6"/><circle cx="425" cy="430" r="7"/><circle cx="455" cy="428" r="6"/><circle cx="486" cy="431" r="7"/><circle cx="512" cy="425" r="5"/><circle cx="402" cy="345" r="4"/><circle cx="515" cy="335" r="4"/><circle cx="508" cy="382" r="5"/></g>
 <path d="M650 240 L842 240 L842 440 L650 440 Z" fill="#FFF9EE"/><path d="M650 320 L842 320 L842 440 L650 440 Z" fill="#CFE2E9"/><path d="M650 235 L650 440 L842 440 L842 235" fill="none" stroke="#47392C" stroke-width="8" stroke-linejoin="round"/>
 <rect x="640" y="214" width="212" height="18" rx="7" fill="#47392C"/>
 {roots(746,280,.95)}{sprout(746,215,1.0)}{netpot(746,220,.85)}
 <g fill="#FFFFFF" stroke="#7FA7B5" stroke-width="2.5"><circle cx="680" cy="400" r="7"/><circle cx="690" cy="365" r="5"/><circle cx="812" cy="395" r="7"/><circle cx="802" cy="358" r="5"/></g>
 <g font-family="Poppins" text-anchor="middle"><g font-size="28" font-weight="700" fill="#2F5D2D"><text x="165" y="505">1. Çıkar</text><text x="456" y="505">2. Yıka</text><text x="746" y="505">3. Yerleştir</text></g>
  <g font-size="21" font-weight="600" fill="#7A6A52"><text x="165" y="547">toprağı iri iri</text><text x="165" y="577">dök, kökü çekme</text><text x="456" y="547">kovada beklet,</text><text x="456" y="577">nazikçe salla</text><text x="746" y="547">file saksı, hidroton,</text><text x="746" y="577">havalı çözelti</text></g></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Kökün bir kısmı suda, üstü havada kalsın:</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">hava alamayan kök boğulur.</tspan></text>
 </g>
</svg>""", SEMA)

t4 = page("ADIM ADIM", "Kökü<br>böyle yıka",
   card("🚿", "<b>Önce saksıyı sula;</b> nemli toprak kökten daha kolay ayrılır.")
 + card("🪣", "<b>Oda sıcaklığında su dolu kovada beklet,</b> hafifçe salla. Suyu kirlendikçe değiştir.")
 + card("✂️", "<b>Kopuk, kahverengi ve yumuşak kökleri</b> temiz makasla al.")
 + card("🪴", "<b>File saksıya oturt,</b> yıkanmış hidrotonla sabitle. Gövdeyi suya gömme.")
 + card("🧪", "<b>Hafif çözeltiyle başla,</b> birkaç gün <span class='hl'>güçlü ışıktan koru,</span> sonra artır."), SMALL)

t5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("🟤", "<b>Toprağı sisteme sokma:</b> damlatıcıyı ve pompayı tıkar, <span class='hl'>hastalık taşıyabilir.</span>")
 + card("🖐️", "<b>Kökü ovalama, çekiştirme:</b> suyu asıl alan ince kıl kökler hemen kopar.")
 + card("🥀", "<b>İlk günler pörsüme olabilir.</b> Hemen gübre ekleme; loş ve nemli yerde toparlansın.")
 + card("🐛", "<b>Zararlı kontrolü yap:</b> mümkünse ayrı bir kapta 1–2 hafta izle, sonra sisteme al.")
 + card("🍂", "<b>Eski kökün bir kısmı ölebilir;</b> çürüyeni temizle, çözeltiyi havalandır."), SMALL)

t6 = page("ÖZET", "Kısacası…",
   card("🌱", "<b>Genç</b> ve sağlıklı bitki seç.", 33, "26px 36px")
 + card("🚿", "Toprağı <b>nazikçe, tamamen</b> yıka.", 33, "26px 36px")
 + card("🧪", "<b>Hafif çözelti,</b> az ışıkla başla.", 33, "26px 36px")
 + card("✂️", "Olabiliyorsa <span class='hl'>çelikle çoğalt.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Hangi bitkini suya geçirmek isterdin?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:92px">Bamya,<br>pamuğun<br>akrabası 🌼</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">İkisi de <b>ebegümecigiller</b> ailesinden. Açık sarı, bordo göbekli çiçeği <b>hibiskusa</b> benzer ve genelde <span class="hl">tek gün açık kalır.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="margin-top:50px">{flower(300,130,1.55)}{pod(520,235,190,32,0)}{pod(620,235,150,27,0)}</svg>
<div class="card" style="margin-top:50px;padding:40px 44px"><div class="ic">🪣</div><p style="font-size:40px"><b>Topraksız bamya olur mu?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([b1, b2, b3, b4, b5, b6], "gun44/bamya")
    render_post([t1, t2, t3, t4, t5, t6], "gun44/gecis")
    render_story(story, "gun44/hikaye")
