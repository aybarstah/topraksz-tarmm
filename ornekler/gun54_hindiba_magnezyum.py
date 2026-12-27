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
def chicory_leaf(ang, length=230, color="#5E9E4E", vein="#3C6E3A", rib="#E9E2C8"):
    """Uzun, kenarı dişli hindiba yaprağı (radika)."""
    L = length
    pts_r, pts_l = [], []
    n = 7
    for i in range(1, n + 1):
        y = -L * i / n
        w = 18 + 30 * (i / n) ** 0.8 * (1.1 - 0.5 * (i / n))
        tooth = 10 if i % 2 else 0
        pts_r.append(f"{w + tooth:.0f} {y:.0f}")
        pts_l.append(f"{-(w + tooth):.0f} {y:.0f}")
    d = "M0 0 L" + " L".join(pts_r) + f" Q0 {-L - 30} " + " L".join(reversed(pts_l)) + " Z"
    o = f'<g transform="rotate({ang})">'
    o += f'<path d="{d}" fill="{color}" stroke="{vein}" stroke-width="3" stroke-linejoin="round"/>'
    o += f'<path d="M0 0 L0 {-L + 10}" stroke="{rib}" stroke-width="7" stroke-linecap="round"/>'
    return o + '</g>'

def chicory(x, y, s=1.0, root=True, cut=False, red=False):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    if root:
        o += '<path d="M-16 0 Q-12 120 0 230 Q12 120 16 0 Z" fill="#E3CFA4" stroke="#B08850" stroke-width="4"/>'
        o += '<g stroke="#D9C9A3" stroke-width="3" fill="none" stroke-linecap="round"><path d="M-8 70 q-30 10 -46 36"/><path d="M8 110 q30 8 44 34"/><path d="M-4 160 q-24 8 -34 30"/></g>'
    angs = (-62, -40, -20, 0, 20, 40, 62)
    lens = (190, 225, 250, 260, 250, 225, 190)
    for a, l in zip(angs, lens):
        col = "#8E2F45" if (red and abs(a) < 30) else "#5E9E4E"
        o += chicory_leaf(a, l if not cut else 40, col)
    if cut:
        o += '<g stroke="#2F5D2D" stroke-width="5" stroke-dasharray="10 9"><path d="M-120 -40 L120 -40"/></g>'
    o += '<ellipse cx="0" cy="0" rx="26" ry="12" fill="#C9B98A"/>'
    return o + '</g>'

