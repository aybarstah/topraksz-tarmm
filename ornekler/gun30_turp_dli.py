import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ TURP ----------
t1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ TURP</span>
<h1 style="margin-top:50px">Turp<br>topraksız<br>yetişir mi? 🌱</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Yetişir; ama kökün <span class="hl">şişeceği bir</span><br><span class="hl">yer ve serin hava</span> ister.</p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(640 0)">
  <path d="M120 120 C100 80 70 50 40 30" stroke="#7FB04F" stroke-width="12" fill="none" stroke-linecap="round"/>
  <path d="M130 118 C130 80 132 40 135 10" stroke="#7FB04F" stroke-width="12" fill="none" stroke-linecap="round"/>
  <path d="M140 120 C165 85 195 60 225 40" stroke="#7FB04F" stroke-width="12" fill="none" stroke-linecap="round"/>
  <g fill="#5E9A3E"><ellipse cx="40" cy="35" rx="34" ry="20"/><ellipse cx="135" cy="18" rx="22" ry="30"/><ellipse cx="225" cy="45" rx="34" ry="20"/></g>
  <circle cx="130" cy="170" r="58" fill="#C8435A"/>
  <ellipse cx="110" cy="150" rx="16" ry="10" fill="#E07A8C"/>
  <path d="M130 228 C130 240 128 248 126 250" stroke="#E9D7C0" stroke-width="5" fill="none"/>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Yaprağı da yenir →</text><text x="0" y="160" fill="#7A6A52" font-size="26">genç yaprak salata, iri yaprak yemek</text></g>
</svg></div>"""

t2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Roka ve terenin<br>akrabası</h2>
<p><i>Raphanus sativus</i>, turpgiller ailesindendir. Topraksızda en kolay olanı <b>küçük kırmızı turp</b>tur.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">⚡</div><p style="font-size:30px"><b>Hızlıdır:</b> tohum çoğu zaman birkaç günde çimlenir, küçük kırmızı turp <span class="hl">3-5 haftada</span> hasada gelir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">❄️</div><p style="font-size:30px"><b>Serin sever:</b> kış ve bahar onun mevsimi; sıcakta acılaşır, çiçeğe kalkar.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🥕</div><p style="font-size:30px"><b>Kara turp ve beyaz turp</b> uzun köklüdür; daha derin kap ve daha uzun süre ister.</p></div></div>"""

