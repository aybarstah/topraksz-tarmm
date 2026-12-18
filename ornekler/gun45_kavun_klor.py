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
_mid = [0]
def melon(x, y, rx=60, ry=52):
    """Ağ dokulu kavun."""
    _mid[0] += 1; i = _mid[0]
    net = "".join(f'<path d="M{x-rx+k} {y-ry} L{x-rx+k+70} {y+ry}" /><path d="M{x+rx-k} {y-ry} L{x+rx-k-70} {y+ry}" />' for k in range(-60, 2*rx+60, 22))
    return f'''<clipPath id="m{i}"><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"/></clipPath>
 <ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#D7B864" stroke="#9C7E33" stroke-width="3"/>
 <g clip-path="url(#m{i})" stroke="#F1E3B0" stroke-width="3" fill="none">{net}</g>
 <ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#9C7E33" stroke-width="3"/>'''

def yflower(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    for a in range(0, 360, 72):
        o += f'<ellipse cx="0" cy="-24" rx="17" ry="25" fill="#F5C93B" stroke="#D3A21E" stroke-width="2.5" transform="rotate({a})"/>'
    return o + '<circle r="11" fill="#E2A817"/></g>'

def mleaf(x, y, rot=0, s=1.0):
    """Yuvarlakça, hafif loplu kavun yaprağı."""
    o = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" fill="#4E8A3C">'
    for a in (-55, 0, 55):
        o += f'<ellipse cx="0" cy="-38" rx="30" ry="38" transform="rotate({a})"/>'
    return o + '<circle cy="-18" r="26"/></g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ KAVUN ----------
k1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ KAVUN</span>
<h1 style="margin-top:50px">Kavun<br>havada da<br>yetişir! 🍈</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Serada <span class="hl">ipe sarılır,</span><br>meyvesi fileye oturur.</p>
<svg width="912" height="560" viewBox="0 0 912 560" style="position:absolute;bottom:100px;left:84px">
 <path d="M690 0 L690 420" stroke="#B59A6E" stroke-width="4"/>
 <path d="M690 420 C670 380 712 350 690 310 C668 270 712 240 690 200 C668 160 712 130 690 90 C680 70 690 40 690 25" stroke="#6C8F4A" stroke-width="12" fill="none" stroke-linecap="round"/>
 {mleaf(640,330,-60,.9)}{mleaf(742,250,60,.9)}{mleaf(642,160,-55,.8)}{mleaf(738,80,50,.7)}
 <path d="M700 210 C740 220 770 240 790 262" stroke="#6C8F4A" stroke-width="7" fill="none"/>
 <path d="M790 262 L790 300" stroke="#B59A6E" stroke-width="3"/>
 {melon(790,345,56,50)}
 <g stroke="#7A6A52" stroke-width="2.5" fill="none"><path d="M736 330 Q790 300 844 330 M734 352 Q790 400 846 352 M760 300 L760 392 M790 296 L790 398 M820 300 L820 392"/></g>
 {yflower(612,232,.9)}
 <path d="M585 420 L795 420 L775 530 L605 530 Z" fill="#5B4A3A"/><rect x="571" y="407" width="238" height="28" rx="10" fill="#47392C"/>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="420">Sıcak + bol ışık +</text><text x="0" y="462">ip + file torba</text><text x="0" y="504" fill="#7A6A52" font-size="26">= dikey kavun</text></g>
</svg></div>"""

k2 = page("TANIYALIM", "Salatalığın<br>kuzeni", """<p>Kavun (<b><i>Cucumis melo</i></b>), <b>kabakgiller</b> ailesindendir ve salatalıkla <b>aynı cinstir</b> (<i>Cucumis</i>). Karpuz ise ayrı bir cins.</p><div style="height:30px"></div>"""
 + card("☀️", "<b>Sıcak mevsim bitkisi:</b> bol ışık ve ılık kök ister, soğukta büyümesi durur.", 30)
 + card("🌀", "<b>Sülükleriyle tutunur:</b> serada tek gövde halinde <span class='hl'>ipe sarılarak</span> yukarı büyütülür.", 30)
 + card("🌼", "<b>Sarı çiçekler:</b> erkek çiçekler ve arkasında minik kavun taşıyan meyve çiçekleri.", 30)
 + card("🍈", "<b>Tipler:</b> kokulu yazlık kavunlar ve Kırkağaç gibi uzun saklanan kışlık kavunlar.", 30))

k3 = page("ŞEMA", "Hangi çiçek<br>kavun verir?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M456 50 L456 610" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <path d="M238 440 L238 250" stroke="#6C8F4A" stroke-width="9" stroke-linecap="round"/>
 {yflower(238,200,2.1)}
 <path d="M680 440 L680 330" stroke="#6C8F4A" stroke-width="10" stroke-linecap="round"/>
 <ellipse cx="680" cy="300" rx="30" ry="40" fill="#9DBF6A" stroke="#4E7F33" stroke-width="3"/>
 <g stroke="#E9F3D8" stroke-width="2"><path d="M662 285 L668 280 M694 290 L700 285 M670 315 L676 310 M688 320 L694 315 M680 272 L686 267"/></g>
 {yflower(680,215,2.1)}
 <path d="M770 300 L725 300" stroke="#7A6A52" stroke-width="3"/>
 <text x="778" y="296" font-family="Poppins" font-size="22" font-weight="700" fill="#4E7F33">minik</text><text x="778" y="322" font-family="Poppins" font-size="22" font-weight="700" fill="#4E7F33">kavun</text>
 <path d="M320 140 C390 80 520 80 600 140" stroke="#A8851E" stroke-width="5" fill="none" stroke-dasharray="10 10"/>
 <path d="M585 118 L605 145 L572 148" stroke="#A8851E" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 <text x="460" y="70" text-anchor="middle" font-family="Poppins" font-size="24" font-weight="700" fill="#A8851E">polen: arı ya da fırça</text>
 <g font-family="Poppins" text-anchor="middle"><g font-size="30" font-weight="700"><text x="238" y="505" fill="#7A6A52">Erkek çiçek</text><text x="680" y="505" fill="#2F5D2D">Meyve çiçeği</text></g>
  <g font-size="22" font-weight="600" fill="#7A6A52"><text x="238" y="547">ince sap, arkası boş</text><text x="238" y="577">genelde önce açar</text><text x="680" y="547">arkasında minik kavun</text><text x="680" y="577">tozlanmazsa sararıp düşer</text></g></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Kavun poleni ağır ve yapışkandır, rüzgârla gitmez:</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">içeride arı yoksa sabah fırçayla sen taşı.</tspan></text>
 </g>
</svg>""", SEMA)

