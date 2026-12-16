import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

def card(ic, txt, fs=29, pad="20px 32px"):
    return f'<div class="card" style="padding:{pad}"><div class="ic">{ic}</div><p style="font-size:{fs}px">{txt}</p></div>'

def page(tag, title, body, h2=""):
    return f'<div class="pad" style="padding-top:150px"><span class="tag">{tag}</span><h2 style="{h2}">{title}</h2>{body}</div>'

SMALL = "font-size:60px;margin:22px 0 26px"

def potato(x, y, rx, ry, rot=0, fill="#D9B778", line="#A9824A"):
    """Patates: gövde + birkaç göz."""
    o = f'<g transform="translate({x} {y}) rotate({rot})"><ellipse rx="{rx}" ry="{ry}" fill="{fill}" stroke="{line}" stroke-width="3"/>'
    for a, b in ((-.45, -.25), (.15, -.4), (.5, .15), (-.1, .35)):
        o += f'<path d="M{a*rx-5} {b*ry} q5 5 10 0" stroke="{line}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return o + '</g>'

def plant(x, y, s=1.0):
    """Patates sürgünü: (x,y) gövdenin dibi."""
    o = f'<g transform="translate({x} {y}) scale({s})"><g stroke="#4E8A3C" stroke-width="10" fill="none" stroke-linecap="round"><path d="M0 0 L0 -150"/><path d="M0 -50 C-30 -70 -55 -80 -75 -95"/><path d="M0 -70 C30 -90 55 -100 78 -112"/><path d="M0 -110 C-20 -130 -35 -145 -50 -160"/><path d="M0 -115 C20 -135 35 -150 50 -165"/></g><g fill="#4E8A3C">'
    for cx, cy, r in ((-85,-100,28),(-55,-70,-40),(88,-118,-28),(58,-84,40),(-55,-168,45),(55,-172,-45),(0,-172,90),(-28,-118,20),(30,-128,-20)):
        o += f'<ellipse cx="{cx}" cy="{cy}" rx="32" ry="18" transform="rotate({r} {cx} {cy})"/>'
    return o + '</g></g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ PATATES ----------
