import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ KUZUKULAĞI ----------
k1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ KUZUKULAĞI</span>
<h1 style="margin-top:50px">Bir kez ek,<br>defalarca<br>kes 🌿</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Ekşi yapraklı kuzukulağı<br><span class="hl">çok yıllık bir yeşilliktir.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(620 0)">
  <path d="M60 245 C70 180 90 120 120 70" stroke="#4E7D2E" stroke-width="6" fill="none"/>
  <path d="M120 70 C90 60 70 30 80 0 C110 15 135 40 140 70 C150 95 145 115 135 125 C128 110 125 95 120 70 Z" fill="#7DB04F"/>
  <path d="M150 245 C150 180 165 130 190 95" stroke="#4E7D2E" stroke-width="6" fill="none"/>
  <path d="M190 95 C175 80 175 45 200 20 C220 45 225 80 210 100 C222 112 228 128 222 140 C210 132 200 120 190 95 Z" fill="#6BA34A"/>
  <path d="M110 245 C105 200 95 170 70 140" stroke="#4E7D2E" stroke-width="6" fill="none"/>
  <path d="M70 140 C45 135 20 115 15 85 C45 88 70 105 80 125 C92 140 92 158 86 168 C78 160 74 152 70 140 Z" fill="#5E9A3E"/>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Dış yapraklardan topla →</text><text x="0" y="160" fill="#7A6A52" font-size="26">ortası yenilerini çıkarsın</text></g>
</svg></div>"""

k2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Ravent ve<br>karabuğday akrabası</h2>
<p>Kuzukulağı (<i>Rumex acetosa</i>) <b>karabuğdaygiller</b> ailesindendir.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">🔁</div><p style="font-size:30px"><b>Çok yıllıktır</b> ve soğuğa dayanıklıdır; dibinden kestikçe yeniden yaprak verir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🍋</div><p style="font-size:30px"><b>Ekşi tadını</b> büyük ölçüde yapraktaki <span class="hl">oksalik asit</span> verir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">⛅</div><p style="font-size:30px"><b>Serin havayı sever,</b> yarı gölgeye dayanır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">☘️</div><p style="font-size:30px"><b>Bazı yörelerde</b> yonca yapraklı <i>Oxalis</i>'e de kuzukulağı denir; bu ayrı bir bitkidir.</p></div></div>"""

k3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Yaprağı<br>tanı</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g transform="translate(150 50)">
  <path d="M150 20 C210 90 235 200 225 330 C222 360 245 395 270 410 C235 418 200 400 180 380 C170 395 160 405 150 410 C140 405 130 395 120 380 C100 400 65 418 30 410 C55 395 78 360 75 330 C65 200 90 90 150 20 Z" fill="#7DB04F"/>
  <path d="M150 30 L150 560" stroke="#4E7D2E" stroke-width="6"/>
  <path d="M150 120 L110 90 M150 170 L100 135 M150 220 L95 185 M150 270 L100 240 M150 120 L190 90 M150 170 L200 135 M150 220 L205 185 M150 270 L200 240" stroke="#4E7D2E" stroke-width="3"/>
 </g>
 <g font-family="Poppins" font-weight="700" font-size="26" fill="#2F5D2D">
  <path d="M350 140 L520 110" stroke="#B59A6E" stroke-width="4"/>
  <text x="530" y="105">Ok ucu biçimli</text><text x="530" y="140" font-size="22" fill="#7A6A52" font-weight="600">uzun, sulu yaprak</text>
  <path d="M410 455 L520 300" stroke="#B59A6E" stroke-width="4"/>
  <text x="530" y="290">Dipte geriye bakan</text><text x="530" y="325">iki çıkıntı</text><text x="530" y="360" font-size="22" fill="#7A6A52" font-weight="600">küçük kulakları andırır</text>
  <path d="M310 560 L520 520" stroke="#B59A6E" stroke-width="4"/>
  <text x="530" y="510">Uzun yaprak sapı</text><text x="530" y="545" font-size="22" fill="#7A6A52" font-weight="600">sap dibinden kes</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Ortadan <tspan fill="#2F5D2D" font-weight="800">uzun bir çiçek sapı</tspan> yükselirse</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">hemen dibinden kes.</tspan></text>
 </g>
</svg></div>"""

k4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Tohumdan<br>hasada</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌱</div><p style="font-size:29px"><b>Küpe 2-3 tohum</b> koy, üstünü çok hafif ört. Çimlenme çoğu zaman <span class="hl">1-2 hafta.</span></p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪴</div><p style="font-size:29px"><b>Ya da köklü öbeği böl;</b> kökteki toprağı tamamen yıka, sonra sisteme al.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔀</div><p style="font-size:29px"><b>Kök küpten çıkınca</b> aktar. Uzun yaşadığı için NFT ya da hava taşlı DWC uygundur.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Dış yapraklardan,</b> sap dibinden kes; ortadaki genç yapraklara dokunma.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🍃</div><p style="font-size:29px"><b>Genç yapraklar</b> daha yumuşaktır; salata için küçükken topla.</p></div></div>"""

