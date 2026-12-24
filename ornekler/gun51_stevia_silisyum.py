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
def sleaf(x, y, s=1.0, rot=0, c="#7FB06C"):
    """Stevia yaprağı: mızrak biçimli, kenarları üst yarıda hafif dişli."""
    o = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
    o += (f'<path d="M0 0 C20 -18 50 -26 80 -24 L88 -30 L92 -22 L104 -26 L106 -17 L118 -19 '
          f'L116 -10 L128 -8 C120 4 100 12 80 12 C50 12 20 8 0 0 Z" fill="{c}" stroke="#2F5D2D" stroke-width="4" stroke-linejoin="round"/>')
    o += '<path d="M4 0 C40 -4 80 -6 120 -8" stroke="#2F5D2D" stroke-width="3" fill="none" opacity=".6"/>'
    return o + '</g>'

def stevia(x, y, s=1.0, flowers=False):
    """Dik gövde, karşılıklı yaprak çiftleri."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M0 0 L0 -330" stroke="#4F8A45" stroke-width="10" stroke-linecap="round"/>'
    for i, yy in enumerate((-40, -110, -180, -250)):
        k = 1.0 - i * 0.12
        o += sleaf(4, yy, k, -18)
        o += f'<g transform="translate(-4 {yy}) scale(-1 1)">{sleaf(0, 0, k, -18)}</g>'
    o += sleaf(2, -320, 0.55, -70, "#8FBE7A")
    o += f'<g transform="translate(-2 -320) scale(-1 1)">{sleaf(0, 0, 0.55, -70, "#8FBE7A")}</g>'
    if flowers:
        for dx, dy in ((-20, -350), (0, -365), (20, -350), (-8, -340), (10, -338)):
            o += f'<circle cx="{dx}" cy="{dy}" r="9" fill="#FFFFFF" stroke="#B59A6E" stroke-width="3"/>'
    return o + '</g>'

def sugar(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path d="M0 30 L40 0 L110 0 L70 30 Z" fill="#FFFFFF" stroke="#B59A6E" stroke-width="4"/>'
    o += '<path d="M70 30 L110 0 L110 70 L70 100 Z" fill="#EFE6D6" stroke="#B59A6E" stroke-width="4"/>'
    o += '<rect x="0" y="30" width="70" height="70" fill="#FBF7F0" stroke="#B59A6E" stroke-width="4"/>'
    return o + '</g>'

def bottle(x, y, s=1.0, label="Si"):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<rect x="30" y="0" width="50" height="30" rx="6" fill="#B59A6E" stroke="#7A6A52" stroke-width="4"/>'
    o += '<path d="M20 30 L90 30 L100 60 L100 200 Q100 215 85 215 L25 215 Q10 215 10 200 L10 60 Z" fill="#FFFFFF" stroke="#7A6A52" stroke-width="5"/>'
    o += '<rect x="22" y="90" width="66" height="70" rx="10" fill="#3C6E3A"/>'
    o += f'<text x="55" y="138" font-family="Poppins" font-size="34" font-weight="800" fill="#F4EBDD" text-anchor="middle">{label}</text>'
    return o + '</g>'

def bucket(x, y, w=200, h=170, fill="#BFDCE6"):
    o = f'<g transform="translate({x} {y})">'
    o += f'<path d="M0 0 L{w} 0 L{w-18} {h} L18 {h} Z" fill="#FFFFFF" opacity=".6" stroke="#7A6A52" stroke-width="5"/>'
    o += f'<path d="M6 40 L{w-6} 40 L{w-18} {h-3} L18 {h-3} Z" fill="{fill}" opacity=".95"/>'
    return o + '</g>'

def wall_leaf(x, y, strong=True):
    """Yaprak hücreleri; silisyum çeperde birikmiş (noktalı) ya da yok."""
    o = f'<g transform="translate({x} {y})">'
    for r in range(3):
        for c in range(4):
            cx, cy = c * 78, r * 66
            o += f'<rect x="{cx}" y="{cy}" width="70" height="58" rx="14" fill="#9CC48A" stroke="{"#2F5D2D" if strong else "#7FB06C"}" stroke-width="{7 if strong else 3}"/>'
            if strong:
                for dx, dy in ((8, 6), (60, 6), (8, 50), (60, 50), (34, 3), (34, 54)):
                    o += f'<circle cx="{cx+dx}" cy="{cy+dy}" r="3.5" fill="#F4EBDD"/>'
    return o + '</g>'

# ---------- GÖNDERİ 1: TOPRAKSIZ STEVİA ----------
s1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ STEVİA</span>
<h1 style="margin-top:50px">Şekerden<br>tatlı bir<br>yaprak?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Stevia'yı evde<br><span class="hl">topraksız</span> yetiştirebilirsin.</p>
<svg width="912" height="500" viewBox="0 0 912 500" style="position:absolute;bottom:110px;left:84px">
 {stevia(250, 470, 1.25)}
 {sugar(600, 300, 1.5)}
 <text x="470" y="290" font-family="Poppins" font-size="150" font-weight="800" fill="#3C6E3A">&gt;</text>
 <g font-family="Poppins" font-size="28" font-weight="700" fill="#7A6A52" text-anchor="middle"><text x="680" y="490">şeker</text></g>
</svg></div>"""

