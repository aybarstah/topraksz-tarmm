import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ KEKİK ----------
k1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ KEKİK</span>
<h1 style="margin-top:50px">Kekik suyu<br>sever mi?<br>Pek değil 🌿</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Topraksızda da kuralı aynı:<br><span class="hl">kök ıslak değil, havadar.</span></p>
<svg width="912" height="260" viewBox="0 0 912 260" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(640 0)">
  <rect x="30" y="170" width="200" height="80" rx="12" fill="#5B6B57"/>
  <g fill="#C9B48E"><circle cx="70" cy="178" r="16"/><circle cx="105" cy="172" r="16"/><circle cx="140" cy="178" r="16"/><circle cx="175" cy="172" r="16"/><circle cx="205" cy="178" r="14"/></g>
  <g stroke="#7A5A3A" stroke-width="7" fill="none" stroke-linecap="round">
   <path d="M130 170 C120 130 100 100 80 60"/><path d="M130 170 C140 130 160 100 185 65"/><path d="M130 170 C130 120 130 80 130 30"/>
  </g>
  <g fill="#6FA84B">
   <ellipse cx="80" cy="60" rx="10" ry="6"/><ellipse cx="92" cy="85" rx="10" ry="6"/><ellipse cx="70" cy="80" rx="10" ry="6"/><ellipse cx="105" cy="110" rx="10" ry="6"/>
   <ellipse cx="185" cy="65" rx="10" ry="6"/><ellipse cx="172" cy="90" rx="10" ry="6"/><ellipse cx="195" cy="88" rx="10" ry="6"/><ellipse cx="158" cy="115" rx="10" ry="6"/>
   <ellipse cx="130" cy="30" rx="10" ry="6"/><ellipse cx="118" cy="55" rx="10" ry="6"/><ellipse cx="142" cy="55" rx="10" ry="6"/><ellipse cx="118" cy="85" rx="10" ry="6"/><ellipse cx="142" cy="85" rx="10" ry="6"/>
  </g>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="130">Akdeniz bitkisi →</text><text x="0" y="170" fill="#7A6A52" font-size="26">güneş, süzek ortam, hava akışı</text></g>
</svg></div>"""

k2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Tek bir<br>"kekik" yok!</h2>
<p>Türkiye'de <b>kekik</b> adı birden fazla bitki için kullanılır: <b><i>Thymus</i></b> (bahçe kekiği) ve <b><i>Origanum</i></b> türleri gibi. Hepsi <b>ballıbabagiller</b> ailesindendir.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">🌱</div><p style="font-size:30px"><b>Çok yıllıktır;</b> zamanla gövdesi odunlaşır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">☀️</div><p style="font-size:30px"><b>Güneş ve ışık sever;</b> az ışıkta uzar, aroması zayıflar.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">💧</div><p style="font-size:30px"><b>Sürekli ıslak kök</b> <span class="hl">çürümeye</span> davetiyedir.</p></div></div>"""