k4 = page("ADIM ADIM", "Serada<br>dikey kavun",
   card("🪣", "<b>Geniş kök alanı:</b> Hollanda kovası ya da damla + cocopeat/perlit iyi gider.")
 + card("🧵", "<b>Tek gövde, ipe sar:</b> büyüdükçe gövdeyi ipin etrafına dola.")
 + card("✂️", "<b>Alttaki ilk yan dalları temizle;</b> meyveler genelde <span class='hl'>yan dallarda</span> tutar.")
 + card("🍈", "<b>Meyve tutan yan dalın ucunu</b> meyvenin 1–2 yaprak ötesinden al.")
 + card("🧺", "<b>Meyve irileşince file torbaya oturt,</b> torbayı ipe bağla; sap yükü taşımasın."), SMALL)

k5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("⚖️", "<b>Her meyveyi bırakma:</b> bitki başına birkaç meyve kalsın; çok olursa <span class='hl'>küçük ve az tatlı</span> olur.")
 + card("👃", "<b>Hasat:</b> kokulu tiplerde koku artar, sap dibinde çatlak oluşup kolayca ayrılır.")
 + card("🚫", "<b>Erken koparma:</b> kavun daldan koptuktan sonra <b>şekerlenmez,</b> sadece yumuşar.")
 + card("💧", "<b>Sulamayı düzenli tut;</b> ani değişim meyvede çatlamaya yol açabilir.")
 + card("🍂", "<b>Külleme ve kırmızı örümcek</b> sık görülür; yaprak altlarını kontrol et."), SMALL)

