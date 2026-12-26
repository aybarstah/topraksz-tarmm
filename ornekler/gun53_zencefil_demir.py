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
def knob(cx, cy, rx, ry, rot=0):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})" fill="#E9C98E" stroke="#B08850" stroke-width="5"/>'

def eye(cx, cy, r=11, sprout=False):
    o = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#E7A9A0" stroke="#B5543A" stroke-width="3"/>'
    if sprout:
        o += f'<path d="M{cx} {cy-r} q-4 -40 6 -70" stroke="#6FA85E" stroke-width="9" fill="none" stroke-linecap="round"/>'
        o += f'<path d="M{cx+6} {cy-r-70} q-26 -30 -12 -64 q26 24 12 64 Z" fill="#8DBA6E"/>'
    return o

def rhizome(x, y, s=1.0, eyes=True, sprouts=False, cuts=False):
    """Zencefil rizomu: yatay, boğumlu, parmak parmak."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    # kökçükler
    o += '<g stroke="#D9C9A3" stroke-width="4" fill="none" stroke-linecap="round">'
    for dx in (-150, -80, -10, 60, 130):
        o += f'<path d="M{dx} 30 q-8 30 -2 60"/><path d="M{dx+15} 30 q12 26 20 50"/>'
    o += '</g>'
    o += knob(-120, 0, 80, 42, -8) + knob(0, 6, 85, 45, 4) + knob(115, -4, 75, 40, 10)
    o += knob(-60, -48, 40, 30, -50) + knob(60, -46, 38, 28, 45) + knob(165, -50, 34, 26, 30)
    # boğum çizgileri
    o += '<g stroke="#B08850" stroke-width="3" fill="none">'
    for dx in (-160, -95, -30, 35, 95, 150):
        o += f'<path d="M{dx} -28 q-8 28 0 56"/>'
    o += '</g>'
    if eyes:
        o += eye(-62, -74, 11, sprouts) + eye(62, -70, 11, sprouts) + eye(168, -72, 10, False)
    if cuts:
        o += '<g stroke="#2F5D2D" stroke-width="5" stroke-dasharray="10 9"><path d="M-10 -100 L-10 70"/><path d="M118 -100 L118 70"/></g>'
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

def plant(x, y, mode):
    """mode: 'fe' -> üst/genç yapraklar damar arası sarı; 'n' -> alt/yaşlı yapraklar sarı."""
    G, Y, PY = "#5E9E4E", "#E6CF5A", "#EBDD7A"
    o = f'<g transform="translate({x} {y})">'
    o += '<path d="M0 0 L0 -430" stroke="#5E8E46" stroke-width="12" stroke-linecap="round"/>'
    # alttan üste: (yükseklik, yön)
    levels = [(-60, 1), (-60, -1), (-150, 1), (-150, -1), (-240, 1), (-240, -1), (-330, 1), (-330, -1)]
    for i, (yy, d) in enumerate(levels):
        old = i < 2
        young = i >= 6
        ang = 62 * d if i < 6 else 35 * d
        sc = 1.0 if i < 6 else 0.8
        if mode == "fe" and young:
            o += leaf(0, yy, ang, sc, inter="#F1E7A0")
        elif mode == "fe" and i >= 4:
            o += leaf(0, yy, ang, sc, inter=PY)
        elif mode == "n" and old:
            o += leaf(0, yy, ang, sc, base=Y, vein="#B59A3C", w=3.5)
        elif mode == "n" and i < 4:
            o += leaf(0, yy, ang, sc, base="#B9C964", vein="#7FA06A")
        else:
            o += leaf(0, yy, ang, sc, base=G)
    # tepe tomurcuğu
    if mode == "fe":
        o += leaf(0, -425, 0, 0.55, inter="#F6F0C8")
    else:
        o += leaf(0, -425, 0, 0.55, base=G)
    return o + '</g>'

def bottle(x, y, s=1.0, dark=True):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    fill = "#4A4A4A" if dark else "#D7EEF2"
    o += f'<rect x="0" y="40" width="140" height="190" rx="22" fill="{fill}" stroke="#7A6A52" stroke-width="5"/>'
    o += '<rect x="35" y="10" width="70" height="36" rx="8" fill="#B59A6E" stroke="#7A6A52" stroke-width="4"/>'
    if not dark:
        o += '<path d="M8 120 L132 120 L132 210 Q132 222 120 222 L20 222 Q8 222 8 210 Z" fill="#C7D9A8"/>'
    return o + '</g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ ZENCEFİL ----------
z1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ ZENCEFİL</span>
<h1 style="margin-top:50px">Marketteki<br>zencefil<br>filizlenir mi?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Evet, doğru parçayı seçersen<br><span class="hl">topraksız</span> da yetişir.</p>
<svg width="912" height="430" viewBox="0 0 912 430" style="position:absolute;bottom:120px;left:84px">
 {rhizome(456, 290, 1.35, True, True)}
</svg></div>"""

