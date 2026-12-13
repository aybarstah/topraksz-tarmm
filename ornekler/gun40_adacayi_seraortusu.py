import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ ADAÇAYI ----------
a1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ ADAÇAYI</span>
<h1 style="margin-top:50px">Tüylü yaprak,<br>kuru ayak 🌿</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Kış çayının yıldızı<br><span class="hl">topraksızda da yetişir.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(600 0)">
  <path d="M120 245 L120 70" stroke="#7A5A3A" stroke-width="10" stroke-linecap="round"/>
  <path d="M120 180 L60 120 M120 150 L185 95" stroke="#8A9A6A" stroke-width="7" stroke-linecap="round"/>
  <g fill="#9DB08A" stroke="#7E9470" stroke-width="3">
   <ellipse cx="88" cy="70" rx="34" ry="16" transform="rotate(-35 88 70)"/>
   <ellipse cx="152" cy="70" rx="34" ry="16" transform="rotate(35 152 70)"/>
   <ellipse cx="45" cy="110" rx="30" ry="14" transform="rotate(-20 45 110)"/>
   <ellipse cx="198" cy="88" rx="30" ry="14" transform="rotate(20 198 88)"/>
   <ellipse cx="85" cy="185" rx="32" ry="15" transform="rotate(-15 85 185)"/>
   <ellipse cx="155" cy="185" rx="32" ry="15" transform="rotate(15 155 185)"/>
  </g>
  <g fill="#8E7CC3"><circle cx="120" cy="40" r="8"/><circle cx="120" cy="20" r="6"/></g>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Süzek ortam + bol ışık →</text><text x="0" y="160" fill="#7A6A52" font-size="26">kokulu, sağlıklı yapraklar</text></g>
</svg></div>"""

a2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Biberiyenin<br>yeni akrabası</h2>
<p>Adaçayı <b>ballıbabagiller</b> ailesindendir; biberiye ile aynı <b><i>Salvia</i></b> cinsindedir.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">🌳</div><p style="font-size:30px"><b>Çok yıllık bir yarı çalıdır;</b> alt gövdesi zamanla odunlaşır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🍃</div><p style="font-size:30px"><b>Yaprakları grimsi yeşil,</b> tüylü ve pürüzlüdür; gövdesi kare kesitlidir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🇹🇷</div><p style="font-size:30px"><b>Türkiye'de birçok yabani</b> adaçayı türü doğal olarak yetişir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">☀️</div><p style="font-size:30px"><b>Akdeniz ikliminden gelir;</b> bol ışık ve <span class="hl">havadar kök</span> ister.</p></div></div>"""

a3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Hangi adaçayı?<br>Yaprağa bak</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g transform="translate(120 70)">
  <path d="M110 420 L110 330" stroke="#8A9A6A" stroke-width="8" stroke-linecap="round"/>
  <path d="M110 335 C40 300 35 160 110 60 C185 160 180 300 110 335 Z" fill="#9DB08A" stroke="#7E9470" stroke-width="4"/>
  <path d="M110 330 L110 80" stroke="#7E9470" stroke-width="3"/>
  <g stroke="#7E9470" stroke-width="2"><path d="M110 140 L80 120 M110 140 L140 120 M110 190 L72 168 M110 190 L148 168 M110 240 L74 222 M110 240 L146 222 M110 290 L85 276 M110 290 L135 276"/></g>
 </g>
 <g transform="translate(500 70)">
  <path d="M130 420 L130 330" stroke="#8A9A6A" stroke-width="8" stroke-linecap="round"/>
  <path d="M130 335 C70 300 65 170 130 70 C195 170 190 300 130 335 Z" fill="#9DB08A" stroke="#7E9470" stroke-width="4"/>
  <path d="M120 345 C70 360 30 350 20 330 C45 318 90 322 120 345 Z" fill="#9DB08A" stroke="#7E9470" stroke-width="4"/>
  <path d="M140 345 C190 360 230 350 240 330 C215 318 170 322 140 345 Z" fill="#9DB08A" stroke="#7E9470" stroke-width="4"/>
  <path d="M130 330 L130 90" stroke="#7E9470" stroke-width="3"/>
 </g>
 <g font-family="Poppins" font-weight="700" font-size="28" fill="#2F5D2D" text-anchor="middle">
  <text x="230" y="545">Tıbbi adaçayı</text>
  <text x="230" y="580" font-size="22" fill="#7A6A52" font-weight="600" font-style="italic">Salvia officinalis</text>
  <text x="230" y="612" font-size="22" fill="#7A6A52" font-weight="600">tek parça, uzun yaprak</text>
  <text x="630" y="545">Anadolu adaçayı</text>
  <text x="630" y="580" font-size="22" fill="#7A6A52" font-weight="600" font-style="italic">Salvia fruticosa</text>
  <text x="630" y="612" font-size="22" fill="#7A6A52" font-weight="600">dipte çoğu zaman 2 küçük kulakçık</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">İkisi de topraksızda yetişir; bakımları</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">neredeyse aynıdır.</tspan></text>
 </g>
