import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ BİBERİYE ----------
b1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ BİBERİYE</span>
<h1 style="margin-top:50px">Islak kökü<br>hiç sevmez 🌿</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Akdeniz'in kokulu çalısı<br><span class="hl">topraksızda da yetişir.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(620 0)">
  <path d="M110 245 L110 40" stroke="#7A5A3A" stroke-width="10" stroke-linecap="round"/>
  <path d="M110 170 L50 90 M110 130 L175 60" stroke="#7A5A3A" stroke-width="7" stroke-linecap="round"/>
  <g stroke="#4E7D2E" stroke-width="9" stroke-linecap="round">
   <path d="M110 60 L85 45 M110 60 L135 45 M110 90 L82 78 M110 90 L138 78 M110 120 L84 110 M110 120 L136 110 M110 200 L86 190 M110 200 L134 190"/>
   <path d="M70 115 L48 112 M70 115 L66 92 M58 100 L40 92 M150 90 L170 98 M150 90 L148 68 M165 72 L186 70"/>
  </g>
  <g fill="#8E9BD6"><circle cx="110" cy="35" r="7"/><circle cx="52" cy="84" r="6"/><circle cx="178" cy="55" r="6"/></g>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Süzek ortam + bol ışık →</text><text x="0" y="160" fill="#7A6A52" font-size="26">kokulu, sağlıklı dallar</text></g>
</svg></div>"""

b2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Adaçayının<br>akrabası</h2>
<p>Biberiye <b>ballıbabagiller</b> ailesindendir; nane, kekik ve fesleğenle akrabadır.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">🏷️</div><p style="font-size:30px"><b>Bilimsel adı</b> 2017'den beri <i>Salvia rosmarinus</i>; eski adı <i>Rosmarinus officinalis</i>.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌳</div><p style="font-size:30px"><b>Çok yıllık, her dem yeşil</b> bir çalıdır; gövdesi zamanla odunlaşır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🍃</div><p style="font-size:30px"><b>Yaprakları dar ve iğne gibidir;</b> altı grimsi, kenarları içe kıvrıktır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">☀️</div><p style="font-size:30px"><b>Akdeniz bitkisidir;</b> bol ışık ve <span class="hl">havadar kök</span> ister.</p></div></div>"""

b3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Çelikle<br>çoğaltma</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g transform="translate(90 60)">
  <path d="M120 40 L120 330" stroke="#6BA34A" stroke-width="10" stroke-linecap="round"/>
  <g stroke="#4E7D2E" stroke-width="9" stroke-linecap="round">
   <path d="M120 60 L95 45 M120 60 L145 45 M120 95 L92 82 M120 95 L148 82 M120 130 L92 118 M120 130 L148 118 M120 165 L94 154 M120 165 L146 154"/>
  </g>
  <g stroke="#C9B48F" stroke-width="5" stroke-linecap="round" stroke-dasharray="6 8">
   <path d="M120 210 L95 200 M120 210 L145 200 M120 250 L95 240 M120 250 L145 240"/>
  </g>
  <path d="M95 345 L145 330" stroke="#C0392B" stroke-width="5" stroke-dasharray="10 7"/>
  <rect x="40" y="380" width="160" height="170" rx="16" fill="#D6EAF2" stroke="#8FB8C8" stroke-width="4"/>
  <path d="M120 370 L120 470" stroke="#6BA34A" stroke-width="10"/>
  <g stroke="#E8DCC2" stroke-width="5" stroke-linecap="round"><path d="M120 470 L95 520 M120 470 L148 515 M120 480 L120 530"/></g>
 </g>
 <g font-family="Poppins" font-weight="700" font-size="26" fill="#2F5D2D">
  <path d="M250 130 L480 110" stroke="#B59A6E" stroke-width="4"/>
  <text x="490" y="100">1. Taze, yeşil uç</text><text x="490" y="135" font-size="22" fill="#7A6A52" font-weight="600">yaklaşık 10-15 cm</text>
  <path d="M250 290 L480 270" stroke="#B59A6E" stroke-width="4"/>
  <text x="490" y="260">2. Alt yaprakları</text><text x="490" y="295">temizle</text><text x="490" y="330" font-size="22" fill="#7A6A52" font-weight="600">suda kalan yaprak çürür</text>
  <path d="M250 500 L480 470" stroke="#B59A6E" stroke-width="4"/>
  <text x="490" y="460">3. Suya ya da</text><text x="490" y="495">nemli perlite koy</text><text x="490" y="530" font-size="22" fill="#7A6A52" font-weight="600">köklenme haftalar sürebilir</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Tohumdan zor ve yavaş çıkar; <tspan fill="#2F5D2D" font-weight="800">çelik</tspan></text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">hem kolay hem ana bitkinin aynısı.</tspan></text>
 </g>