k6 = page("ÖZET", "Kısacası…",
   card("☀️", "<b>Sıcak</b> ve bol ışık. Asıl sezonu yaz.", 33, "26px 36px")
 + card("🧵", "<b>Tek gövde,</b> ipe sar, yan dalı kısalt.", 33, "26px 36px")
 + card("🐝", "Arı yoksa <b>elle tozla.</b>", 33, "26px 36px")
 + card("👃", "<span class='hl'>Olgunlaşınca</span> topla, erken koparma.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Kavunu mu seversin, karpuzu mu?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: MUSLUK SUYUNDA KLOR ----------
def faucet(x, y, s=1.0):
    return f'''<g transform="translate({x} {y}) scale({s})">
 <rect x="-110" y="-30" width="40" height="70" rx="8" fill="#9AA5AB"/>
 <path d="M-70 -10 L20 -10 Q50 -10 50 20 L50 45 L25 45 L25 25 Q25 15 15 15 L-70 15 Z" fill="#B7C1C6" stroke="#7E8A90" stroke-width="3"/>
 <rect x="-35" y="-38" width="16" height="28" fill="#7E8A90"/><rect x="-60" y="-48" width="66" height="14" rx="7" fill="#7E8A90"/>
 <path d="M37 60 C30 74 30 82 37 86 C44 82 44 74 37 60 Z" fill="#8EC3D6"/></g>'''

c1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">MUSLUK SUYU</span>
<h1 style="margin-top:50px">Suyu<br>bekletmek<br>işe yarar mı? 🚰</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Klorda çoğu zaman evet,<br><span class="hl">kloraminde hayır.</span></p>
<svg width="912" height="400" viewBox="0 0 912 400" style="position:absolute;bottom:115px;left:84px">
 {faucet(160,90,1.4)}
 <path d="M100 250 L320 250 L300 390 L120 390 Z" fill="#CFE2E9" stroke="#7FA7B5" stroke-width="5"/>
 <g fill="#FFFFFF" stroke="#7FA7B5" stroke-width="2.5"><circle cx="170" cy="300" r="7"/><circle cx="230" cy="280" r="5"/><circle cx="260" cy="320" r="6"/></g>
 <g font-family="Poppins" font-weight="800"><text x="400" y="190" font-size="40" fill="#2F5D2D">Cl₂</text><text x="400" y="235" font-size="24" fill="#7A6A52">klor: uçar</text>
  <path d="M470 175 C500 130 520 110 540 80" stroke="#3C6E3A" stroke-width="6" fill="none" stroke-dasharray="8 10"/><path d="M522 82 L542 76 L544 98" stroke="#3C6E3A" stroke-width="6" fill="none" stroke-linecap="round"/>
  <text x="640" y="320" font-size="40" fill="#B5543A">NH₂Cl</text><text x="640" y="365" font-size="24" fill="#7A6A52">kloramin: kalır</text>
  <path d="M600 300 L360 300" stroke="#B5543A" stroke-width="6" stroke-dasharray="8 10"/></g>
</svg></div>"""

c2 = page("TANIYALIM", "Şebeke suyu<br>neden klorlu?", """<p>Şebeke suyu mikroplara karşı <b>dezenfekte edilir.</b> Bunun için çoğu zaman klor kullanılır.</p><div style="height:30px"></div>"""
 + card("💨", "<b>Serbest klor:</b> uçucudur; açık kapta zamanla havaya karışır.", 30)
 + card("🔗", "<b>Kloramin:</b> klor + amonyak. Daha kalıcıdır, <span class='hl'>bazı şebekelerde</span> kullanılır.", 30)
 + card("🌱", "<b>Bitkiye etkisi:</b> şebekedeki düşük düzey çoğu zaman doğrudan zarar vermez.", 30)
 + card("🐟", "<b>Asıl risk:</b> akuaponikteki balıklar ve faydalı mikroplar. Klor ikisine de zararlıdır.", 30))

def row(y, name, a, b):
    col = {"✔": "#2F5D2D", "✘": "#C0392B", "~": "#A8851E"}
    def cell(cx, v):
        sym, txt = v
        return (f'<text x="{cx}" y="{y+6}" text-anchor="middle" font-size="44" font-weight="800" fill="{col[sym]}">{sym if sym!="~" else "≈"}</text>'
                f'<text x="{cx}" y="{y+42}" text-anchor="middle" font-size="20" font-weight="600" fill="#7A6A52">{txt}</text>')
    return f'<text x="50" y="{y+18}" font-size="26" font-weight="700" fill="#2E3B2A">{name}</text>' + cell(590, a) + cell(780, b)

c3 = page("ŞEMA", "Hangisi neyle<br>gider?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins">
 <text x="590" y="75" text-anchor="middle" font-size="30" font-weight="800" fill="#2F5D2D">Klor</text>
 <text x="780" y="75" text-anchor="middle" font-size="30" font-weight="800" fill="#B5543A">Kloramin</text>
 <g stroke="#E3D3B8" stroke-width="3"><path d="M40 105 L872 105"/><path d="M40 235 L872 235"/><path d="M40 365 L872 365"/><path d="M40 495 L872 495"/></g>
 {row(160, "🪣 Açık kapta bekletme", ("✔", "yavaş azalır"), ("✘", "pek azalmaz"))}
 {row(290, "🫧 Hava taşıyla karıştırma", ("✔", "hızlandırır"), ("✘", "pek etkisiz"))}
 {row(420, "⚫ Aktif karbon filtre", ("✔", "iyi tutar"), ("~", "uzun temas ister"))}
 {row(550, "🍋 C vitamini (askorbik asit)", ("✔", "nötrler"), ("✔", "nötrler"))}
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Önce hangisinin sende olduğunu öğren:</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">su idarene sor ya da klor testiyle ölç.</tspan></text>
 </g>
</svg>""", SEMA)

c4 = page("ADIM ADIM", "Sende hangisi<br>var?",
   card("☎️", "<b>Su idaresine sor:</b> dezenfeksiyonda klor mu, kloramin mi kullanılıyor?")
 + card("🧫", "<b>Klor testi yap:</b> havuz ya da akvaryum için satılan, serbest ve toplam klor ölçen kitler.")
 + card("📟", "<b>EC/TDS ölçer klor göstermez;</b> bunu onunla anlayamazsın.")
 + card("🪣", "<b>Bekletme testi:</b> bir gün açık kapta beklet, yeniden ölç. <span class='hl'>Düşmüyorsa kloramin</span> olabilir.")
 + card("🧪", "<b>Önce suyu hazırla,</b> sonra gübreyi ekle; EC ve pH'ı en son ölç."), SMALL)

c5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("🐟", "<b>Akuaponikte musluk suyunu direkt ekleme;</b> akvaryum su hazırlayıcısı kullan.")
 + card("🦠", "<b>Faydalı mikrop kullanıyorsan</b> klorlu suyla aynı anda verme.")
 + card("🔥", "<b>Kaynatmaya gerek yok:</b> su azalır, içindeki diğer tuzlar <span class='hl'>yoğunlaşır.</span>")
 + card("🍋", "<b>C vitamininden az miktar yeter;</b> fazlası pH'ı düşürür, sonra ölç.")
 + card("💧", "<b>Ters ozmoz cihazında</b> karbon ön filtre klorü tutar; filtreleri zamanında değiştir."), SMALL)