t3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Turp için<br>en kolay düzen</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
 <!-- kap -->
 <rect x="60" y="300" width="420" height="260" rx="14" fill="#5B6B57"/>
 <rect x="76" y="316" width="388" height="228" rx="8" fill="#D8C7A8"/>
 <g fill="#C4B08C">
  <circle cx="100" cy="340" r="5"/><circle cx="140" cy="370" r="5"/><circle cx="200" cy="350" r="5"/><circle cx="260" cy="380" r="5"/><circle cx="330" cy="345" r="5"/><circle cx="400" cy="372" r="5"/><circle cx="430" cy="440" r="5"/><circle cx="110" cy="470" r="5"/><circle cx="180" cy="500" r="5"/><circle cx="300" cy="490" r="5"/><circle cx="380" cy="510" r="5"/><circle cx="240" cy="450" r="5"/>
 </g>
 <rect x="76" y="520" width="388" height="24" rx="4" fill="#7FB0C9" opacity="0.7"/>
 <!-- turplar -->
 <g>
  <circle cx="150" cy="322" r="30" fill="#C8435A"/><path d="M150 352 L150 420" stroke="#E9D7C0" stroke-width="4"/>
  <circle cx="270" cy="322" r="30" fill="#C8435A"/><path d="M270 352 L270 420" stroke="#E9D7C0" stroke-width="4"/>
  <circle cx="390" cy="322" r="30" fill="#C8435A"/><path d="M390 352 L390 420" stroke="#E9D7C0" stroke-width="4"/>
 </g>
 <g fill="#5E9A3E">
  <ellipse cx="130" cy="250" rx="20" ry="38"/><ellipse cx="170" cy="250" rx="20" ry="38"/>
  <ellipse cx="250" cy="250" rx="20" ry="38"/><ellipse cx="290" cy="250" rx="20" ry="38"/>
  <ellipse cx="370" cy="250" rx="20" ry="38"/><ellipse cx="410" cy="250" rx="20" ry="38"/>
 </g>
 <!-- aralık oku -->
 <path d="M150 150 L270 150" stroke="#B59A6E" stroke-width="3"/><path d="M150 140 L150 160 M270 140 L270 160" stroke="#B59A6E" stroke-width="3"/>
 <text x="150" y="130" font-size="24" fill="#7A6A52">birkaç cm aralık</text>
 <!-- etiketler -->
 <path d="M420 322 L540 250" stroke="#B59A6E" stroke-width="3"/>
 <text x="550" y="240" font-size="28" fill="#2F5D2D">Yumru</text>
 <text x="550" y="275" font-size="23" fill="#7A6A52" font-weight="600">omzu ortamdan görünür</text>
 <path d="M464 420 L540 400" stroke="#B59A6E" stroke-width="3"/>
 <text x="550" y="390" font-size="28" fill="#2F5D2D">Perlit / cocopeat</text>
 <text x="550" y="425" font-size="23" fill="#7A6A52" font-weight="600">kök rahat şişsin</text>
 <path d="M464 532 L540 540" stroke="#B59A6E" stroke-width="3"/>
 <text x="550" y="530" font-size="28" fill="#2F5D2D">Besin çözeltisi</text>
 <text x="550" y="565" font-size="23" fill="#7A6A52" font-weight="600">damla ya da gel-git</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Turp <tspan fill="#2F5D2D" font-weight="800">ortam dolu, drenajlı bir kapta</tspan> en rahat</text>
  <text x="20" y="755">büyür; file saksıda yumru sıkışabilir.</text>
 </g>
</svg></div>"""

t4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Tohumdan<br>hasada</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌰</div><p style="font-size:29px"><b>Doğrudan ek:</b> turp fide taşımayı sevmez; tohumu yetişeceği ortama, sığ ek.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Erken seyrelt:</b> sık kalan turp <span class="hl">yumru yapmaz,</span> sadece yaprak yapar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">☀️</div><p style="font-size:29px"><b>Bol ışık ver:</b> az ışıkta fide boylanır, yumru küçük kalır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💧</div><p style="font-size:29px"><b>Düzenli sula:</b> kuru-ıslak gidip gelirse yumru çatlar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📏</div><p style="font-size:29px"><b>Omzu ortamdan görünüp</b> boyu yeterince irileşince hasat et; bekletme.</p></div></div>"""