k5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌾</div><p style="font-size:29px"><b>Çiçeğe kalkınca</b> yapraklar sertleşir, yeni yaprak azalır. Çiçek sapını erken kes.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">☀️</div><p style="font-size:29px"><b>Sıcak ve uzun günde</b> çiçeğe kalkmaya daha yatkındır; serin tut.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌡️</div><p style="font-size:29px"><b>Ilık, durgun su</b> kök çürümesini davet eder; DWC'de hava taşını kapatma.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔪</div><p style="font-size:29px"><b>Hepsini birden kesme;</b> bir seferde <span class="hl">üçte birden</span> fazlasını alma.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">⚠️</div><p style="font-size:29px"><b>Oksalik asit içerir;</b> böbrek taşı geçmişi olanlar ölçülü tüketmeli.</p></div></div>"""

k6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🔁</div><p style="font-size:33px"><b>Çok yıllık,</b> serin seven yeşillik.</p></div>
<div class="card"><div class="ic">🫧</div><p style="font-size:33px"><b>Serin, havalı</b> kök bölgesi.</p></div>
<div class="card"><div class="ic">✂️</div><p style="font-size:33px"><b>Dış yapraklardan</b> topla.</p></div>
<div class="card"><div class="ic">🌾</div><p style="font-size:33px"><span class="hl">Çiçek sapını</span> erken kes.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Kuzukulağını salatada mı,<br>yemekte mi seversin?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: DEPO HACMİ VE DOZ HESABI ----------
h1 = """<div class="pad" style="padding-top:150px">
<span class="tag">DEPO HACMİ</span>
<h1 style="margin-top:50px;font-size:88px">Deponda<br>kaç litre<br>su var? 📏</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Gübre dozu litreye göre:<br><span class="hl">tahmin değil, hesap.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(560 20)">
  <rect x="0" y="40" width="260" height="170" rx="14" fill="#5B6B57"/>
  <rect x="12" y="95" width="236" height="103" rx="8" fill="#9CC3D9" opacity="0.8"/>
  <path d="M290 95 L290 198" stroke="#2F5D2D" stroke-width="5"/>
  <path d="M280 95 L300 95 M280 198 L300 198" stroke="#2F5D2D" stroke-width="5"/>
  <text x="305" y="155" font-family="Poppins" font-size="24" font-weight="700" fill="#2F5D2D">su</text>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Bir cetvel yeter →</text><text x="0" y="160" fill="#7A6A52" font-size="26">ölç, çarp, 1000'e böl</text></g>
</svg></div>"""

h2 = """<div class="pad" style="padding-top:150px">
<span class="tag">NEDEN?</span>
<h2>Göz kararı<br>doz şaşar</h2>
<div class="card" style="padding:22px 32px"><div class="ic">🧴</div><p style="font-size:30px"><b>Gübre etiketi dozu</b> çoğu zaman <span class="hl">litre başına</span> verir (ör. ml/L).</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🪣</div><p style="font-size:30px"><b>Kabın üstündeki hacim</b> ağzına kadar doluyken geçerlidir; su seviyen daha aşağıdaysa su daha azdır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">⚡</div><p style="font-size:30px"><b>Hacmi az sanırsan</b> çözelti zayıf, çok sanırsan EC yüksek çıkar.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🧊</div><p style="font-size:30px"><b>Akılda tut:</b> 1 litre = 1000 cm³, yani <b>10 × 10 × 10 cm</b>'lik bir küp.</p></div></div>"""

