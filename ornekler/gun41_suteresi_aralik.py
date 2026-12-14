import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ SU TERESİ ----------
t1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ SU TERESİ</span>
<h1 style="margin-top:50px">Akan suyu<br>seven yeşillik 💧</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Doğada derede yetişir,<br><span class="hl">topraksıza biçilmiş kaftan.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(560 0)">
  <path d="M0 215 C60 195 110 235 170 215 C230 195 280 235 340 215" fill="none" stroke="#7FA7B5" stroke-width="8" stroke-linecap="round"/>
  <path d="M20 240 C80 220 130 250 190 235 C250 220 290 250 340 238" fill="none" stroke="#A9C6D0" stroke-width="6" stroke-linecap="round"/>
  <path d="M40 205 C100 190 160 170 230 120 C260 95 280 70 300 40" fill="none" stroke="#6E8F4E" stroke-width="7" stroke-linecap="round"/>
  <g stroke="#E8E0D0" stroke-width="3"><path d="M90 200 L85 228 M95 200 L102 230 M170 165 L168 200 M175 165 L185 198"/></g>
  <g fill="#4E8A3C">
   <ellipse cx="70" cy="180" rx="22" ry="16"/><ellipse cx="120" cy="170" rx="18" ry="13"/>
   <ellipse cx="160" cy="140" rx="22" ry="16"/><ellipse cx="205" cy="115" rx="18" ry="13"/>
   <ellipse cx="245" cy="90" rx="22" ry="16"/><ellipse cx="290" cy="55" rx="24" ry="18"/>
  </g>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="110">Serin, temiz, hareketli su →</text><text x="0" y="150" fill="#7A6A52" font-size="26">gür ve acımsı yapraklar</text></g>
</svg></div>"""

t2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Tere ama<br>başka tere</h2>
<p>Su teresinin bilimsel adı <b><i>Nasturtium officinale</i></b>; <b>turpgiller</b> ailesindendir.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">🌱</div><p style="font-size:30px"><b>Tepside yetiştirilen tere</b> (<i>Lepidium sativum</i>) ayrı bir bitkidir; ikisi akrabadır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🏞️</div><p style="font-size:30px"><b>Doğada kaynak ve derelerde</b> yetişen çok yıllık bir su bitkisidir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌿</div><p style="font-size:30px"><b>Gövdesi içi boş,</b> yaprakları birkaç yaprakçıktan oluşur; uçtaki en büyüğüdür.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌶️</div><p style="font-size:30px"><b>Acımsı, hardalı andıran tadı</b> <span class="hl">turpgillerin kükürtlü bileşiklerinden</span> gelir.</p></div></div>"""