c6 = page("ÖZET", "Kısacası…",
   card("💨", "<b>Klor:</b> bekletince, havalandırınca azalır.", 33, "26px 36px")
 + card("🔗", "<b>Kloramin:</b> karbon ya da C vitamini.", 33, "26px 36px")
 + card("🐟", "Balık ya da mikrop varsa <b>mutlaka</b> temizle.", 33, "26px 36px")
 + card("🧫", "<span class='hl'>Tahmin etme,</span> test et.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sen musluk suyunu bekletiyor musun?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:92px">Kavun ile<br>salatalık<br>aynı cins 🍈</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Kavun <b><i>Cucumis melo</i></b>, salatalık <b><i>Cucumis sativus</i></b>. İkisi de <b>kabakgiller</b> ailesinden. Karpuz ise <span class="hl">ayrı bir cins.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="margin-top:50px">{melon(330,130,110,95)}
 <g transform="translate(620 130) rotate(-25)"><rect x="-120" y="-34" width="240" height="68" rx="34" fill="#4E8A3C" stroke="#2F5D2D" stroke-width="3"/><g fill="#A9C57E"><circle cx="-70" cy="-8" r="5"/><circle cx="-20" cy="10" r="5"/><circle cx="30" cy="-10" r="5"/><circle cx="80" cy="8" r="5"/></g></g></svg>
<div class="card" style="margin-top:50px;padding:40px 44px"><div class="ic">🧵</div><p style="font-size:40px"><b>Kavun topraksız yetişir mi?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([k1, k2, k3, k4, k5, k6], "gun45/kavun")
    render_post([c1, c2, c3, c4, c5, c6], "gun45/klor")
    render_story(story, "gun45/hikaye")