</svg></div>"""

a4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Tohumdan<br>ya da çelikten</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌱</div><p style="font-size:29px"><b>Tohum:</b> kaya yünü küpe 2-3 tohum; ılık ortamda çoğu zaman <span class="hl">1-3 haftada</span> çimlenir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Çelik:</b> taze, yeşil uçtan kes; alt yaprakları temizle, suda ya da nemli perlitte köklendir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💧</div><p style="font-size:29px"><b>En uygunu damla ya da gel-git</b> + perlit/hidroton gibi süzek ortam.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💡</div><p style="font-size:29px"><b>Bol ışık ver;</b> az ışıkta dallar uzar, koku zayıflar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌿</div><p style="font-size:29px"><b>Taze uçlardan hasat et;</b> bir seferde üçte birden fazlasını kesme. Uç alınca bitki dallanır.</p></div></div>"""

a5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🟤</div><p style="font-size:29px"><b>Sürekli ıslak kök</b> çürür; DWC'de risk yüksek, hava taşı ve serin su şart.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💦</div><p style="font-size:29px"><b>Tüylü yaprak nemi tutar;</b> yaprağı ıslatma, fanla hava akışı sağla. Yoksa külleme ve küf artar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪵</div><p style="font-size:29px"><b>Odunlu kısma kadar kesme;</b> yaşlı odundan zor sürgün verir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌬️</div><p style="font-size:29px"><b>Kurutmak için</b> demetleri gölgede, havadar yerde ters as; güneş kokuyu azaltır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">☕</div><p style="font-size:29px"><b>Çayını ölçülü iç;</b> çok fazla ve uzun süre tüketme. <span class="hl">Hamileysen doktoruna danış.</span></p></div></div>"""

a6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🌱</div><p style="font-size:33px"><b>Tohum</b> ya da <b>çelikle</b> başla.</p></div>
<div class="card"><div class="ic">💧</div><p style="font-size:33px"><b>Süzek ortam,</b> havadar kök.</p></div>
<div class="card"><div class="ic">🌀</div><p style="font-size:33px"><b>Hava akışı,</b> kuru yaprak.</p></div>
<div class="card"><div class="ic">✂️</div><p style="font-size:33px"><span class="hl">Taze uçlardan</span> hasat.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Adaçayını çay mı yaparsın,<br>yemekte mi kullanırsın?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: SERA ÖRTÜSÜ ----------
s1 = """<div class="pad" style="padding-top:150px">
<span class="tag">SERA ÖRTÜSÜ</span>
<h1 style="margin-top:50px;font-size:88px">Cam mı,<br>polikarbonat mı,<br>naylon mu? 🏡</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Örtü; ışığı, ısıyı ve<br><span class="hl">kışın faturayı belirler.</span></p>
<svg width="912" height="230" viewBox="0 0 912 230" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(600 10)">
  <path d="M10 210 L10 90 L140 10 L270 90 L270 210 Z" fill="#DDEBF0" stroke="#7FA7B5" stroke-width="6" stroke-linejoin="round"/>
  <path d="M140 10 L140 210 M10 90 L270 90" stroke="#7FA7B5" stroke-width="4"/>
  <g fill="#4E8A3C"><circle cx="60" cy="185" r="18"/><circle cx="110" cy="185" r="18"/><circle cx="170" cy="185" r="18"/><circle cx="220" cy="185" r="18"/></g>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="110">Doğru örtü →</text><text x="0" y="150" fill="#7A6A52" font-size="26">daha çok ışık, daha az ısı kaybı</text></g>
</svg></div>"""