z2 = page("TANIYALIM", "Zencefil<br>nedir?", """<p><b><i>Zingiber officinale</i></b>, <b>zencefilgiller</b> ailesindendir; zerdeçal ve kakule ile akrabadır.</p><div style="height:30px"></div>"""
 + card("🫚", "<b>Yediğimiz kısım kök değildir:</b> toprak altında yatay büyüyen bir gövdedir, yani <span class='hl'>rizom</span>.", 30)
 + card("👁️", "<b>Gözleri var:</b> rizomun üstündeki küçük tomurcuklardan yeni filizler çıkar.", 30)
 + card("🌱", "<b>Tohumla değil parçayla:</b> kültürde genellikle tohum vermez; rizom parçalarıyla çoğaltılır.", 30)
 + card("🌴", "<b>Tropik bitkidir:</b> ılık ve nemli ortam sever, soğuğa ve dona dayanmaz.", 30))

z3 = page("ŞEMA", "Hangi parçayı<br>dikmeli?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 {rhizome(456, 250, 1.45, True, False, True)}
 <g font-family="Poppins" font-weight="700" fill="#B5543A" font-size="26" text-anchor="middle">
  <path d="M340 70 L360 128" stroke="#B5543A" stroke-width="4"/><text x="320" y="60">göz (tomurcuk)</text>
 </g>
 <g font-family="Poppins" font-size="24" font-weight="700" fill="#2F5D2D" text-anchor="middle"><text x="456" y="420">kesik çizgilerden bölebilirsin</text></g>
 <g transform="translate(0 0)">
  <rect x="70" y="460" width="360" height="160" rx="22" fill="#EEF3DC"/>
  <rect x="482" y="460" width="360" height="160" rx="22" fill="#F6E1DA"/>
  <g font-family="Poppins" text-anchor="middle">
   <text x="250" y="510" font-size="30" font-weight="800" fill="#2F5D2D">✓ İyi parça</text>
   <text x="250" y="552" font-size="23" font-weight="600" fill="#2E3B2A">dolgun, parlak kabuk</text>
   <text x="250" y="588" font-size="23" font-weight="600" fill="#2E3B2A">en az 1–2 belirgin göz</text>
   <text x="662" y="510" font-size="30" font-weight="800" fill="#B5543A">✗ Kötü parça</text>
   <text x="662" y="552" font-size="23" font-weight="600" fill="#2E3B2A">buruşuk, kuru, yumuşak</text>
   <text x="662" y="588" font-size="23" font-weight="600" fill="#2E3B2A">küflü ya da gözsüz</text>
  </g>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Böldüğün parçaların kesik yüzünü 1–2 gün</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">kurut; kabuk bağlayınca çürüme riski azalır.</tspan></text>
 </g>
</svg>""", SEMA)

z4 = page("ADIM ADIM", "Topraksız<br>yetiştirme",
   card("🛒", "<b>Parçayı seç:</b> bazı market zencefilleri filizlenmeyi geciktiren işlem görmüş olabilir; organik ya da tohumluk rizom daha güvenlidir.")
 + card("💧", "<b>Bir gece ılık suda beklet,</b> sonra gözler yukarı bakacak şekilde ortama yatır; üstünü ince örtmen yeter.")
 + card("🪴", "<b>Sistem:</b> geniş, yayvan kap + perlit ya da cocopeat-perlit karışımı, damla veya gel-git. Rizom yana doğru büyür.")
 + card("⏳", "<b>Sabırlı ol:</b> filizlenme haftalar sürebilir. Bu sürede ortamı ılık ve hafif nemli tut, sırılsıklam etme.")
 + card("☀️", "<b>Işık:</b> parlak ama dolaylı ışık sever; kışın içeride LED ile ılık bir köşe en iyisidir."), SMALL)

z5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("🫧", "<b>Rizomu suya batırma:</b> DWC'de ya da sürekli ıslak ortamda rizom çürür. Yalnızca kökler suya ulaşsın.")
 + card("🥶", "<b>Soğuk en büyük düşman:</b> soğuk ortamda filizlenme durur, bitki büyümez.")
 + card("📅", "<b>Uzun sezon:</b> olgun zencefil için çoğu zaman <b>8–10 ay</b> gerekir. Pembe uçlu <b>genç zencefil</b> daha erken toplanabilir.")
 + card("🍂", "<b>Yapraklar sararırsa</b> her zaman hastalık değildir; serin ve kısa günlerde bitki dinlenmeye geçer, olgun hasat zamanı gelir.")
 + card("✂️", "<b>Kısmi hasat:</b> kenardaki bir parçayı kesip gerisini büyümeye bırakabilirsin."), SMALL)

z6 = page("ÖZET", "Kısacası…",
   card("🫚", "Zencefil <b>kök değil,</b> rizom.", 33, "26px 36px")
 + card("👁️", "Parçada <b>göz olsun.</b>", 33, "26px 36px")
 + card("🪴", "Süzek ortam, <b>ıslak değil.</b>", 33, "26px 36px")
 + card("🌴", "Ilık + <span class='hl'>sabır.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Hiç zencefil filizlendirdin mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: DEMİR EKSİKLİĞİ ----------
d1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">BESİN</span>
<h1 style="margin-top:50px">Yeni yapraklar<br>neden sarı?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Damarlar yeşil kalıyorsa<br>şüpheli: <span class="hl">demir eksikliği</span>.</p>
<svg width="912" height="470" viewBox="0 0 912 470" style="position:absolute;bottom:110px;left:84px">
 {leaf(250, 440, 0, 2.6, inter="#F1E7A0")}
 <path d="M440 260 L560 260" stroke="#3C6E3A" stroke-width="8" stroke-linecap="round"/><path d="M540 238 L565 260 L540 282" stroke="#3C6E3A" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 {leaf(720, 440, 0, 2.6)}
</svg></div>"""

d2 = page("TANIYALIM", "Demir ne<br>işe yarar?", """<p>Demir, bitkinin <b>klorofil yapımında</b> görev alır. Klorofilin içinde yer almaz ama o olmadan yaprak yeşeremez.</p><div style="height:30px"></div>"""
 + card("🐌", "<b>Bitki içinde az hareketlidir:</b> yaşlı yapraktaki demir gence taşınamaz. Bu yüzden belirti <span class='hl'>önce genç yapraklarda</span> çıkar.", 30)
 + card("🍃", "<b>Görünüm:</b> damarlar yeşil kalır, damar araları sararır. İleride yaprak neredeyse beyaza döner.", 30)
 + card("🧪", "<b>Çoğu zaman suçlu demir değil:</b> çözeltide demir olsa bile bitki onu alamıyor olabilir.", 30))

d3 = page("ŞEMA", "Sararma<br>nereden başladı?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M456 50 L456 610" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {plant(238, 520, "fe")}
 {plant(674, 520, "n")}
 <g font-family="Poppins" text-anchor="middle"><g font-size="29" font-weight="800"><text x="238" y="570" fill="#2F5D2D">Üstte, genç yaprakta</text><text x="674" y="570" fill="#B5543A">Altta, yaşlı yaprakta</text></g>
  <g font-size="22" font-weight="600" fill="#7A6A52"><text x="238" y="606">damar arası sarı → demir?</text><text x="674" y="606">azot ya da magnezyum?</text></g></g>
 <g font-family="Poppins" font-size="27" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">Mangan eksikliği de genç yapraklarda benzer görünür.</text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Teşhisi sararmanın yeriyle başlat, sonra pH'ı ölç.</tspan></text>
 </g>
</svg>""", SEMA)

d4 = page("NEDENLER", "Bitki demiri<br>neden alamaz?",
   card("📈", "<b>Yüksek pH:</b> en sık neden. pH yükseldikçe demir çözünürlüğünü yitirir ve alınamaz hale gelir.")
 + card("🥶", "<b>Soğuk ya da hasta kök:</b> soğuk çözelti, oksijensizlik ve kök çürümesi demir alımını zayıflatır.")
 + card("🔦", "<b>Işık alan depo:</b> yaygın demir şelatı EDTA ışıkta bozulabilir. Şeffaf depo hem yosun hem demir kaybı demek.")
 + card("🧷", "<b>Yanlış şelat:</b> EDTA yaklaşık pH 6,5'e, DTPA 7,5'e kadar iyi çalışır; EDDHA daha yüksek pH'ta da dayanır.")
 + card("⚖️", "<b>Dengesiz çözelti:</b> fazla fosfor ya da fazla mangan, bakır, çinko demir alımını zorlaştırabilir."), SMALL)

d5 = page("ÇÖZÜM", "Ne yapmalı?",
   card("📏", "<b>Önce pH'ı ölç:</b> çoğu bitki için 5,5–6,5 aralığına çek. Çoğu zaman tek başına bu yeter.")
 + card("🌑", "<b>Depoyu karart:</b> ışık geçirmez, koyu renkli depo ve kapak kullan.")
 + card("🌡️", "<b>Kökü kontrol et:</b> beyaz ve sağlıklı mı? Çözelti çok soğuksa ılıt, havalandırmayı artır.")
 + card("🧴", "<b>Gerekirse şelatlı demir:</b> etiketteki dozla ekle; göz kararı fazla demir başka sorunlar açar.")
 + card("🌿", "<b>Sabır:</b> sararmış yaprak tam yeşermeyebilir. Asıl işaret, <span class='hl'>yeni yaprakların yeşil gelmesi</span>."), SMALL)

d6 = page("ÖZET", "Kısacası…",
   card("🔝", "Genç yaprakta sararma → <b>demir?</b>", 33, "26px 36px")
 + card("📈", "En sık suçlu: <b>yüksek pH.</b>", 33, "26px 36px")
 + card("🌑", "Depo <b>ışık almasın.</b>", 33, "26px 36px")
 + card("🌿", "Yeni yapraklar <span class='hl'>yeşil gelsin.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sende sararma nereden başladı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:92px">Marketteki<br>zencefil<br>filizlenebilir!</h1>
<p style="font-size:44px;margin-top:50px;line-height:1.45">Üstündeki küçük <span class="hl">gözlerden</span> yeni filizler çıkar. Zencefil kök değil, bir <b>rizomdur</b>.</p>
<svg width="912" height="480" viewBox="0 0 912 480" style="margin-top:10px">
 {rhizome(456, 330, 1.45, True, True)}
</svg>
<div class="card" style="margin-top:20px;padding:36px 44px"><div class="ic">🫚</div><p style="font-size:40px"><b>Topraksızda nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([z1, z2, z3, z4, z5, z6], "gun53/zencefil")
    render_post([d1, d2, d3, d4, d5, d6], "gun53/demir")
    render_story(story, "gun53/hikaye")