h3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">İki kap,<br>iki formül</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="420" height="640" rx="26" fill="#FFF9EE"/>
 <rect x="472" y="10" width="420" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <text x="230" y="70" font-size="32" fill="#2F5D2D" text-anchor="middle">KÖŞELİ KAP</text>
  <path d="M90 150 L320 150 L370 115 L140 115 Z" fill="#E3D3B8"/>
  <rect x="90" y="150" width="230" height="170" fill="#5B6B57"/>
  <path d="M320 150 L370 115 L370 285 L320 320 Z" fill="#4A5846"/>
  <rect x="90" y="210" width="230" height="110" fill="#9CC3D9" opacity="0.85"/>
  <text x="205" y="355" font-size="20" fill="#7A6A52" text-anchor="middle">uzunluk</text>
  <text x="390" y="200" font-size="20" fill="#7A6A52">en</text>
  <text x="60" y="270" font-size="20" fill="#7A6A52" text-anchor="middle">su</text>
  <text x="230" y="420" font-size="24" fill="#2F5D2D" text-anchor="middle">uzunluk × en × su</text>
  <text x="230" y="455" font-size="24" fill="#2F5D2D" text-anchor="middle">yüksekliği ÷ 1000</text>
  <text x="230" y="520" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">Örnek: 40 × 30 × 20 cm</text>
  <text x="230" y="555" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">= 24.000 cm³</text>
  <text x="230" y="600" font-size="30" fill="#2F5D2D" text-anchor="middle">= 24 litre</text>

  <text x="682" y="70" font-size="32" fill="#2F5D2D" text-anchor="middle">YUVARLAK KAP</text>
  <ellipse cx="682" cy="130" rx="110" ry="26" fill="#E3D3B8"/>
  <path d="M572 130 L572 300 A110 26 0 0 0 792 300 L792 130" fill="#5B6B57"/>
  <path d="M572 200 L572 300 A110 26 0 0 0 792 300 L792 200 A110 26 0 0 1 572 200 Z" fill="#9CC3D9" opacity="0.85"/>
  <path d="M682 130 L792 130" stroke="#2F5D2D" stroke-width="4"/>
  <text x="737" y="120" font-size="20" fill="#2F5D2D" text-anchor="middle">r</text>
  <text x="682" y="420" font-size="24" fill="#2F5D2D" text-anchor="middle">3,14 × r × r × su</text>
  <text x="682" y="455" font-size="24" fill="#2F5D2D" text-anchor="middle">yüksekliği ÷ 1000</text>
  <text x="682" y="520" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">Örnek: çap 30 cm (r = 15),</text>
  <text x="682" y="555" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">su 25 cm</text>
  <text x="682" y="600" font-size="30" fill="#2F5D2D" text-anchor="middle">≈ 17,7 litre</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Tüm ölçüler <tspan fill="#2F5D2D" font-weight="800">santimetre</tspan>; r = çapın yarısı.</text>
  <text x="20" y="755">Yükseklik <tspan fill="#2F5D2D" font-weight="800">kabın değil, suyun</tspan> yüksekliği.</text>
 </g>
</svg></div>"""

h4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Litreden<br>doza</h2>
<div class="card" style="padding:20px 32px"><div class="ic">📏</div><p style="font-size:29px"><b>İç ölçüleri al:</b> duvar kalınlığını katma, suyun yüksekliğini ölç.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧮</div><p style="font-size:29px"><b>Litreyi bul,</b> etiketteki dozla çarp. Ör. doz 2 ml/L ise 24 L × 2 = <span class="hl">48 ml.</span></p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🅰️</div><p style="font-size:29px"><b>A+B gübrede</b> bu miktar her biri için ayrı hesaplanır; ayrı ayrı ekle.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">⚡</div><p style="font-size:29px"><b>Karıştır, EC ve pH'ı ölç.</b> Hesap başlangıçtır, ölçüm son sözü söyler.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🖊️</div><p style="font-size:29px"><b>Litreyi deponun üstüne yaz;</b> her seferinde yeniden hesaplama.</p></div></div>"""

h5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🪣</div><p style="font-size:29px"><b>Kova aşağı doğru daralıyorsa</b> formül yaklaşık kalır; en kesini ölçü kabıyla doldurmak.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📍</div><p style="font-size:29px"><b>Doldururken her litrede</b> (ya da 5 litrede) kabın dışına <span class="hl">çizgi çek.</span></p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪨</div><p style="font-size:29px"><b>Depoda hidroton ya da kök varsa</b> yer kaplar; içindeki su hesaptan azdır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💧</div><p style="font-size:29px"><b>Tamamlarken eklediğin</b> suyun litresini deftere yaz.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📐</div><p style="font-size:29px"><b>Milimetre ile santimetreyi</b> karıştırma; sonuç 10 katı şaşar.</p></div></div>"""

h6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">📏</div><p style="font-size:33px"><b>Suyun</b> yüksekliğini ölç.</p></div>
<div class="card"><div class="ic">🧮</div><p style="font-size:33px">cm³ <b>÷ 1000 = litre.</b></p></div>
<div class="card"><div class="ic">🧴</div><p style="font-size:33px">Litre × <b>etiketteki doz.</b></p></div>
<div class="card"><div class="ic">⚡</div><p style="font-size:33px">Sonra <span class="hl">EC ve pH</span> ile doğrula.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Senin deponda kaç litre var?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">Kuzukulağı<br>neden bu<br>kadar ekşi? 🍃</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Ekşiliğini büyük ölçüde yapraktaki <span class="hl">oksalik asit</span> verir. Ravent ve karabuğdayla da <b>aynı ailedendir.</b></p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🌿</div><p style="font-size:40px"><b>Topraksız kuzukulağı nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([k1, k2, k3, k4, k5, k6], "gun37/kuzukulagi")
    render_post([h1, h2, h3, h4, h5, h6], "gun37/hacim")
    render_story(story, "gun37/hikaye")