t5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🧽</div><p style="font-size:29px"><b>Geç hasat:</b> turpun içi <span class="hl">süngerleşir,</span> tadı acılaşır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌸</div><p style="font-size:29px"><b>Sıcak ve uzun gün:</b> bitki çiçek sapı verir, yumru oluşmaz.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🍃</div><p style="font-size:29px"><b>Çok azotlu çözelti</b> gür yaprak, küçük yumru demektir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🕳️</div><p style="font-size:29px"><b>Yapraklarda iğne deliği gibi delikler</b> pire böceğidir; böcek tülü ile koru.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📅</div><p style="font-size:29px"><b>Hepsini aynı gün ekme:</b> 1-2 haftada bir ek, hasat hiç kesilmesin.</p></div></div>"""

t6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🌰</div><p style="font-size:33px">Ortama <b>doğrudan ek.</b></p></div>
<div class="card"><div class="ic">✂️</div><p style="font-size:33px">Seyrelt, <b>yer aç.</b></p></div>
<div class="card"><div class="ic">❄️</div><p style="font-size:33px"><b>Serin hava,</b> bol ışık.</p></div>
<div class="card"><div class="ic">⏱️</div><p style="font-size:33px">Hasadı <span class="hl">geciktirme.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Turp yaprağını hiç yedin mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: DLI ----------
d1 = """<div class="pad" style="padding-top:150px">
<span class="tag">IŞIK HESABI</span>
<h1 style="margin-top:50px;font-size:90px">Bitkin bugün<br>ne kadar ışık<br>aldı? ☀️</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Cevabın adı <span class="hl">DLI:</span><br>günlük ışık miktarı.</p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(600 10)">
  <rect x="0" y="40" width="290" height="170" rx="18" fill="#FFF9EE" stroke="#E3D3B8" stroke-width="4"/>
  <g fill="#F7D98B"><rect x="25" y="150" width="30" height="40"/><rect x="70" y="110" width="30" height="80"/><rect x="115" y="80" width="30" height="110"/><rect x="160" y="80" width="30" height="110"/><rect x="205" y="110" width="30" height="80"/><rect x="250" y="150" width="25" height="40"/></g>
  <path d="M20 190 L280 190" stroke="#7A6A52" stroke-width="4"/>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Gün boyu toplanan ışık →</text><text x="0" y="160" fill="#7A6A52" font-size="26">anlık parlaklık değil, toplamı</text></g>
</svg></div>"""

d2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>PPFD ile DLI<br>aynı şey değil</h2>
<div class="card" style="margin-top:10px;padding:22px 32px"><div class="ic">⚡</div><p style="font-size:30px"><b>PPFD:</b> o an yaprağa düşen ışık. Birimi µmol/m²/s. Bir <b>musluğun akış hızı</b> gibi.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🪣</div><p style="font-size:30px"><b>DLI:</b> bir günde biriken toplam ışık. Birimi mol/m²/gün. Akşama kadar <b>kovaya dolan su</b> gibi.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌱</div><p style="font-size:30px"><b>Bitki için önemli olan toplamdır:</b> büyüme, renk ve verim DLI ile yakından ilişkilidir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🔁</div><p style="font-size:30px"><b>Aynı DLI</b> az ışık + uzun süre ya da çok ışık + kısa süre ile verilebilir.</p></div></div>"""

d3 = """<div class="pad" style="padding-top:150px">
<span class="tag">HESAP</span>
<h2 style="font-size:60px;margin:22px 0 20px">DLI nasıl<br>hesaplanır?</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <text x="456" y="90" font-size="40" fill="#2F5D2D" text-anchor="middle">DLI = PPFD × saat × 0,0036</text>
  <text x="456" y="135" font-size="24" fill="#7A6A52" font-weight="600" text-anchor="middle">(0,0036 = 3600 saniye ÷ 1.000.000; µmol → mol)</text>
  <rect x="70" y="180" width="220" height="130" rx="20" fill="#F7D98B"/>
  <text x="180" y="240" font-size="44" fill="#2E3B2A" text-anchor="middle">200</text>
  <text x="180" y="282" font-size="22" fill="#2E3B2A" text-anchor="middle" font-weight="600">µmol/m²/s</text>
  <text x="330" y="262" font-size="50" fill="#B59A6E" text-anchor="middle">×</text>
  <rect x="370" y="180" width="180" height="130" rx="20" fill="#D9E8C8"/>
  <text x="460" y="240" font-size="44" fill="#2E3B2A" text-anchor="middle">16</text>
  <text x="460" y="282" font-size="22" fill="#2E3B2A" text-anchor="middle" font-weight="600">saat ışık</text>
  <text x="590" y="262" font-size="50" fill="#B59A6E" text-anchor="middle">×</text>
  <rect x="630" y="180" width="210" height="130" rx="20" fill="#E9DFCF"/>
  <text x="735" y="258" font-size="40" fill="#2E3B2A" text-anchor="middle">0,0036</text>
  <path d="M456 330 L456 390" stroke="#3C6E3A" stroke-width="6"/><path d="M436 375 L456 400 L476 375" stroke="#3C6E3A" stroke-width="6" fill="none"/>
  <rect x="226" y="415" width="460" height="130" rx="24" fill="#3C6E3A"/>
  <text x="456" y="478" font-size="46" fill="#F4EBDD" text-anchor="middle">≈ 11,5</text>
  <text x="456" y="520" font-size="24" fill="#F4EBDD" text-anchor="middle" font-weight="600">mol/m²/gün</text>
  <text x="456" y="610" font-size="26" fill="#7A6A52" text-anchor="middle" font-weight="600">Aynı lamba 12 saat yanarsa: ≈ 8,6 mol/m²/gün</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">PPFD'yi <tspan fill="#2F5D2D" font-weight="800">PAR metreyle bitki hizasında</tspan> ölç,</text>
  <text x="20" y="755">birkaç noktanın ortalamasını al.</text>
 </g>
</svg></div>"""