def chicon(x, y, s=1.0):
    """Karanlıkta sürdürülmüş beyaz Belçika hindibası başı, kökün üstünde."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M-22 0 Q-16 120 0 230 Q16 120 22 0 Z" fill="#E3CFA4" stroke="#B08850" stroke-width="4"/>'
    o += '<path d="M-46 0 C-56 -80 -30 -170 0 -200 C30 -170 56 -80 46 0 Z" fill="#F6F0D8" stroke="#CDBF8E" stroke-width="4"/>'
    o += '<path d="M-20 -4 C-28 -80 -10 -150 0 -190" stroke="#E6DDB4" stroke-width="5" fill="none"/>'
    o += '<path d="M20 -4 C28 -80 10 -150 0 -190" stroke="#E6DDB4" stroke-width="5" fill="none"/>'
    o += '<path d="M-14 -150 C-6 -175 6 -175 14 -150 C8 -165 -8 -165 -14 -150 Z" fill="#E7E59A"/>'
    return o + '</g>'

def leaf(x, y, ang, s=1.0, base="#5E9E4E", vein="#3C6E3A", inter=None, w=3.5):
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
    """mode: 'mg' alt yapraklar damar arası sarı; 'fe' üst yapraklar damar arası sarı; 'n' alt yapraklar tümden sarı."""
    G = "#5E9E4E"
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M0 0 L0 -430" stroke="#5E8E46" stroke-width="12" stroke-linecap="round"/>'
    levels = [(-60, 1), (-60, -1), (-150, 1), (-150, -1), (-240, 1), (-240, -1), (-330, 1), (-330, -1)]
    for i, (yy, d) in enumerate(levels):
        ang = 62 * d if i < 6 else 35 * d
        sc = 1.0 if i < 6 else 0.8
        if mode == "mg" and i < 2:
            o += leaf(0, yy, ang, sc, inter="#E6CF5A")
        elif mode == "mg" and i < 4:
            o += leaf(0, yy, ang, sc, inter="#C9D36A")
        elif mode == "fe" and i >= 6:
            o += leaf(0, yy, ang, sc, inter="#F1E7A0")
        elif mode == "fe" and i >= 4:
            o += leaf(0, yy, ang, sc, inter="#EBDD7A")
        elif mode == "n" and i < 2:
            o += leaf(0, yy, ang, sc, base="#E6CF5A", vein="#B59A3C")
        elif mode == "n" and i < 4:
            o += leaf(0, yy, ang, sc, base="#B9C964", vein="#7FA06A")
        else:
            o += leaf(0, yy, ang, sc, base=G)
    if mode == "fe":
        o += leaf(0, -425, 0, 0.55, inter="#F6F0C8")
    else:
        o += leaf(0, -425, 0, 0.55, base=G)
    return o + '</g>'

def chlorophyll(cx, cy, s=1.0):
    """Klorofil başı: dört halkalı yapı, ortada Mg."""
    o = f'<g transform="translate({cx} {cy}) scale({s})">'
    o += '<rect x="-120" y="-120" width="240" height="240" rx="60" fill="#DCEBC8" stroke="#3C6E3A" stroke-width="6" transform="rotate(45)"/>'
    for dx, dy in ((0, -95), (95, 0), (0, 95), (-95, 0)):
        o += f'<circle cx="{dx}" cy="{dy}" r="34" fill="#8DBA6E" stroke="#3C6E3A" stroke-width="5"/><text x="{dx}" y="{dy+11}" font-family="Poppins" font-size="30" font-weight="800" fill="#FFF9EE" text-anchor="middle">N</text>'
        o += f'<path d="M{dx*0.36:.0f} {dy*0.36:.0f} L{dx*0.62:.0f} {dy*0.62:.0f}" stroke="#3C6E3A" stroke-width="5"/>'
    o += '<circle cx="0" cy="0" r="46" fill="#F7D98B" stroke="#B59A3C" stroke-width="6"/><text x="0" y="16" font-family="Poppins" font-size="44" font-weight="800" fill="#2F5D2D" text-anchor="middle">Mg</text>'
    return o + '</g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ HİNDİBA (RADİKA) ----------
h1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ HİNDİBA</span>
<h1 style="margin-top:50px">Acı ama<br>lezzetli yeşillik:<br>radika</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Kışın serin havayı sever,<br><span class="hl">suda</span> da yetişir.</p>
<svg width="912" height="430" viewBox="0 0 912 430" style="position:absolute;bottom:120px;left:84px">
 {chicory(456, 300, 1.05, False)}
</svg></div>"""

h2 = page("TANIYALIM", "Hindiba<br>nedir?", """<p><b><i>Cichorium intybus</i></b>, <b>papatyagiller</b> ailesindendir; yani marulun akrabasıdır.</p><div style="height:30px"></div>"""
 + card("🥗", "<b>Radika:</b> Ege'de zeytinyağıyla sevilen, dişli yapraklı yaprak hindibasıdır.", 30)
 + card("😖", "<b>Acılığı doğaldır:</b> yapraklardaki acı bileşiklerden gelir; sıcakta ve yaşlı yaprakta artar.", 30)
 + card("💙", "<b>Mavi çiçek açar:</b> yol kenarında gördüğün mavi çiçekli yabani hindiba da aynı türdür.", 30)
 + card("☕", "<b>Kazık köklüdür:</b> kavrulmuş kökü eskiden beri kahve yerine kullanılır.", 30))