t3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Bir demetten<br>yeni bitki</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g transform="translate(90 60)">
  <path d="M60 120 L60 420 C60 450 200 450 200 420 L200 120" fill="#E3EEF2" stroke="#7FA7B5" stroke-width="5"/>
  <path d="M60 230 L200 230" stroke="#7FA7B5" stroke-width="3" stroke-dasharray="8 6"/>
  <path d="M130 40 L130 380" stroke="#6E8F4E" stroke-width="8" stroke-linecap="round"/>
  <g fill="#4E8A3C"><ellipse cx="100" cy="50" rx="26" ry="18"/><ellipse cx="160" cy="40" rx="26" ry="18"/><ellipse cx="130" cy="15" rx="22" ry="16"/></g>
  <g fill="#B59A6E"><circle cx="130" cy="280" r="7"/><circle cx="130" cy="340" r="7"/></g>
  <g stroke="#E8E0D0" stroke-width="3" fill="none"><path d="M130 280 C110 300 100 320 92 340 M130 280 C150 300 160 315 168 335 M130 340 C115 360 105 375 100 395 M130 340 C145 360 155 375 162 392"/></g>
  <text x="130" y="500" font-family="Poppins" font-size="26" font-weight="700" fill="#2F5D2D" text-anchor="middle">1. Dal suya</text>
  <text x="130" y="532" font-family="Poppins" font-size="22" font-weight="600" fill="#7A6A52" text-anchor="middle">boğumlar suyun içinde</text>
 </g>
 <path d="M330 260 L410 260" stroke="#B59A6E" stroke-width="6" stroke-linecap="round"/><path d="M395 245 L415 260 L395 275" fill="none" stroke="#B59A6E" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
 <g transform="translate(460 60)">
  <rect x="0" y="230" width="360" height="60" rx="10" fill="#DDD3C0" stroke="#B59A6E" stroke-width="4"/>
  <path d="M10 260 L350 260" stroke="#7FA7B5" stroke-width="6"/>
  <rect x="150" y="215" width="60" height="30" rx="6" fill="#7A6A52"/>
  <path d="M180 215 L180 60" stroke="#6E8F4E" stroke-width="8" stroke-linecap="round"/>
  <g fill="#4E8A3C"><ellipse cx="140" cy="90" rx="30" ry="20"/><ellipse cx="220" cy="80" rx="30" ry="20"/><ellipse cx="180" cy="45" rx="28" ry="19"/><ellipse cx="135" cy="150" rx="26" ry="17"/><ellipse cx="225" cy="140" rx="26" ry="17"/></g>
  <g stroke="#E8E0D0" stroke-width="3" fill="none"><path d="M175 245 C160 262 140 270 110 275 M185 245 C200 262 225 270 255 275 M180 245 L180 280"/></g>
  <text x="180" y="440" font-family="Poppins" font-size="26" font-weight="700" fill="#2F5D2D" text-anchor="middle">2. Kök çıkınca NFT'ye</text>
  <text x="180" y="472" font-family="Poppins" font-size="22" font-weight="600" fill="#7A6A52" text-anchor="middle">ya da hava taşlı DWC'ye</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Market demetindeki taze dallar bile</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">boğumlarından kök salabilir.</tspan></text>
 </g>
</svg></div>"""

t4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Böyle<br>yetiştir</h2>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Çelik:</b> taze dalın alt yapraklarını temizle, boğumlar suda kalsın; kökler çoğu zaman <span class="hl">1-2 haftada</span> çıkar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌱</div><p style="font-size:29px"><b>Tohum:</b> çok küçüktür; küpün üstüne serp, gömme ve hep nemli tut.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔁</div><p style="font-size:29px"><b>En uygunu NFT;</b> akan ince su filmi derenin suyunu andırır. DWC'de hava taşı şart.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">❄️</div><p style="font-size:29px"><b>Serin sever;</b> ılık durgun suda zayıflar, kökleri çürüyebilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌿</div><p style="font-size:29px"><b>Hasat:</b> dal uçlarını makasla kes, alttaki boğumları bırak; bitki yeniden sürer.</p></div></div>"""

t5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">⚠️</div><p style="font-size:29px"><b>Dereden toplanan su teresini çiğ yeme;</b> hayvan otlayan yerlerde <span class="hl">karaciğer kelebeği</span> bulaşabilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌼</div><p style="font-size:29px"><b>Sıcak ve uzun günde</b> beyaz çiçek açar; yapraklar küçülür, saplar sertleşir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧵</div><p style="font-size:29px"><b>Kökleri hızla uzar;</b> NFT kanalını ve pompa girişini ara ara kontrol et.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💡</div><p style="font-size:29px"><b>Az ışıkta</b> boğum araları uzar, bitki cılız kalır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🐛</div><p style="font-size:29px"><b>Yaprak biti</b> ve lahana kelebeği tırtılı sever; yaprak altlarına bak.</p></div></div>"""