s2 = """<div class="pad" style="padding-top:150px">
<span class="tag">NEDEN ÖNEMLİ?</span>
<h2>Örtünün<br>3 işi var</h2>
<div class="card" style="padding:22px 32px"><div class="ic">☀️</div><p style="font-size:30px"><b>Işığı içeri almak:</b> kışın günler kısa; örtünün geçirdiği her ışık bitkiye kazanç.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🔥</div><p style="font-size:30px"><b>Isıyı tutmak:</b> geceleri ısı en çok örtüden kaybolur.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌧️</div><p style="font-size:30px"><b>Hava şartlarına dayanmak:</b> rüzgâr, kar yükü, dolu ve güneşin UV ışınları.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">💰</div><p style="font-size:30px"><b>Seçim bir denge:</b> ucuz örtü sık yenilenir, pahalısı <span class="hl">sağlam iskelet</span> ister.</p></div></div>"""

s3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">3 örtü,<br>3 karakter</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <!-- cam -->
  <rect x="60" y="60" width="220" height="150" rx="6" fill="#DDEBF0" stroke="#7FA7B5" stroke-width="5"/>
  <path d="M90 90 L140 140 M120 80 L180 140" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>
  <text x="170" y="260" font-size="30" fill="#2F5D2D" text-anchor="middle">Cam</text>
  <g font-size="22" fill="#2E3B2A" font-weight="600" text-anchor="middle">
   <text x="170" y="305">✔ Çok iyi ışık</text><text x="170" y="340">✔ Uzun ömür</text>
   <text x="170" y="385" fill="#C0392B">✘ Ağır, kırılgan</text><text x="170" y="420" fill="#C0392B">✘ Pahalı</text>
  </g>
  <!-- polikarbonat -->
  <rect x="345" y="60" width="220" height="150" rx="6" fill="#EEF3F5" stroke="#7FA7B5" stroke-width="5"/>
  <path d="M345 100 L565 100 M345 170 L565 170" stroke="#7FA7B5" stroke-width="4"/>
  <g stroke="#7FA7B5" stroke-width="3"><path d="M385 100 L385 170 M425 100 L425 170 M465 100 L465 170 M505 100 L505 170 M545 100 L545 170"/></g>
  <text x="455" y="260" font-size="30" fill="#2F5D2D" text-anchor="middle">Polikarbonat</text>
  <g font-size="22" fill="#2E3B2A" font-weight="600" text-anchor="middle">
   <text x="455" y="305">✔ Hafif, dayanıklı</text><text x="455" y="340">✔ Hava boşluğu yalıtır</text>
   <text x="455" y="385" fill="#C0392B">✘ Zamanla sararır</text><text x="455" y="420" fill="#C0392B">✘ Kolay çizilir</text>
  </g>
  <!-- naylon -->
  <path d="M630 210 C650 140 720 70 740 60 C760 70 830 140 850 210" fill="#F0F5E6" stroke="#A9B98A" stroke-width="5"/>
  <path d="M655 210 C675 150 725 95 740 88 C755 95 805 150 825 210" fill="none" stroke="#A9B98A" stroke-width="3" stroke-dasharray="8 6"/>
  <text x="740" y="260" font-size="30" fill="#2F5D2D" text-anchor="middle">Sera naylonu</text>
  <g font-size="22" fill="#2E3B2A" font-weight="600" text-anchor="middle">
   <text x="740" y="305">✔ En ucuz</text><text x="740" y="340">✔ Kolay kurulur</text>
   <text x="740" y="385" fill="#C0392B">✘ Kısa ömürlü</text><text x="740" y="420" fill="#C0392B">✘ Tek kat soğuk</text>
  </g>
  <text x="455" y="500" font-size="24" fill="#7A6A52" font-weight="600" text-anchor="middle">Çift cidarlı polikarbonat ve çift kat şişirilmiş naylonda</text>
  <text x="455" y="535" font-size="24" fill="#7A6A52" font-weight="600" text-anchor="middle">aradaki hava katmanı ısı kaybını azaltır.</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Türkiye'deki seraların çoğu <tspan fill="#2F5D2D" font-weight="800">plastik örtülü;</tspan></text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">doğru naylon seçimi bu yüzden önemli.</tspan></text>
 </g>