</svg></div>"""

b4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Köklenmeden<br>hasada</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌱</div><p style="font-size:29px"><b>Kökler birkaç cm olunca</b> çeliği file saksıya al, hidroton ya da perlitle sabitle.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💧</div><p style="font-size:29px"><b>En uygunu damla ya da gel-git</b> + perlit/hidroton gibi <span class="hl">süzek ortam.</span></p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🫧</div><p style="font-size:29px"><b>DWC'de risk daha yüksek;</b> hava taşı ve serin su şart.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💡</div><p style="font-size:29px"><b>Bol ışık ver;</b> az ışıkta dallar incelir, koku zayıflar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Taze yeşil uçlardan</b> kes; bir seferde bitkinin üçte birinden fazlasını alma.</p></div></div>"""

b5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🟤</div><p style="font-size:29px"><b>Kahverengi, kaygan kök</b> çürüme demektir; çoğu zaman sürekli ıslaklıktan olur.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪵</div><p style="font-size:29px"><b>Odunlu kısma kadar kesme;</b> yaşlı odundan zor sürgün verir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">⚪</div><p style="font-size:29px"><b>Beyaz pudra gibi leke</b> külleme olabilir; havasız ve nemli ortamda artar, fan kullan.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🕷️</div><p style="font-size:29px"><b>Kuru ve sıcak odada</b> kırmızı örümcek çıkabilir; yaprak altlarına bak.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💜</div><p style="font-size:29px"><b>Açık mavi-mor çiçekleri</b> yenir ve <span class="hl">arılar çok sever.</span></p></div></div>"""

b6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">✂️</div><p style="font-size:33px"><b>Çelikle</b> çoğalt.</p></div>
<div class="card"><div class="ic">💧</div><p style="font-size:33px"><b>Süzek ortam,</b> havadar kök.</p></div>
<div class="card"><div class="ic">☀️</div><p style="font-size:33px"><b>Bol ışık,</b> güçlü koku.</p></div>
<div class="card"><div class="ic">🌿</div><p style="font-size:33px"><span class="hl">Yeşil uçlardan</span> hasat.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Biberiyeyi en çok hangi<br>yemekte kullanıyorsun?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: FİDE BOYLANMASI ----------
c1 = """<div class="pad" style="padding-top:150px">
<span class="tag">FİDE BOYLANMASI</span>
<h1 style="margin-top:50px;font-size:88px">Fiden neden<br>ip gibi<br>uzuyor? 🌱</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Bitki ışığa uzanıyor;<br><span class="hl">sebep çoğu zaman ışık.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(560 0)">
  <path d="M60 240 C60 170 70 100 60 20" stroke="#B8C98A" stroke-width="7" fill="none"/>
  <path d="M60 25 C35 15 25 25 20 35 C40 38 52 32 60 25 Z M60 25 C85 15 95 25 100 35 C80 38 68 32 60 25 Z" fill="#B8C98A"/>
  <path d="M230 240 L230 150" stroke="#4E7D2E" stroke-width="12"/>
  <path d="M230 155 C190 140 175 115 175 100 C210 105 225 125 230 155 Z M230 155 C270 140 285 115 285 100 C250 105 235 125 230 155 Z" fill="#4E8A3C"/>
  <g font-family="Poppins" font-size="22" font-weight="700" fill="#7A6A52" text-anchor="middle"><text x="60" y="238" dy="0" opacity="0">.</text></g>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Solgun, ince, devrik →</text><text x="0" y="160" fill="#7A6A52" font-size="26">yerine kısa ve tıknaz fide</text></g>
</svg></div>"""

c2 = """<div class="pad" style="padding-top:150px">
<span class="tag">NEDEN?</span>
<h2>Uzamanın<br>sebepleri</h2>
<div class="card" style="padding:22px 32px"><div class="ic">💡</div><p style="font-size:30px"><b>Az ışık:</b> en yaygın sebep. Lamba çok uzak ya da pencere önü yetersiz.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌡️</div><p style="font-size:30px"><b>Fazla sıcak:</b> ışık azken sıcaklık yüksekse fide daha da hızlı uzar.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌾</div><p style="font-size:30px"><b>Sık ekim:</b> fideler birbirini gölgeler, hepsi yukarı yarışır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🫙</div><p style="font-size:30px"><b>Örtüyü geç kaldırmak:</b> çimlenince kapak/streç kalırsa fide <span class="hl">karanlıkta uzar.</span></p></div></div>"""