p1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ PATATES</span>
<h1 style="margin-top:50px">Patates<br>toprak olmadan<br>büyür mü? 🥔</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Büyür. Şartı toprak değil,<br><span class="hl">karanlık.</span></p>
<svg width="912" height="450" viewBox="0 0 912 450" style="position:absolute;bottom:110px;left:84px">
 {plant(690,205,.98)}
 <path d="M530 205 L850 205 L822 440 L558 440 Z" fill="#5B4A3A"/><rect x="516" y="192" width="348" height="28" rx="10" fill="#47392C"/>
 <g stroke="#E9DFCC" stroke-width="6" fill="none" stroke-linecap="round"><path d="M690 222 L690 300 M690 250 C650 262 630 275 615 300 M690 250 C730 262 755 275 768 300 M690 290 C680 320 675 340 672 360 M690 290 C715 320 730 340 738 366"/></g>
 {potato(612,325,38,27,20)}{potato(772,322,36,26,-20)}{potato(668,384,44,30,5)}{potato(752,390,34,24,-10)}
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="330">Yaprak ışıkta,</text><text x="0" y="372" fill="#7A6A52">yumru karanlıkta →</text></g>
</svg></div>"""

p2 = page("TANIYALIM", "Patates<br>kök değil!", """<p>Patates (<b><i>Solanum tuberosum</i></b>) yerin altında büyür ama yediğimiz kısım <b>kök değil, gövdedir.</b></p><div style="height:30px"></div>"""
 + card("🌱", "<b>Stolon:</b> gövdenin dibinden çıkan, yana uzanan ince yeraltı sürgünü.", 30)
 + card("🥔", "<b>Yumru:</b> <span class='hl'>stolonun ucu şişer,</span> nişasta depolar. İşte patates!", 30)
 + card("👁️", "<b>Göz:</b> üzerindeki çukurlar aslında tomurcuktur; filiz oradan çıkar.", 30)
 + card("🍠", "<b>Tatlı patates</b> ise gerçekten köktür ve başka bir ailedendir.", 30))

p3 = page("ŞEMA", "Yumru<br>nerede oluşur?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 {plant(400,235,1.0)}
 <path d="M190 240 L610 240 L580 620 L220 620 Z" fill="#E9DFCC" stroke="#5B4A3A" stroke-width="12" stroke-linejoin="round"/>
 <g fill="#FFFFFF" stroke="#CBBE9F" stroke-width="2"><circle cx="235" cy="275" r="10"/><circle cx="300" cy="268" r="10"/><circle cx="500" cy="270" r="10"/><circle cx="565" cy="290" r="10"/><circle cx="250" cy="470" r="10"/><circle cx="245" cy="560" r="10"/><circle cx="330" cy="590" r="10"/><circle cx="470" cy="595" r="10"/><circle cx="550" cy="560" r="10"/><circle cx="555" cy="460" r="10"/><circle cx="400" cy="560" r="10"/></g>
 <g stroke="#B08D57" stroke-width="4" fill="none" stroke-linecap="round"><path d="M400 400 C385 450 375 490 360 545 M400 400 C410 450 420 490 440 550 M400 400 C400 450 400 480 402 525 M400 400 C365 440 335 470 305 525 M400 400 C440 440 470 470 500 530"/></g>
 <path d="M400 240 L400 400" stroke="#8FA67C" stroke-width="13" stroke-linecap="round"/>
 <g stroke="#8FA67C" stroke-width="8" fill="none" stroke-linecap="round"><path d="M400 310 C360 310 320 320 290 345"/><path d="M400 310 C440 310 480 320 512 345"/><path d="M400 355 C440 362 465 385 478 420"/></g>
 {potato(268,368,46,32,-25)}{potato(536,368,46,32,25)}{potato(488,446,36,26,40)}
 {potato(400,408,34,26,0,"#B08D57","#7A5F35")}
 <g stroke="#7A6A52" stroke-width="3" fill="none"><path d="M640 330 L470 318"/><path d="M640 410 L586 385"/><path d="M640 500 L490 505"/><path d="M182 412 L362 410"/></g>
 <g font-family="Poppins" font-size="24" font-weight="700"><text x="650" y="328" fill="#4E8A3C">stolon</text><text x="650" y="355" fill="#7A6A52" font-size="20" font-weight="600">yana uzanır</text>
  <text x="650" y="412" fill="#A9824A">yeni yumru</text><text x="650" y="439" fill="#7A6A52" font-size="20" font-weight="600">stolonun ucunda</text>
  <text x="650" y="502" fill="#8A6A3A">kök</text><text x="650" y="529" fill="#7A6A52" font-size="20" font-weight="600">su ve besin alır</text>
  <text x="50" y="412" fill="#7A5F35">tohumluk</text><text x="50" y="438" fill="#7A5F35">yumru</text></g>
 <text x="640" y="130" font-family="Poppins" font-size="24" font-weight="700" fill="#C08A1E">☀ ışık</text>
 <text x="650" y="600" font-family="Poppins" font-size="24" font-weight="700" fill="#47392C">● karanlık</text>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Yumrular ektiğin parçanın üstünde oluşur:</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">gövde uzadıkça üstüne ortam ekle.</tspan></text>
 </g>
</svg>""", "font-size:60px;margin:22px 0 20px")

p4 = page("ADIM ADIM", "Kovada<br>yetiştir",
   card("🥔", "<b>Sertifikalı tohumluk al;</b> market patatesi hastalık taşıyabilir, filizi bastırılmış olabilir.")
 + card("🪣", "<b>Koyu renkli, derin, altı delikli kova:</b> perlit + cocopeat karışımı doldur.")
 + card("📥", "<b>Gözleri yukarı gelecek şekilde dik,</b> filiz uzadıkça <span class='hl'>üstünü ortamla kapat.</span>")
 + card("💧", "<b>Damla ile sula:</b> ortam nemli kalsın, fazla su alttan aksın.")
 + card("🍂", "<b>Yapraklar sararıp kuruyunca</b> hasat et. Taze patates için daha erken yokla."), SMALL)

p5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("☀️", "<b>Işık gören patates yeşerir</b> ve acı, zararlı solanin artar. Belirgin yeşereni yeme!")
 + card("🍳", "<b>Pişirmek solanini yok etmez;</b> patatesi karanlık ve serin yerde sakla.")
 + card("🌡️", "<b>Serin kök ister:</b> kök bölgesi 15–21 °C iken iyi, <b>27 °C civarında yumru bağlamaz.</b>")
 + card("🌊", "<b>Kratky ve DWC'ye uygun değil:</b> suyun içinde kalan yumru çürür.")
 + card("🧪", "<b>Azotu abartma:</b> fazlası bol yaprak yapar, yumruyu geciktirir."), SMALL)