k3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Hangi sistem<br>daha uygun?</h2>
<svg width="912" height="760" viewBox="0 0 912 760">
 <g font-family="Poppins" font-weight="700">
 <rect x="20" y="20" width="420" height="470" rx="26" fill="#FFF9EE"/>
 <rect x="472" y="20" width="420" height="470" rx="26" fill="#FFF9EE"/>
 <text x="230" y="80" font-size="34" text-anchor="middle" fill="#3C6E3A">✅ Damla / gel-git</text>
 <text x="682" y="80" font-size="34" text-anchor="middle" fill="#B5683E">⚠️ Sürekli suda</text>
 <!-- sol: saksı + perlit + damlatıcı -->
 <path d="M150 230 L310 230 L290 400 L170 400 Z" fill="#5B6B57"/>
 <g fill="#E8E4DA"><circle cx="180" cy="250" r="9"/><circle cx="205" cy="262" r="9"/><circle cx="232" cy="250" r="9"/><circle cx="258" cy="262" r="9"/><circle cx="285" cy="250" r="9"/><circle cx="195" cy="290" r="9"/><circle cx="225" cy="300" r="9"/><circle cx="255" cy="290" r="9"/><circle cx="280" cy="305" r="9"/></g>
 <path d="M230 230 C222 190 206 165 190 140 M230 230 C238 190 254 165 270 140 M230 230 L230 125" stroke="#7A5A3A" stroke-width="6" fill="none" stroke-linecap="round"/>
 <g fill="#6FA84B"><ellipse cx="190" cy="140" rx="11" ry="7"/><ellipse cx="270" cy="140" rx="11" ry="7"/><ellipse cx="230" cy="125" rx="11" ry="7"/><ellipse cx="208" cy="170" rx="11" ry="7"/><ellipse cx="252" cy="170" rx="11" ry="7"/></g>
 <path d="M60 150 L60 110 L130 110 L130 215" stroke="#3C6E3A" stroke-width="7" fill="none"/>
 <circle cx="130" cy="222" r="8" fill="#7FB0C9"/>
 <path d="M200 410 L200 440 M230 410 L230 450 M260 410 L260 440" stroke="#7FB0C9" stroke-width="6" stroke-linecap="round"/>
 <!-- sağ: kökler sürekli suda -->
 <rect x="560" y="300" width="250" height="140" rx="10" fill="#5B6B57"/>
 <rect x="572" y="315" width="226" height="115" rx="6" fill="#7FB0C9"/>
 <path d="M650 260 L720 260 L712 330 L658 330 Z" fill="#3F4B3C"/>
 <path d="M685 260 C677 220 661 195 645 170 M685 260 C693 220 709 195 725 170 M685 260 L685 155" stroke="#7A5A3A" stroke-width="6" fill="none" stroke-linecap="round"/>
 <g fill="#A7B36B"><ellipse cx="645" cy="170" rx="11" ry="7"/><ellipse cx="725" cy="170" rx="11" ry="7"/><ellipse cx="685" cy="155" rx="11" ry="7"/></g>
 <g stroke="#9C7B54" stroke-width="5"><path d="M672 330 L664 410"/><path d="M685 330 L685 420"/><path d="M698 330 L706 410"/></g>
 </g>
 <g font-family="Poppins" font-size="27" font-weight="600" fill="#2E3B2A">
 <text x="230" y="540" text-anchor="middle">Perlit, hidroton gibi</text><text x="230" y="576" text-anchor="middle">süzek ortam; arada</text><text x="230" y="612" text-anchor="middle">kök havayla buluşur</text>
 <text x="682" y="540" text-anchor="middle">DWC / Kratky olabilir</text><text x="682" y="576" text-anchor="middle">ama kök çürümesi</text><text x="682" y="612" text-anchor="middle">riski daha yüksek</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="700">Suda denersen: <tspan fill="#2F5D2D" font-weight="800">hava taşı + serin su</tspan> şart.</text>
 </g>
</svg></div>"""

k4 = """<div class="pad" style="padding-top:150px">
<span class="tag">BAŞLANGIÇ</span>
<h2 style="font-size:60px;margin:22px 0 26px">Tohum mu,<br>çelik mi?</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌰</div><p style="font-size:29px"><b>Tohumu çok küçüktür;</b> küpün üstüne serp, derine gömme. Çimlenme yavaş olabilir, sabırlı ol.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Çelik daha hızlı yol:</b> sağlıklı bir bitkiden odunlaşmamış, taze bir uç kes.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🍃</div><p style="font-size:29px"><b>Alt yaprakları temizle,</b> çeliği nemli perlit ya da kaya yünü küpe dik.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">⏳</div><p style="font-size:29px"><b>Köklenme haftalar sürebilir;</b> ortamı <span class="hl">nemli tut ama çamurlaştırma.</span></p></div></div>"""

k5 = """<div class="pad" style="padding-top:150px">
<span class="tag">HASAT &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Yeşil, taze dallardan kes;</b> çıplak odunlu kısma kadar inme, oradan zor sürer.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌸</div><p style="font-size:29px"><b>Aroma çiçeklenme öncesinde</b> güçlüdür; kurutmalık hasadı o zaman yap.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🟤</div><p style="font-size:29px"><b>Kahverengi, kayganlaşan kök</b> çürüme belirtisidir; sulamayı ve havalanmayı gözden geçir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🕷️</div><p style="font-size:29px"><b>Kuru, sıcak ortamda</b> <span class="hl">kırmızı örümceğe</span> karşı yaprak altlarına bak.</p></div></div>"""