t6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">✂️</div><p style="font-size:33px"><b>Bir dal</b> suda kök salar.</p></div>
<div class="card"><div class="ic">🔁</div><p style="font-size:33px"><b>NFT</b> ya da hava taşlı DWC.</p></div>
<div class="card"><div class="ic">❄️</div><p style="font-size:33px"><b>Serin,</b> temiz, hareketli su.</p></div>
<div class="card"><div class="ic">🌿</div><p style="font-size:33px"><span class="hl">Uçlardan</span> kes, yeniden sürsün.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Su teresini hiç denedin mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: BİTKİ ARALIĞI ----------
r1 = """<div class="pad" style="padding-top:150px">
<span class="tag">BİTKİ ARALIĞI</span>
<h1 style="margin-top:50px;font-size:90px">Sık dikersen<br>daha çok mu<br>alırsın? 🤔</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Çoğu zaman <span class="hl">tam tersi.</span></p>
<svg width="912" height="230" viewBox="0 0 912 230" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(560 20)">
  <rect x="0" y="150" width="340" height="40" rx="10" fill="#DDD3C0" stroke="#B59A6E" stroke-width="4"/>
  <g fill="#4E8A3C"><circle cx="50" cy="110" r="45"/><circle cx="170" cy="110" r="45"/><circle cx="290" cy="110" r="45"/></g>
  <g fill="#6FA35A"><circle cx="50" cy="100" r="25"/><circle cx="170" cy="100" r="25"/><circle cx="290" cy="100" r="25"/></g>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="110">Doğru aralık →</text><text x="0" y="150" fill="#7A6A52" font-size="26">ışık, hava ve sağlıklı bitki</text></g>
</svg></div>"""

r2 = """<div class="pad" style="padding-top:150px">
<span class="tag">NEDEN ÖNEMLİ?</span>
<h2>Aralık<br>4 şeyi belirler</h2>
<div class="card" style="padding:22px 32px"><div class="ic">💡</div><p style="font-size:30px"><b>Işık:</b> sık bitkiler birbirini gölgeler; alt yapraklar sararır, gövdeler uzar.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌬️</div><p style="font-size:30px"><b>Hava akışı:</b> yapraklar arasında nem birikir; küf ve külleme kolaylaşır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌱</div><p style="font-size:30px"><b>Kök alanı:</b> kökler kanalı ya da kovayı doldurur, akışı tıkayabilir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">✂️</div><p style="font-size:30px"><b>Bakım:</b> sık sırada budama, hasat ve <span class="hl">zararlı kontrolü zorlaşır.</span></p></div></div>"""

r3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Sık mı,<br>doğru mu?</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g transform="translate(60 40)">
  <rect x="0" y="330" width="360" height="40" rx="8" fill="#DDD3C0" stroke="#B59A6E" stroke-width="4"/>
  <g stroke="#8A9A6A" stroke-width="6" stroke-linecap="round"><path d="M40 330 L40 150 M100 330 L100 130 M160 330 L160 145 M220 330 L220 125 M280 330 L280 150 M330 330 L330 140"/></g>
  <g fill="#9DB08A"><ellipse cx="40" cy="140" rx="30" ry="22"/><ellipse cx="100" cy="120" rx="30" ry="22"/><ellipse cx="160" cy="135" rx="30" ry="22"/><ellipse cx="220" cy="115" rx="30" ry="22"/><ellipse cx="280" cy="140" rx="30" ry="22"/><ellipse cx="330" cy="130" rx="30" ry="22"/></g>
  <g fill="#D9C56A"><ellipse cx="70" cy="280" rx="18" ry="9"/><ellipse cx="190" cy="270" rx="18" ry="9"/><ellipse cx="300" cy="285" rx="18" ry="9"/></g>
  <text x="180" y="440" font-family="Poppins" font-size="30" font-weight="700" fill="#C0392B" text-anchor="middle">✘ Çok sık</text>
  <text x="180" y="480" font-family="Poppins" font-size="22" font-weight="600" fill="#7A6A52" text-anchor="middle">uzun, ince, sararan alt yaprak</text>
  <text x="180" y="512" font-family="Poppins" font-size="22" font-weight="600" fill="#7A6A52" text-anchor="middle">nem ve küf riski</text>
 </g>
 <g transform="translate(490 40)">
  <rect x="0" y="330" width="360" height="40" rx="8" fill="#DDD3C0" stroke="#B59A6E" stroke-width="4"/>
  <g stroke="#6E8F4E" stroke-width="8" stroke-linecap="round"><path d="M60 330 L60 250 M180 330 L180 250 M300 330 L300 250"/></g>
  <g fill="#4E8A3C"><circle cx="60" cy="215" r="52"/><circle cx="180" cy="215" r="52"/><circle cx="300" cy="215" r="52"/></g>
  <g fill="#6FA35A"><circle cx="60" cy="205" r="28"/><circle cx="180" cy="205" r="28"/><circle cx="300" cy="205" r="28"/></g>
  <path d="M60 140 L180 140 M60 130 L60 150 M180 130 L180 150" stroke="#B59A6E" stroke-width="4"/>
  <text x="120" y="122" font-family="Poppins" font-size="22" font-weight="700" fill="#7A6A52" text-anchor="middle">aralık</text>
  <text x="180" y="440" font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D" text-anchor="middle">✔ Doğru aralık</text>
  <text x="180" y="480" font-family="Poppins" font-size="22" font-weight="600" fill="#7A6A52" text-anchor="middle">tıknaz, gür, eşit büyüme</text>
  <text x="180" y="512" font-family="Poppins" font-size="22" font-weight="600" fill="#7A6A52" text-anchor="middle">yapraklar arası hava akar</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Aralığı bugünkü fideye göre değil,</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">bitkinin hasattaki boyuna göre ayarla.</tspan></text>
 </g>