d4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Kendi DLI'ını<br>bul</h2>
<div class="card" style="padding:20px 32px"><div class="ic">📟</div><p style="font-size:29px"><b>PPFD'yi ölç:</b> PAR metre en doğrusu; yoksa üreticinin PPFD tablosuna bak.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📍</div><p style="font-size:29px"><b>Bitki hizasında,</b> ortada ve kenarlarda ölç; kenarlar genelde daha karanlıktır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">⏲️</div><p style="font-size:29px"><b>Işık süresini</b> zamanlayıcıdan oku.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧮</div><p style="font-size:29px"><b>Çarp:</b> PPFD × saat × 0,0036.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🎯</div><p style="font-size:29px"><b>Kaba hedef:</b> yeşillikler için sık önerilen aralık <span class="hl">12-17 mol;</span> domates, biber gibi meyveliler daha fazlasını ister.</p></div></div>"""

d5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">📱</div><p style="font-size:29px"><b>Lüksmetre</b> bitki ışığını doğrudan ölçmez; lüks → PPFD dönüşümü ışık kaynağına göre değişir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌸</div><p style="font-size:29px"><b>Süreyi uzatmak kolay yol ama:</b> ıspanak, roka gibi uzun gün bitkileri çiçeğe kalkabilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪟</div><p style="font-size:29px"><b>Kışın pencere önü</b> çoğu zaman sandığından karanlıktır; cam da ışığın bir kısmını keser.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🥀</div><p style="font-size:29px"><b>Düşük DLI belirtileri:</b> boylanma, ince soluk yaprak, yavaş büyüme, kırmızı marulda soluk renk.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔥</div><p style="font-size:29px"><b>Daha fazla ışık</b> her zaman daha iyi değil; yaprak ağarıyorsa ışığı azalt.</p></div></div>"""

d6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🪣</div><p style="font-size:33px">Bitki <b>günün toplamına</b> bakar.</p></div>
<div class="card"><div class="ic">🧮</div><p style="font-size:33px"><b>PPFD × saat × 0,0036</b></p></div>
<div class="card"><div class="ic">📍</div><p style="font-size:33px">Bitki <b>hizasında</b> ölç.</p></div>
<div class="card"><div class="ic">🌸</div><p style="font-size:33px">Süreyi uzatırken <span class="hl">bitkiyi tanı.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Senin lamban günde kaç saat yanıyor?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">Turpun içi<br>neden süngerimsi<br>çıkar? 🧽</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Çoğu zaman sebep <span class="hl">geç hasat.</span> Olgunluğu geçen turpun içi süngerleşir, tadı da acılaşır.</p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🌱</div><p style="font-size:40px"><b>Turp topraksız nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([t1, t2, t3, t4, t5, t6], "gun30/turp")
    render_post([d1, d2, d3, d4, d5, d6], "gun30/dli")
    render_story(story, "gun30/hikaye")