s2 = page("TANIYALIM", "Stevia<br>nedir?", """<p><b><i>Stevia rebaudiana</i></b>, <b>papatyagiller</b> ailesinden, Güney Amerika (Paraguay ve Brezilya) kökenli küçük bir çalıdır.</p><div style="height:30px"></div>"""
 + card("🍬", "<b>Tatlılığın sırrı:</b> yaprağındaki <span class='hl'>steviol glikozitleri.</span> Saf özü şekerden yüzlerce kat tatlıdır.", 30)
 + card("🌿", "<b>Kuru yaprak</b> özü kadar tatlı değildir; çaya birkaç yaprak yeter. Hafif acımsı bir ardı kalabilir.", 30)
 + card("☀️", "<b>Sıcak ve ışık sever,</b> dona dayanmaz. Doğada çok yıllıktır.", 30)
 + card("🌙", "<b>Kısa gün bitkisi:</b> günler kısalınca çiçeğe kalkma eğilimi artar.", 30))

s3 = page("ŞEMA", "Çelikle<br>çoğaltmak", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M310 50 L310 610 M602 50 L602 610" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {stevia(165, 470, 0.95)}
 <path d="M115 330 L215 330" stroke="#B5543A" stroke-width="5" stroke-dasharray="10 8"/><text x="222" y="342" font-family="Poppins" font-size="32">✂️</text>
 {bucket(356, 330)}
 <path d="M456 360 L456 160" stroke="#4F8A45" stroke-width="9" stroke-linecap="round"/>
 {sleaf(460, 200, 0.8, -25)}<g transform="translate(452 200) scale(-1 1)">{sleaf(0, 0, 0.8, -25)}</g>
 {sleaf(458, 160, 0.5, -70, "#8FBE7A")}<g transform="translate(454 160) scale(-1 1)">{sleaf(0, 0, 0.5, -70, "#8FBE7A")}</g>
 {bucket(647, 330)}
 <path d="M747 360 L747 140" stroke="#4F8A45" stroke-width="9" stroke-linecap="round"/>
 {sleaf(751, 190, 0.85, -25)}<g transform="translate(743 190) scale(-1 1)">{sleaf(0, 0, 0.85, -25)}</g>
 {sleaf(749, 145, 0.55, -70, "#8FBE7A")}<g transform="translate(745 145) scale(-1 1)">{sleaf(0, 0, 0.55, -70, "#8FBE7A")}</g>
 <g stroke="#E6D9B8" stroke-width="5" fill="none" stroke-linecap="round">
  <path d="M747 360 q-30 50 -55 120"/><path d="M747 360 q0 60 -5 125"/><path d="M747 360 q35 45 60 115"/><path d="M747 380 q-60 30 -75 70"/>
 </g>
 <g font-family="Poppins" text-anchor="middle"><g font-size="29" font-weight="700" fill="#2F5D2D"><text x="165" y="560">Dal kes</text><text x="456" y="560">Suya koy</text><text x="747" y="560">Kök saldı</text></g>
  <g font-size="22" font-weight="600" fill="#7A6A52"><text x="165" y="598">boğumun hemen altından</text>
  <text x="456" y="598">alt yaprakları temizle</text>
  <text x="747" y="598">sisteme aktar</text></g></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Tohumların çimlenme oranı çoğu zaman düşük;</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">çelik daha garanti ve aynı tatlılıkta bitki verir.</tspan></text>
 </g>
</svg>""", SEMA)

s4 = page("ADIM ADIM", "Topraksız<br>yetiştirme",
   card("🌱", "<b>Tohumdan başlarsan</b> çok küçük tohumu gömme; ıslak kaya yünü küpün yüzüne koy, hafifçe bastır.")
 + card("🪴", "<b>Sistem:</b> damla + perlit/cocopeat, NFT ya da hava taşlı DWC. Kökler sürekli ıslak ve havasız kalmasın.")
 + card("💡", "<b>Bol ışık:</b> kışın içeride LED şart; az ışıkta boğum araları uzar, yaprak seyrekleşir.")
 + card("✂️", "<b>Uç al:</b> bitki birkaç karış olunca tepe ucunu kes; yandan dallanır, yaprak artar.")
 + card("🍃", "<b>Hasat:</b> dalları <span class='hl'>çiçek açmadan</span> kes; yaprakları gölgede, havadar yerde kurut."), SMALL)

s5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat", f"""<svg width="912" height="250" viewBox="0 0 912 250" style="margin-bottom:10px">
 <g transform="translate(200 240) scale(0.6)">{stevia(0, 0, 1.0)}</g>
 <g transform="translate(650 240) scale(0.6)">{stevia(0, 0, 1.0, flowers=True)}</g>
 <g font-family="Poppins" font-size="25" font-weight="700" text-anchor="middle"><text x="370" y="130" fill="#2F5D2D">yaprak dönemi</text><text x="810" y="130" fill="#B5543A">çiçeğe kalktı</text></g>
</svg>"""
 + card("🌸", "<b>Çiçek açtı mı?</b> Yaprak üretimi yavaşlar. Çiçek tomurcuklarını erkenden kopar.", 28, "16px 30px")
 + card("💧", "<b>Hep ıslak, ılık kök</b> çürümeye açıktır. Süzek ortam ve havalandırma kullan.", 28, "16px 30px")
 + card("🥶", "<b>Soğuk oda</b> büyümeyi durdurur; kışın sıcak bir köşede tut.", 28, "16px 30px")
 + card("🔥", "<b>Kurutmada güneş ve fırın</b> yaprağı karartır; gölgede yavaş kurut.", 28, "16px 30px"), "font-size:60px;margin:22px 0 10px")

s6 = page("ÖZET", "Kısacası…",
   card("🍬", "Tatlılık <b>yapraktan.</b>", 33, "26px 36px")
 + card("✂️", "<b>Çelikle</b> çoğalt, uç al.", 33, "26px 36px")
 + card("☀️", "Sıcak + <b>bol ışık.</b>", 33, "26px 36px")
 + card("🌸", "Hasat <span class='hl'>çiçekten önce.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Stevia yaprağını hiç tattın mı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: SİLİSYUM ----------
k1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">BESLENME</span>
<h1 style="margin-top:50px">Silisyum<br>gerekli mi,<br>gereksiz mi?</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Şart değil, ama bazı<br>bitkilere <span class="hl">kalkan olur.</span></p>
<svg width="912" height="440" viewBox="0 0 912 440" style="position:absolute;bottom:110px;left:84px">
 {bottle(120, 120, 1.15)}
 <path d="M300 300 L440 300" stroke="#3C6E3A" stroke-width="10" stroke-linecap="round"/><path d="M420 275 L450 300 L420 325" stroke="#3C6E3A" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 {wall_leaf(500, 160)}
 <g font-family="Poppins" font-size="26" font-weight="700" fill="#7A6A52" text-anchor="middle"><text x="185" y="430">potasyum silikat</text><text x="650" y="430">daha sağlam hücre çeperi</text></g>
</svg></div>"""

k2 = page("TANIYALIM", "Silisyum<br>ne işe yarar?", """<p>Silisyum (Si) çoğu bitki için <b>zorunlu besin sayılmaz</b>; bilim insanları onu <b>"faydalı element"</b> diye anar. Toprakta bol bulunur, topraksız çözeltide ise genelde azdır.</p><div style="height:30px"></div>"""
 + card("🧱", "<b>Sağlam doku:</b> kök onu silisik asit olarak alır, yaprak ve hücre çeperlerinde birikir.", 30)
 + card("🛡️", "<b>Dayanıklılık:</b> salatalıkta külleme gibi bazı hastalıklara ve strese karşı direnç artabilir.", 30)
 + card("📊", "<b>Herkes aynı almaz:</b> buğdaygiller ve salatalık çok, domates ve fasulye az biriktirir.", 30)
 + card("🌿", "<b>Marul gibi kısa ömürlü yeşilliklerde</b> fark çoğu zaman küçüktür.", 30))

k3 = page("ŞEMA", "Karıştırma<br>sırası önemli", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <path d="M240 50 L240 610 M460 50 L460 610 M680 50 L680 610" stroke="#E3D3B8" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>
 {bucket(45, 300, 175, 160)}{bottle(95, 110, 0.7)}
 <path d="M133 270 L133 330" stroke="#3C6E3A" stroke-width="6" stroke-dasharray="6 8"/>
 {bucket(265, 300, 175, 160)}
 <path d="M352 360 C320 380 380 400 350 420 C320 440 380 455 352 460" stroke="#2F5D2D" stroke-width="6" fill="none" stroke-linecap="round"/>
 <text x="352" y="220" font-family="Poppins" font-size="70" text-anchor="middle">🥄</text>
 {bucket(485, 300, 175, 160)}{bottle(500, 110, 0.55, "A")}{bottle(570, 110, 0.55, "B")}
 {bucket(705, 300, 175, 160)}
 <text x="792" y="230" font-family="Poppins" font-size="70" text-anchor="middle">🧪</text>
 <g font-family="Poppins" text-anchor="middle"><g font-size="28" font-weight="800" fill="#2F5D2D"><text x="133" y="530">1. Silisyum</text><text x="352" y="530">2. Karıştır</text><text x="572" y="530">3. A, sonra B</text><text x="792" y="530">4. pH ölç</text></g>
  <g font-size="21" font-weight="600" fill="#7A6A52"><text x="133" y="568">önce temiz suya</text><text x="352" y="568">iyice dağılsın</text><text x="572" y="568">her biri ayrı ayrı</text><text x="792" y="568">en son ayarla</text></g></g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Silikat, derişik gübreyle doğrudan karışırsa</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">çökelti yapabilir. Asla aynı kapta karıştırma.</tspan></text>
 </g>
</svg>""", SEMA)

k4 = page("ADIM ADIM", "Doğru<br>kullanım",
   card("🏷️", "<b>Etiket dozuyla başla:</b> çoğu ürün sıvı potasyum silikattır; fazlası fayda getirmez.")
 + card("🥇", "<b>İlk o girer:</b> depoya önce silisyumu koy, karıştır; A ve B gübreyi sonra ekle.")
 + card("⬆️", "<b>pH'ı yükseltir:</b> potasyum silikat bazik (alkali) bir maddedir. Ekledikten sonra pH'ı mutlaka ölç.")
 + card("📏", "<b>EC'yi de oku:</b> potasyum da içerdiği için EC biraz artar; hedefi buna göre ayarla.")
 + card("🌱", "<b>Erken başla:</b> silisyum dokuya büyürken girer; hastalık başladıktan sonra eklemek pek işe yaramaz."), SMALL)

k5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("⚪", "<b>Beyaz tortu, bulanık su</b> doz fazla ya da sıra yanlış demektir; damlatıcıları tıkayabilir.")
 + card("🧴", "<b>Şişeyi sıkı kapat:</b> açık kalan silikat havayla zamanla jelleşebilir.")
 + card("🧤", "<b>Derişik ürün</b> bazik olduğu için cilde ve göze zarar verebilir; eldiven kullan.")
 + card("🧪", "<b>pH düşürücüyle</b> şişede karıştırma; ikisini ayrı ayrı, seyreltik depoya ekle.")
 + card("🛡️", "<b>Koruyucu, ilaç değil:</b> hijyen, fan ve doğru EC/pH'ın yerini tutmaz."), SMALL)

k6 = page("ÖZET", "Kısacası…",
   card("🧱", "Si: <b>faydalı</b>, şart değil.", 33, "26px 36px")
 + card("🥒", "En çok <b>salatalık</b> gibilere yarar.", 33, "26px 36px")
 + card("🥇", "Depoya <span class='hl'>ilk o girer.</span>", 33, "26px 36px")
 + card("⬆️", "Sonra <b>pH'ı ölç.</b>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sen silisyum kullanıyor musun?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = f"""<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:92px">Bu yapraktaki<br>tatlılık şekerden<br>değil!</h1>
<p style="font-size:44px;margin-top:50px;line-height:1.45">Stevia'nın tadı yaprağındaki <span class="hl">steviol glikozitlerinden</span> gelir. Saf özü şekerden yüzlerce kat tatlıdır.</p>
<svg width="912" height="470" viewBox="0 0 912 470" style="margin-top:20px">
 {stevia(260, 450, 1.2)}
 {sugar(600, 260, 1.4)}
 <text x="470" y="290" font-family="Poppins" font-size="150" font-weight="800" fill="#3C6E3A">&gt;</text>
 <g font-family="Poppins" font-size="30" font-weight="700" text-anchor="middle"><text x="680" y="450" fill="#2F5D2D">şeker</text></g>
</svg>
<div class="card" style="margin-top:30px;padding:36px 44px"><div class="ic">🌿</div><p style="font-size:40px"><b>Topraksızda nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([s1, s2, s3, s4, s5, s6], "gun51/stevia")
    render_post([k1, k2, k3, k4, k5, k6], "gun51/silisyum")
    render_story(story, "gun51/hikaye")