h3 = page("ŞEMA", "Aynı aile,<br>farklı yüzler", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <line x1="310" y1="50" x2="310" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <line x1="602" y1="50" x2="602" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {chicory(165, 400, 0.68, False)}
 {chicory(456, 400, 0.68, False, False, True)}
 {chicon(747, 255, 0.78)}
 <g font-family="Poppins" text-anchor="middle">
  <g font-size="30" font-weight="800" fill="#2F5D2D"><text x="165" y="470">Radika</text><text x="456" y="470">Radicchio</text><text x="747" y="470">Belçika</text></g>
  <g font-size="22" font-weight="600" fill="#7A6A52">
   <text x="165" y="510">dişli yeşil yaprak</text><text x="165" y="542">dipten kesilir</text>
   <text x="456" y="510">kırmızı yapraklı</text><text x="456" y="542">İtalyan hindibası</text>
   <text x="747" y="470" dy="40">karanlıkta sürer,</text><text x="747" y="542">beyaz ve az acı</text>
  </g>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">Üçü de aynı türdür: <tspan font-style="italic">Cichorium intybus.</tspan></text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Kıvırcık endivyen ise yakın akraba bir tür.</tspan></text>
 </g>
</svg>""", SEMA)

h4 = page("ADIM ADIM", "Topraksız<br>yetiştirme",
   card("🌱", "<b>Çimlendir:</b> tohumu kaya yünü küpüne 1–2 tane koy, üstünü çok ince ört; ılıkta birkaç günde, serinde daha geç çimlenir.")
 + card("🪴", "<b>Sistem:</b> marul gibi NFT, DWC ya da Kratky'de yetişir. Kazık kök için derin file saksı ve derin depo daha rahattır.")
 + card("🌡️", "<b>Serin tut:</b> serin havayı sever; sıcakta hem acılaşır hem çiçeğe kalkar. Sonbahar ve kış iyi dönemdir.")
 + card("💡", "<b>Işık:</b> içeride LED ile bol ışık ver. Uzun günler ve sıcak birleşince çiçek sapı daha erken gelir.")
 + card("✂️", "<b>Hasat:</b> dış yapraklardan topla ya da dipten birkaç santim bırakıp kes; merkezden yeniden sürer."), SMALL)

h5 = page("İPUCU &amp; HATALAR", "Acılığı<br>azaltmak için",
   card("🌿", "<b>Genç topla:</b> yaprak büyüdükçe ve yaşlandıkça acılık artar. Taze ve körpe yaprak daha yumuşaktır.")
 + card("🔥", "<b>Sıcak çözelti hata:</b> sıcak ortam acılığı artırır, ılık su kök çürümesine de kapı açar.")
 + card("💐", "<b>Çiçek sapı çıktıysa</b> yapraklar hızla sertleşir ve acılaşır; o bitkiyi hasat edip yenisini ek.")
 + card("🧊", "<b>Mutfak ipucu:</b> yaprakları yemeden önce bir süre soğuk suda bekletmek acılığı biraz yumuşatabilir.")
 + card("🌑", "<b>Beyazlatma:</b> hasattan önce birkaç gün ışığı kesmek (örtmek) yaprağı açar ve acılığı azaltır."), SMALL)

h6 = page("ÖZET", "Kısacası…",
   card("🥗", "Radika, <b>marulun akrabası.</b>", 33, "26px 36px")
 + card("🌡️", "Serin sever, <b>sıcakta acılaşır.</b>", 33, "26px 36px")
 + card("🪴", "NFT, DWC, <b>Kratky</b> olur.", 33, "26px 36px")
 + card("✂️", "Dipten kes, <span class='hl'>yeniden sürsün.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Radikayı nasıl seversin?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: MAGNEZYUM EKSİKLİĞİ ----------
m1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">BESİN</span>
<h1 style="margin-top:50px">Alt yapraklar<br>neden sarı?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Damarlar yeşil kalıyorsa<br>şüpheli: <span class="hl">magnezyum</span>.</p>
<svg width="912" height="470" viewBox="0 0 912 470" style="position:absolute;bottom:110px;left:84px">
 {leaf(250, 440, 0, 2.6, inter="#E6CF5A")}
 <path d="M440 260 L560 260" stroke="#3C6E3A" stroke-width="8" stroke-linecap="round"/><path d="M540 238 L565 260 L540 282" stroke="#3C6E3A" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 {leaf(720, 440, 0, 2.6)}
</svg></div>"""

m2 = page("TANIYALIM", "Magnezyum ne<br>işe yarar?", f"""<div style="display:flex;gap:30px;align-items:center;margin-bottom:24px">
<svg width="300" height="300" viewBox="-175 -175 350 350" style="flex-shrink:0">{chlorophyll(0, 0, 0.95)}</svg>
<p style="font-size:33px"><b>Klorofilin tam ortasında</b> bir magnezyum atomu bulunur. Magnezyum azalınca yaprak yeşilini kaybeder.</p></div>"""
 + card("🚚", "<b>Bitki içinde hareketlidir:</b> eksik kalınca bitki onu yaşlı yapraklardan gençlere taşır. Belirti <span class='hl'>önce alt yapraklarda</span> çıkar.", 29)
 + card("🍂", "<b>Görünüm:</b> damar araları sararır, damarlar yeşil kalır. Bazı bitkilerde kızarıklık ve kuru lekeler eklenir.", 29), SMALL)

m3 = page("ŞEMA", "Üç sararmayı<br>ayırt et", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <line x1="310" y1="50" x2="310" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 <line x1="602" y1="50" x2="602" y2="620" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {plant(165, 490, "mg", 0.9)}
 {plant(456, 490, "fe", 0.9)}
 {plant(747, 490, "n", 0.9)}
 <g font-family="Poppins" text-anchor="middle">
  <g font-size="29" font-weight="800"><text x="165" y="548" fill="#2F5D2D">Magnezyum</text><text x="456" y="548" fill="#7A6A52">Demir</text><text x="747" y="548" fill="#7A6A52">Azot</text></g>
  <g font-size="21" font-weight="600" fill="#7A6A52">
   <text x="165" y="584">alt yaprak,</text><text x="165" y="612">damar arası sarı</text>
   <text x="456" y="584">üst yaprak,</text><text x="456" y="612">damar arası sarı</text>
   <text x="747" y="584">alt yaprak,</text><text x="747" y="612">damarla birlikte sarı</text>
  </g>
 </g>
 <g font-family="Poppins" font-size="27" font-weight="600" fill="#2E3B2A">
  <text x="20" y="712">Sararmanın yeri ve damarların rengi ipucu verir.</text>
  <text x="20" y="752"><tspan fill="#2F5D2D" font-weight="800">Karar vermeden önce pH ve EC'yi ölç.</tspan></text>
 </g>
</svg>""", SEMA)

m4 = page("NEDENLER", "Magnezyum<br>neden eksilir?",
   card("🧪", "<b>Çözeltide az:</b> eksik formül ya da yalnız A+B'nin yanlış oranı. Yumuşak su ve RO suyu da neredeyse hiç Mg taşımaz.", 27)
 + card("⚔️", "<b>Potasyum rekabeti:</b> fazla potasyum (ve fazla kalsiyum ya da amonyum) magnezyum alımını baskılar.", 27)
 + card("🍅", "<b>Meyve dönemi:</b> domates, biber gibi bitkilerde potasyum artırılınca alt yapraklarda Mg eksikliği sık görülür.", 27)
 + card("📉", "<b>Düşük pH:</b> çok asidik çözeltide magnezyum alımı zayıflar.", 27)
 + card("🥥", "<b>Tamponlanmamış cocopeat:</b> kalsiyum ve magnezyumu bağlayıp ilk haftalarda eksikliğe yol açabilir.", 27), SMALL)

m5 = page("ÇÖZÜM", "Ne yapmalı?",
   card("📏", "<b>Önce ölç:</b> pH'ı 5,5–6,5 aralığına çek, EC'yi kontrol et. Gübre etiketinde Mg var mı bak.")
 + card("🧂", "<b>Magnezyum sülfat:</b> halk arasında <b>İngiliz tuzu</b> (Epsom tuzu). Etiketteki dozla çözeltiye ekle.")
 + card("⚖️", "<b>Dengeyi düzelt:</b> potasyumu gereğinden fazla artırdıysan geri çek; tek elementi değil oranı düşün.")
 + card("🌿", "<b>Hızlı destek:</b> magnezyum sülfatlı yapraktan uygulama kısa vadede yardımcı olur, asıl çözüm yine çözeltidir.")
 + card("👀", "<b>Takip et:</b> sararmış alt yaprak tam düzelmeyebilir; yeni sararma durursa doğru yoldasın."), SMALL)

m6 = page("ÖZET", "Kısacası…",
   card("⬇️", "Alt yaprakta damar arası sarı → <b>Mg?</b>", 33, "26px 36px")
 + card("🟢", "Magnezyum <b>klorofilin kalbi.</b>", 33, "26px 36px")
 + card("⚔️", "Fazla potasyum <b>Mg'yi kovar.</b>", 33, "26px 36px")
 + card("🧂", "Çare: <span class='hl'>magnezyum sülfat.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Bitkinde sararma alttan mı üstten mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:90px">Beyaz hindiba<br>karanlıkta<br>yetişir!</h1>
<p style="font-size:42px;margin-top:50px;line-height:1.45">Belçika hindibasında kökler sökülür ve <span class="hl">karanlıkta</span>, çoğu zaman suda yeniden sürdürülür. Işık görmeyen baş beyaz ve az acı olur.</p>
<svg width="912" height="460" viewBox="0 0 912 460" style="margin-top:10px">
 {chicon(456, 220, 1.0)}
</svg>
<div class="card" style="margin-top:20px;padding:36px 44px"><div class="ic">🥗</div><p style="font-size:40px"><b>Radika suda nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([h1, h2, h3, h4, h5, h6], "gun54/hindiba")
    render_post([m1, m2, m3, m4, m5, m6], "gun54/magnezyum")
    render_story(story, "gun54/hikaye")