</svg></div>"""

s4 = """<div class="pad" style="padding-top:150px">
<span class="tag">NAYLON ALIRKEN</span>
<h2 style="font-size:60px;margin:22px 0 26px">Etikette<br>bunlara bak</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🛡️</div><p style="font-size:29px"><b>UV katkılı olsun:</b> katkısız naylon güneşte çabuk gevrekleşip yırtılır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌙</div><p style="font-size:29px"><b>IR (termik) katkı:</b> geceleri ısı kaybını azaltır; soğuk bölgede faydalı.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💧</div><p style="font-size:29px"><b>Damlama önleyici (anti-drip):</b> yoğuşan su bitkiye damlamaz, ince film halinde kenara akar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌫️</div><p style="font-size:29px"><b>Difüz (ışık dağıtan):</b> ışığı yayar, gölgeyi ve <span class="hl">yaprak yanığını azaltır.</span></p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📏</div><p style="font-size:29px"><b>Kalınlık ve ömür</b> bilgisini satıcıdan iste; ürüne göre değişir.</p></div></div>"""

s5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🧽</div><p style="font-size:29px"><b>Kirli örtü ışığı keser;</b> kışın tozu ve yosunu yıka. Polikarbonatı aşındırıcıyla silme.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔄</div><p style="font-size:29px"><b>Polikarbonatın UV korumalı yüzü</b> dışa bakmalı; ters takılırsa çabuk bozulur.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🎐</div><p style="font-size:29px"><b>Gevşek naylon</b> rüzgârda çarpar ve yırtılır; sıkıca ger ve sabitle.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔥</div><p style="font-size:29px"><b>Güneşte ısınan boru</b> naylonu yıpratır; temas yerine bant ya da koruyucu kullan.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">❄️</div><p style="font-size:29px"><b>Karda çatıyı kontrol et;</b> biriken kar <span class="hl">iskeleti zorlar.</span></p></div></div>"""

s6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🪟</div><p style="font-size:33px"><b>Cam:</b> en iyi ışık, en pahalı.</p></div>
<div class="card"><div class="ic">🧱</div><p style="font-size:33px"><b>Polikarbonat:</b> iyi yalıtım.</p></div>
<div class="card"><div class="ic">🎞️</div><p style="font-size:33px"><b>Naylon:</b> ucuz, <span class="hl">katkısına bak.</span></p></div>
<div class="card"><div class="ic">🧽</div><p style="font-size:33px"><b>Temiz örtü</b> = daha çok ışık.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Senin seranın örtüsü ne?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">Adaçayının<br>adı "sağlık"<br>demek 🌿</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Bilimsel adı <b><i>Salvia</i></b>, Latince <span class="hl">"sağlıklı olmak, iyileşmek"</span> anlamındaki kelimeden gelir.</p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🌿</div><p style="font-size:40px"><b>Topraksız adaçayı nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([a1, a2, a3, a4, a5, a6], "gun40/adacayi")
    render_post([s1, s2, s3, s4, s5, s6], "gun40/seraortusu")
    render_story(story, "gun40/hikaye")