k6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">☀️</div><p style="font-size:33px"><b>Bol ışık</b>, aroma için şart.</p></div>
<div class="card"><div class="ic">🪨</div><p style="font-size:33px"><b>Süzek ortam</b> + damla ya da gel-git.</p></div>
<div class="card"><div class="ic">✂️</div><p style="font-size:33px"><b>Çelikle</b> başlamak daha hızlı.</p></div>
<div class="card"><div class="ic">🌿</div><p style="font-size:33px">Odunlu kısma <span class="hl">kadar kesme.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sen kekiği en çok neyde kullanıyorsun: çayda mı, yemekte mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: TOHUM SEÇİMİ VE SAKLAMA ----------
t1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOHUM REHBERİ</span>
<h1 style="margin-top:50px">Hasat,<br>paketi okurken<br>başlar 🌱</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Doğru tohum, doğru saklama:<br><span class="hl">daha az boş küp.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(640 0)">
  <path d="M30 20 L250 20 L240 240 L40 240 Z" fill="#FFF9EE" stroke="#C9B48E" stroke-width="4"/>
  <path d="M30 20 L250 20 L246 60 L34 60 Z" fill="#3C6E3A"/>
  <g font-family="Poppins" font-size="20" font-weight="700" fill="#2F5D2D"><text x="58" y="100">Çeşit adı</text><text x="60" y="140">F1 mi, değil mi?</text><text x="60" y="180">Paketleme tarihi</text><text x="60" y="220" fill="#7A6A52">Ekim zamanı</text></g>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Paketin arkası →</text><text x="0" y="160" fill="#7A6A52" font-size="26">en değerli bilgi orada</text></g>
</svg></div>"""

t2 = """<div class="pad" style="padding-top:150px">
<span class="tag">F1 Mİ?</span>
<h2>F1, açık tozlaşan,<br>kaplı tohum</h2>
<div class="card" style="padding:22px 32px"><div class="ic">🧬</div><p style="font-size:30px"><b>F1 hibrit:</b> iki farklı ebeveynin kontrollü melezi. Bitkisi tek tip olur ama <span class="hl">ondan alınan tohum</span> aynı özellikleri vermeyebilir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌾</div><p style="font-size:30px"><b>Açık tozlaşan (yerel) çeşit:</b> tohumu alınıp yeniden ekilebilir; yakında başka çeşit varsa karışabilir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">⚪</div><p style="font-size:30px"><b>Kaplı (peletli) tohum:</b> marul gibi küçük tohumlar kolay ekilsin diye kaplanır; kabuğun çözülmesi için <b>yeterli nem</b> ister.</p></div></div>"""

t3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Kendi çimlenme<br>testini yap</h2>
<svg width="912" height="760" viewBox="0 0 912 760">
 <g font-family="Poppins" font-weight="700">
 <rect x="20" y="20" width="270" height="420" rx="26" fill="#FFF9EE"/>
 <rect x="321" y="20" width="270" height="420" rx="26" fill="#FFF9EE"/>
 <rect x="622" y="20" width="270" height="420" rx="26" fill="#FFF9EE"/>
 <text x="155" y="80" font-size="40" text-anchor="middle" fill="#3C6E3A">1</text>
 <text x="456" y="80" font-size="40" text-anchor="middle" fill="#3C6E3A">2</text>
 <text x="757" y="80" font-size="40" text-anchor="middle" fill="#3C6E3A">3</text>
 <!-- 1: kağıt havlu + 10 tohum -->
 <rect x="60" y="170" width="190" height="200" rx="10" fill="#E8F0F4" stroke="#7FB0C9" stroke-width="4"/>
 <g fill="#9C7B54"><circle cx="100" cy="220" r="8"/><circle cx="155" cy="220" r="8"/><circle cx="210" cy="220" r="8"/><circle cx="100" cy="270" r="8"/><circle cx="155" cy="270" r="8"/><circle cx="210" cy="270" r="8"/><circle cx="100" cy="320" r="8"/><circle cx="155" cy="320" r="8"/><circle cx="210" cy="320" r="8"/><circle cx="155" cy="350" r="8"/></g>
 <!-- 2: katla, poşet -->
 <rect x="361" y="160" width="190" height="230" rx="16" fill="none" stroke="#C9B48E" stroke-width="5" stroke-dasharray="12 8"/>
 <rect x="381" y="200" width="150" height="150" rx="10" fill="#E8F0F4" stroke="#7FB0C9" stroke-width="4"/>
 <text x="456" y="290" font-size="54" text-anchor="middle">💧</text>
 <!-- 3: çimlenen say -->
 <rect x="662" y="170" width="190" height="200" rx="10" fill="#E8F0F4" stroke="#7FB0C9" stroke-width="4"/>
 <g stroke="#3C6E3A" stroke-width="4" fill="none">
  <path d="M700 225 q8 -18 18 -22"/><path d="M755 225 q8 -18 18 -22"/><path d="M810 225 q8 -18 18 -22"/>
  <path d="M700 275 q8 -18 18 -22"/><path d="M755 275 q8 -18 18 -22"/><path d="M810 275 q8 -18 18 -22"/>
  <path d="M700 325 q8 -18 18 -22"/><path d="M755 325 q8 -18 18 -22"/>
 </g>
 <g fill="#9C7B54"><circle cx="700" cy="225" r="8"/><circle cx="755" cy="225" r="8"/><circle cx="810" cy="225" r="8"/><circle cx="700" cy="275" r="8"/><circle cx="755" cy="275" r="8"/><circle cx="810" cy="275" r="8"/><circle cx="700" cy="325" r="8"/><circle cx="755" cy="325" r="8"/><circle cx="810" cy="325" r="8"/><circle cx="755" cy="352" r="8"/></g>
 </g>
 <g font-family="Poppins" font-size="27" font-weight="600" fill="#2E3B2A">
 <text x="155" y="500" text-anchor="middle">Nemli kâğıt havluya</text><text x="155" y="536" text-anchor="middle">10 tohum diz</text>
 <text x="456" y="500" text-anchor="middle">Katla, poşete koy,</text><text x="456" y="536" text-anchor="middle">ılık yerde beklet</text>
 <text x="757" y="500" text-anchor="middle">Çimleneni say:</text><text x="757" y="536" text-anchor="middle">8 tane = yaklaşık %80</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="650">Süre türe göre değişir: <tspan fill="#2F5D2D" font-weight="800">roka birkaç gün,</tspan></text>
  <text x="20" y="690">maydanoz haftalar sürebilir.</text>
 </g>