p6 = page("ÖZET", "Kısacası…",
   card("🥔", "Yumru, <b>gövdenin şişmiş ucudur.</b>", 33, "26px 36px")
 + card("🪣", "<b>Derin kova,</b> süzek ortam, damla.", 33, "26px 36px")
 + card("🌑", "Yumru <span class='hl'>hep karanlıkta</span> kalsın.", 33, "26px 36px")
 + card("🌡️", "<b>Serin kök,</b> ölçülü azot.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Kovada patates dener miydin?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: FAYDALI MİKROPLAR ----------
def microbe(x, y, kind, s=1.0):
    if kind == "good":
        return f'<g transform="translate({x} {y}) scale({s})"><rect x="-24" y="-13" width="48" height="26" rx="13" fill="#6FA85B" stroke="#3C6E3A" stroke-width="3"/><circle cx="-7" cy="-2" r="3" fill="#24401F"/><circle cx="7" cy="-2" r="3" fill="#24401F"/><path d="M-6 4 q6 5 12 0" stroke="#24401F" stroke-width="2.5" fill="none" stroke-linecap="round"/></g>'
    return f'<g transform="translate({x} {y}) scale({s})"><g stroke="#A8412F" stroke-width="4" stroke-linecap="round"><path d="M-24 0 L24 0 M0 -24 L0 24 M-17 -17 L17 17 M-17 17 L17 -17"/></g><circle r="16" fill="#D9604A" stroke="#A8412F" stroke-width="3"/><circle cx="-5" cy="-2" r="2.6" fill="#3A120B"/><circle cx="5" cy="-2" r="2.6" fill="#3A120B"/><path d="M-5 7 q5 -5 10 0" stroke="#3A120B" stroke-width="2.5" fill="none" stroke-linecap="round"/></g>'

ROOT = '<g stroke="#C9A877" stroke-width="14" fill="none" stroke-linecap="round"><path d="M0 0 L0 270"/><g stroke-width="8"><path d="M0 60 C-40 90 -65 120 -80 165 M0 60 C40 90 65 120 80 165 M0 140 C-30 170 -50 200 -58 245 M0 140 C30 170 50 200 58 245"/></g></g>'

m1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">FAYDALI MİKROPLAR</span>
<h1 style="margin-top:50px">Her mikrop<br>düşman değil 🦠</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Bazıları <span class="hl">kökün koruması</span> olur.</p>
<svg width="912" height="430" viewBox="0 0 912 430" style="position:absolute;bottom:115px;left:84px">
 <g transform="translate(660 75) scale(1.15)">{ROOT}</g>
 <path d="M660 80 L660 30" stroke="#4E8A3C" stroke-width="16" stroke-linecap="round"/><g fill="#4E8A3C"><ellipse cx="615" cy="25" rx="46" ry="20" transform="rotate(20 615 25)"/><ellipse cx="705" cy="25" rx="46" ry="20" transform="rotate(-20 705 25)"/></g>
 {microbe(620,150,"good")}{microbe(706,160,"good")}{microbe(565,225,"good")}{microbe(757,230,"good")}{microbe(660,250,"good")}{microbe(608,330,"good")}{microbe(716,330,"good")}{microbe(660,385,"good")}
 {microbe(480,160,"bad",1.1)}{microbe(850,150,"bad",1.1)}{microbe(480,340,"bad",1.1)}{microbe(860,350,"bad",1.1)}
 <g font-family="Poppins" font-size="30" font-weight="700"><text x="0" y="215" fill="#3C6E3A">Yeşiller: koruyucu</text><text x="0" y="262" fill="#A8412F">Kırmızılar: hastalık</text></g>
</svg></div>"""

m2 = page("KİMLER VAR?", "Kökün<br>küçük ortakları", """<p>Satılan ürünlerde en sık göreceğin isimler:</p><div style="height:26px"></div>"""
 + card("🍄", "<b><i>Trichoderma</i>:</b> faydalı bir mantar. Zararlı mantarlarla <b>yer ve besin için yarışır,</b> bazılarına saldırır.", 30)
 + card("🦠", "<b><i>Bacillus</i>:</b> bakteri. Kök çevresine yerleşir, bazı hastalık etkenlerini baskılayan maddeler salgılar.", 30)
 + card("🤝", "<b>Mikoriza:</b> köklerle ortak yaşayan mantar. Toprakta çok değerli, ama <span class='hl'>fosforu bol çözeltide</span> etkisi genelde azalır.", 30))

m3 = page("ŞEMA", "Nasıl<br>koruyorlar?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M456 50 L456 610" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <g transform="translate(238 100) scale(1.2)">{ROOT}</g>
 {microbe(195,185,"bad",1.1)}{microbe(285,200,"bad",1.1)}{microbe(135,270,"bad",1.1)}{microbe(340,285,"bad",1.1)}{microbe(238,310,"bad",1.1)}{microbe(172,375,"bad",1.1)}{microbe(310,385,"bad",1.1)}
 <g transform="translate(674 100) scale(1.2)">{ROOT}</g>
 {microbe(630,180,"good",1.1)}{microbe(722,190,"good",1.1)}{microbe(577,265,"good",1.1)}{microbe(772,270,"good",1.1)}{microbe(674,290,"good",1.1)}{microbe(612,375,"good",1.1)}{microbe(738,375,"good",1.1)}
 {microbe(520,150,"bad",1.1)}{microbe(840,180,"bad",1.1)}{microbe(515,400,"bad",1.1)}{microbe(845,410,"bad",1.1)}
 <g font-family="Poppins" text-anchor="middle"><text x="238" y="510" font-size="30" font-weight="700" fill="#C0392B">✘ Kök boşsa</text><text x="238" y="550" font-size="22" font-weight="600" fill="#7A6A52">hastalık etkeni kolayca</text><text x="238" y="582" font-size="22" font-weight="600" fill="#7A6A52">yerleşir</text>
 <text x="674" y="510" font-size="30" font-weight="700" fill="#2F5D2D">✔ Yer doluysa</text><text x="674" y="550" font-size="22" font-weight="600" fill="#7A6A52">zararlıya yer ve besin</text><text x="674" y="582" font-size="22" font-weight="600" fill="#7A6A52">az kalır</text></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Riski azaltırlar, sıfırlamazlar:</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">önce onların yerleşmesi gerekir.</tspan></text>
 </g>
</svg>""", "font-size:60px;margin:22px 0 20px")

m4 = page("ADIM ADIM", "Nasıl<br>kullanılır?",
   card("🧼", "<b>Önce temizlik:</b> sistemi yıka, dezenfekte et, iyice durula.")
 + card("🏷️", "<b>Doğru ürünü seç:</b> ruhsatlı olsun; etikette bitkin ve <span class='hl'>su kültüründe kullanımı</span> yazsın.")
 + card("🌱", "<b>Erken başla:</b> fide döneminde, kök sağlıklıyken ver.")
 + card("🥄", "<b>Dozu etiketten al,</b> karıştırdığını bekletmeden kullan.")
 + card("🔁", "<b>Tekrarla:</b> çoğu ürün aralıklarla yeniden uygulanır; sıklığı etikette yazar."), SMALL)

m5 = page("İPUCU &amp; HATALAR", "Boşa<br>harcama",
   card("🚫", "<b>Hidrojen peroksit ve klorla birlikte kullanma:</b> <span class='hl'>faydalıyı da öldürür.</span>")
 + card("🚑", "<b>İlaç gibi bekleme:</b> koruyucudur, çürümüş kökü geri getirmez.")
 + card("📅", "<b>Canlı üründür:</b> son kullanma tarihine bak, serin ve kuru yerde sakla.")
 + card("🌡️", "<b>Temel bakım şart:</b> ılık, havasız çözeltiyi mikrop tek başına kurtarmaz.")
 + card("🍬", "<b>Depoya şeker, pekmez atma:</b> zararlıları da besler, oksijeni tüketir."), SMALL)

m6 = page("ÖZET", "Kısacası…",
   card("🛡️", "<b>Tedavi değil,</b> koruma.", 33, "26px 36px")
 + card("🌱", "<b>Erken</b> ve sağlıklı köke ver.", 33, "26px 36px")
 + card("🚫", "<b>Peroksit ve klorla</b> karıştırma.", 33, "26px 36px")
 + card("💧", "Önce <span class='hl'>temiz, serin, havalı su.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Hiç faydalı mikrop kullandın mı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:92px">Patates<br>bir kök<br>değildir 🥔</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Yediğimiz yumru, yeraltı sürgününün <span class="hl">şişmiş ucu</span>, yani <b>gövdedir</b>. Üzerindeki “gözler” de birer <b>tomurcuktur</b>; filiz oradan çıkar.</p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🪣</div><p style="font-size:40px"><b>Topraksız patates olur mu?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([p1, p2, p3, p4, p5, p6], "gun43/patates")
    render_post([m1, m2, m3, m4, m5, m6], "gun43/mikrop")
    render_story(story, "gun43/hikaye")