</svg></div>"""

r4 = """<div class="pad" style="padding-top:150px">
<span class="tag">NASIL KARAR VERİLİR?</span>
<h2 style="font-size:60px;margin:22px 0 26px">Aralığı<br>böyle seç</h2>
<div class="card" style="padding:20px 32px"><div class="ic">📦</div><p style="font-size:29px"><b>Tohum paketine bak:</b> "sıra üzeri" mesafe yazıyorsa başlangıç noktan odur.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🥬</div><p style="font-size:29px"><b>Yeşillikler</b> (marul, fesleğen) çoğu zaman birkaç karış, <span class="hl">yaklaşık 20-30 cm</span> arayla.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🍅</div><p style="font-size:29px"><b>Domates, biber, salatalık</b> gibi iri bitkiler çok daha geniş alan ve ayrı kova ister.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌱</div><p style="font-size:29px"><b>Mini/genç hasat</b> yapacaksan daha sık dikebilirsin; bitkiler büyümeden toplanır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📐</div><p style="font-size:29px"><b>Delikleri şaşırtmalı aç;</b> aynı alana daha çok bitki sığar, gölgeleme azalır.</p></div></div>"""

r5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🕳️</div><p style="font-size:29px"><b>Delik açmadan önce</b> bitkinin son boyunu düşün; NFT borusuna açılan delik geri kapanmaz.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔦</div><p style="font-size:29px"><b>LED'in kapsama alanı</b> dışına bitki koyma; kenardakiler daha az ışık alır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌿</div><p style="font-size:29px"><b>Sık ektiysen seyrelt;</b> en güçlü fideleri bırak, fazlasını makasla dipten kes.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧪</div><p style="font-size:29px"><b>Çok bitki = hızlı tüketim;</b> küçük depoda EC, pH ve su seviyesi daha hızlı değişir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🍂</div><p style="font-size:29px"><b>Birbirine değen yaprakları</b> ve sararan alt yaprakları temizle; <span class="hl">hava aksın.</span></p></div></div>"""

r6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">📏</div><p style="font-size:33px"><b>Son boya göre</b> aralık bırak.</p></div>
<div class="card"><div class="ic">💡</div><p style="font-size:33px"><b>Gölgeleme yok,</b> eşit ışık.</p></div>
<div class="card"><div class="ic">🌬️</div><p style="font-size:33px"><b>Yapraklar arası</b> hava aksın.</p></div>
<div class="card"><div class="ic">🌱</div><p style="font-size:33px"><span class="hl">Az ama güçlü</span> bitki.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sen bitkilerini kaç cm arayla<br>dikiyorsun? Yorumlara yaz,<br>bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">Su teresi<br>ile tere<br>aynı bitki değil 💧</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Tepsideki tere <b><i>Lepidium sativum</i></b>, su teresi <b><i>Nasturtium officinale</i></b>. İkisi de <span class="hl">turpgiller</span> ailesinden; akraba ama ayrı bitkiler.</p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🌿</div><p style="font-size:40px"><b>Su teresi topraksızda nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([t1, t2, t3, t4, t5, t6], "gun41/suteresi")
    render_post([r1, r2, r3, r4, r5, r6], "gun41/aralik")
    render_story(story, "gun41/hikaye")