</svg></div>"""

t4 = """<div class="pad" style="padding-top:150px">
<span class="tag">SEÇİM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Topraksız için<br>çeşit seçerken</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🏠</div><p style="font-size:29px"><b>Sera / kapalı alan çeşidi</b> ara; pakette ya da katalogda genelde yazar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌼</div><p style="font-size:29px"><b>Yeşilliklerde</b> marul, ıspanak, roka için <b>geç çiçeğe kalkan</b> çeşitler daha uzun hasat verir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🥒</div><p style="font-size:29px"><b>Salatalıkta</b> kapalı alanda arı yoksa <b>partenokarpik</b> çeşit işini kolaylaştırır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📅</div><p style="font-size:29px"><b>Paketleme tarihine</b> bak; <span class="hl">taze tohum</span> daha iyi çimlenir.</p></div></div>"""

t5 = """<div class="pad" style="padding-top:150px">
<span class="tag">SAKLAMA</span>
<h2 style="font-size:60px;margin:22px 0 26px">Tohumu<br>nasıl saklamalı?</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌑</div><p style="font-size:29px"><b>Serin, kuru ve karanlık</b> yer: nem ve sıcak tohumun ömrünü kısaltır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🫙</div><p style="font-size:29px"><b>Hava geçirmez kap</b> kullan; içine bir paket <b>silika jel</b> koyabilirsin.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">❄️</div><p style="font-size:29px"><b>Buzdolabında saklarsan</b> kabı oda sıcaklığına gelince aç; yoksa <span class="hl">yoğuşma</span> olur.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🏷️</div><p style="font-size:29px"><b>Etiketle:</b> tür, çeşit, tarih. Soğan gibi bazı tohumlar <b>kısa ömürlüdür</b>, önce onları kullan.</p></div></div>"""

t6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🧬</div><p style="font-size:33px"><b>F1'den</b> alınan tohum aynı çıkmayabilir.</p></div>
<div class="card"><div class="ic">🧻</div><p style="font-size:33px">Eskimiş pakete <b>çimlenme testi</b> yap.</p></div>
<div class="card"><div class="ic">🏠</div><p style="font-size:33px"><b>Kapalı alana</b> uygun çeşit seç.</p></div>
<div class="card"><div class="ic">🌑</div><p style="font-size:33px"><b>Serin, kuru, karanlık</b> <span class="hl">sakla.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Çekmecende kaç yıllık tohum paketi var?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:88px">"Kekik"<br>tek bir bitki<br>değil! 🌿</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Türkiye'de <b>kekik</b> adı <i>Thymus</i> ve <i>Origanum</i> gibi <span class="hl">farklı cinslerden</span> bitkiler için kullanılır.</p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🌱</div><p style="font-size:40px"><b>Topraksız kekik nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([k1, k2, k3, k4, k5, k6], "gun26/kekik")
    render_post([t1, t2, t3, t4, t5, t6], "gun26/tohum")
    render_story(story, "gun26/hikaye")