c3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Uzak ışık,<br>uzun fide</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <rect x="80" y="40" width="300" height="26" rx="8" fill="#7A6A52"/>
  <path d="M110 66 L70 520 M350 66 L390 520" stroke="#F7D98B" stroke-width="3" opacity="0.6"/>
  <g transform="translate(0 0)">
   <rect x="110" y="520" width="240" height="60" rx="10" fill="#E3D3B8"/>
   <path d="M170 520 C170 450 180 380 172 300" stroke="#B8C98A" stroke-width="6" fill="none"/>
   <path d="M172 305 C152 295 142 300 138 310 C155 313 165 310 172 305 Z M172 305 C192 295 202 300 206 310 C189 313 179 310 172 305 Z" fill="#B8C98A"/>
   <path d="M290 520 C290 440 300 380 285 310" stroke="#B8C98A" stroke-width="6" fill="none"/>
   <path d="M285 315 C265 305 255 310 251 320 C268 323 278 320 285 315 Z M285 315 C305 305 315 310 319 320 C302 323 292 320 285 315 Z" fill="#B8C98A"/>
  </g>
  <text x="230" y="620" font-size="26" fill="#C0392B" text-anchor="middle">Çok uzak</text>

  <rect x="530" y="330" width="300" height="26" rx="8" fill="#7A6A52"/>
  <path d="M560 356 L540 520 M800 356 L820 520" stroke="#F7D98B" stroke-width="3" opacity="0.8"/>
  <rect x="560" y="520" width="240" height="60" rx="10" fill="#E3D3B8"/>
  <path d="M620 520 L620 450" stroke="#4E7D2E" stroke-width="10"/>
  <path d="M620 455 C590 440 580 425 578 412 C605 415 615 432 620 455 Z M620 455 C650 440 660 425 662 412 C635 415 625 432 620 455 Z" fill="#4E8A3C"/>
  <path d="M740 520 L740 450" stroke="#4E7D2E" stroke-width="10"/>
  <path d="M740 455 C710 440 700 425 698 412 C725 415 735 432 740 455 Z M740 455 C770 440 780 425 782 412 C755 415 745 432 740 455 Z" fill="#4E8A3C"/>
  <text x="680" y="620" font-size="26" fill="#2F5D2D" text-anchor="middle">Uygun mesafe</text>
  <text x="680" y="140" font-size="24" fill="#7A6A52" font-weight="600" text-anchor="middle">Mesafe için</text>
  <text x="680" y="175" font-size="24" fill="#7A6A52" font-weight="600" text-anchor="middle">üretici tablosuna bak</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Işık zayıfsa fide <tspan fill="#2F5D2D" font-weight="800">enerjisini boya verir,</tspan></text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">gövdesi ince ve zayıf kalır.</tspan></text>
 </g>
</svg></div>"""

c4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Tıknaz fide<br>için</h2>
<div class="card" style="padding:20px 32px"><div class="ic">👀</div><p style="font-size:29px"><b>İlk filiz görününce</b> örtüyü kaldır ve fideyi hemen ışığa al.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💡</div><p style="font-size:29px"><b>LED'i üreticinin önerdiği</b> mesafeye getir; yapraklar ağarırsa biraz uzaklaştır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌡️</div><p style="font-size:29px"><b>Çimlenmeden sonra</b> ortamı biraz <span class="hl">serin tut;</span> özellikle geceleri.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌀</div><p style="font-size:29px"><b>Hafif bir fan</b> fideyi sallar; hareket gövdeyi kalınlaştırır, küfü de azaltır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Sık çıkanları seyrelt;</b> pencere önündeysen kabı her gün çevir.</p></div></div>"""

c5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🧪</div><p style="font-size:29px"><b>Fazla gübre</b> uzamayı düzeltmez; fide döneminde hafif çözelti yeterlidir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌙</div><p style="font-size:29px"><b>Işığı 7/24 açık bırakmak</b> çözüm değil; çoğu bitki karanlık dönem de ister.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🍅</div><p style="font-size:29px"><b>Uzamış domates</b> gövdesinden kök verebilir; damla + cocopeat'te biraz derine yerleştirilebilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💧</div><p style="font-size:29px"><b>Gövdeyi suya gömme;</b> DWC ve Kratky'de çürür. Hidrotonla destekle.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔁</div><p style="font-size:29px"><b>Çok devrilmiş yeşillik</b> fidesinde <span class="hl">yeniden ekmek</span> çoğu zaman daha iyidir.</p></div></div>"""

c6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">💡</div><p style="font-size:33px">Önce <b>ışığı</b> kontrol et.</p></div>
<div class="card"><div class="ic">🫙</div><p style="font-size:33px">Filizlenince <b>örtüyü kaldır.</b></p></div>
<div class="card"><div class="ic">🌡️</div><p style="font-size:33px"><b>Serin</b> ortam, hafif fan.</p></div>
<div class="card"><div class="ic">🌾</div><p style="font-size:33px"><span class="hl">Sık ekme,</span> seyrelt.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Senin fidelerin de uzadı mı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">Biberiye<br>artık bir<br>adaçayı 🌿</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">2017'de bilim insanları biberiyeyi <span class="hl">adaçayı cinsine</span> taşıdı. Yeni adı: <b><i>Salvia rosmarinus.</i></b></p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🌿</div><p style="font-size:40px"><b>Topraksız biberiye nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([b1, b2, b3, b4, b5, b6], "gun39/biberiye")
    render_post([c1, c2, c3, c4, c5, c6], "gun39/boylanma")
    render_story(story, "gun39/hikaye")
