import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ SEMİZOTU ----------
s1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ SEMİZOTU</span>
<h1 style="margin-top:50px">Kışın ortasında<br>yaz sebzesi:<br>semizotu 🌿</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Ilık bir köşe ve <span class="hl">bol ışık</span> varsa<br>topraksız da yetişir.</p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(600 0)">
  <path d="M150 230 C150 180 120 140 70 110" stroke="#B5525E" stroke-width="10" fill="none" stroke-linecap="round"/>
  <path d="M150 230 C155 170 170 120 230 90" stroke="#B5525E" stroke-width="10" fill="none" stroke-linecap="round"/>
  <path d="M150 230 C148 160 150 90 150 40" stroke="#B5525E" stroke-width="10" fill="none" stroke-linecap="round"/>
  <g fill="#5E9A3E">
   <ellipse cx="62" cy="104" rx="26" ry="16"/><ellipse cx="96" cy="128" rx="22" ry="14"/>
   <ellipse cx="238" cy="84" rx="26" ry="16"/><ellipse cx="200" cy="108" rx="22" ry="14"/>
   <ellipse cx="150" cy="34" rx="18" ry="26"/><ellipse cx="128" cy="80" rx="20" ry="13"/><ellipse cx="172" cy="74" rx="20" ry="13"/>
  </g>
  <circle cx="150" cy="22" r="7" fill="#F2C94C"/>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Etli yaprak, kırmızımsı sap →</text><text x="0" y="160" fill="#7A6A52" font-size="26">hafif ekşimsi, gevrek</text></g>
</svg></div>"""

s2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Kuraklığa dayanıklı,<br>sıcak seven bitki</h2>
<p><i>Portulaca oleracea</i>, semizotugiller ailesindendir. Yaprakları <b>etli (sukulent)</b>; suyu içinde depolar.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">☀️</div><p style="font-size:30px"><b>Sıcak ve ışık sever:</b> doğada yazın kendiliğinden biter; kışın ancak içeride, ılık ortamda ve LED altında yetişir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🐟</div><p style="font-size:30px"><b>Omega-3:</b> yapraklı sebzeler arasında bitkisel omega-3 (ALA) bakımından <span class="hl">en zenginlerden</span> biridir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌼</div><p style="font-size:30px"><b>Küçük sarı çiçekleri</b> genelde sabah açar; tohum dökerse kolayca yayılır.</p></div></div>"""

s3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Tohum küçük,<br>ışıkta çimlenir</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <!-- lamba -->
  <rect x="120" y="50" width="300" height="34" rx="12" fill="#5B6B57"/>
  <g stroke="#F7D98B" stroke-width="6" stroke-linecap="round"><path d="M170 100 L150 170"/><path d="M270 100 L270 175"/><path d="M370 100 L390 170"/></g>
  <!-- küp -->
  <rect x="150" y="260" width="240" height="240" rx="14" fill="#C9B79A"/>
  <g stroke="#B3A07F" stroke-width="3"><path d="M150 320 L390 320"/><path d="M150 380 L390 380"/><path d="M150 440 L390 440"/></g>
  <g fill="#3A2E24"><circle cx="230" cy="255" r="6"/><circle cx="265" cy="252" r="6"/><circle cx="300" cy="256" r="6"/><circle cx="250" cy="262" r="5"/><circle cx="285" cy="263" r="5"/></g>
  <rect x="150" y="500" width="240" height="40" rx="8" fill="#7FB0C9" opacity="0.7"/>
  <!-- etiketler -->
  <path d="M310 256 L520 200" stroke="#B59A6E" stroke-width="3"/>
  <text x="530" y="190" font-size="28" fill="#2F5D2D">Tohumu serp</text>
  <text x="530" y="225" font-size="23" fill="#7A6A52" font-weight="600">üstünü örtme, gömme</text>
  <path d="M390 380 L520 360" stroke="#B59A6E" stroke-width="3"/>
  <text x="530" y="350" font-size="28" fill="#2F5D2D">Nemli küp</text>
  <text x="530" y="385" font-size="23" fill="#7A6A52" font-weight="600">kaya yünü ya da cocopeat</text>
  <path d="M390 520 L520 520" stroke="#B59A6E" stroke-width="3"/>
  <text x="530" y="510" font-size="28" fill="#2F5D2D">Ilık ortam</text>
  <text x="530" y="545" font-size="23" fill="#7A6A52" font-weight="600">soğukta zor çimlenir</text>
  <path d="M420 70 L520 70" stroke="#B59A6E" stroke-width="3"/>
  <text x="530" y="65" font-size="28" fill="#2F5D2D">Işık</text>
  <text x="530" y="100" font-size="23" fill="#7A6A52" font-weight="600">çimlenmeye yardım eder</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Tohum toz gibi incedir; <tspan fill="#2F5D2D" font-weight="800">bir küpe birkaç tane</tspan></text>
  <text x="20" y="755">yeter. Çimlenme çoğu zaman 1-2 hafta sürer.</text>
 </g>
</svg></div>"""

s4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Tohumdan<br>hasada</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌱</div><p style="font-size:29px"><b>Çimlendir:</b> nemli küpün yüzeyine serp, ılık ve aydınlık tut.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪴</div><p style="font-size:29px"><b>Aktar:</b> kökler küpten görününce Kratky, DWC, NFT ya da damla sistemine al.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💡</div><p style="font-size:29px"><b>Bol ışık ver:</b> az ışıkta gövde incelir, boylanır, yaprak küçük kalır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Uçlardan hasat et:</b> genç sürgünleri makasla kes; kesilen yerden <span class="hl">yeniden dallanır.</span></p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌼</div><p style="font-size:29px"><b>Çiçek tomurcuklarını kopar:</b> bitki yaprak üretmeye devam eder.</p></div></div>"""

s5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🕳️</div><p style="font-size:29px"><b>Tohumu gömme:</b> derine giden tohum çoğu zaman çimlenmez.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🫧</div><p style="font-size:29px"><b>Ilık, durgun suda</b> etli kökler çürüyebilir; DWC'de hava taşı kullan.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌅</div><p style="font-size:29px"><b>Sabah toplanan</b> semizotu daha ekşimsi olur; gece biriken asitler gün içinde azalır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">⚠️</div><p style="font-size:29px"><b>Doğadan toplarken:</b> koparınca <span class="hl">beyaz süt akıtan</span> benzer bitki (sütleğen) semizotu değildir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🩺</div><p style="font-size:29px"><b>Oksalat içerir:</b> böbrek taşı sorunu olanlar tüketimi doktoruna danışmalı.</p></div></div>"""

s6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🌰</div><p style="font-size:33px">Tohumu <b>yüzeye serp.</b></p></div>
<div class="card"><div class="ic">🌡️</div><p style="font-size:33px"><b>Ilık ortam,</b> bol ışık.</p></div>
<div class="card"><div class="ic">✂️</div><p style="font-size:33px"><b>Uçlardan kes,</b> yeniden dallansın.</p></div>
<div class="card"><div class="ic">🫧</div><p style="font-size:33px">Kökü <span class="hl">havasız bırakma.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Semizotunu en çok nasıl seversin?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: HASATTAN SONRA SAKLAMA ----------
k1 = """<div class="pad" style="padding-top:150px">
<span class="tag">HASATTAN SONRA</span>
<h1 style="margin-top:50px;font-size:90px">Marulun neden<br>2 günde<br>pörsüyor? 🥬</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Hasattan sonraki birkaç saat,<br><span class="hl">tazeliğin çoğunu</span> belirler.</p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(600 10)">
  <rect x="40" y="20" width="220" height="210" rx="20" fill="#FFF9EE" stroke="#E3D3B8" stroke-width="4"/>
  <path d="M40 90 L260 90" stroke="#E3D3B8" stroke-width="4"/>
  <rect x="60" y="45" width="40" height="10" rx="5" fill="#B59A6E"/>
  <g fill="#7FB04F"><ellipse cx="150" cy="170" rx="70" ry="42"/></g>
  <g fill="#5E9A3E"><ellipse cx="120" cy="160" rx="30" ry="22"/><ellipse cx="180" cy="158" rx="30" ry="22"/><ellipse cx="150" cy="145" rx="26" ry="20"/></g>
  <text x="200" y="70" font-family="Poppins" font-size="30" font-weight="800" fill="#7FB0C9">❄</text>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Doğru saklama →</text><text x="0" y="160" fill="#7A6A52" font-size="26">günlerce gevrek yeşillik</text></g>
</svg></div>"""

k2 = """<div class="pad" style="padding-top:150px">
<span class="tag">NEDEN?</span>
<h2>Kesilen yaprak<br>hâlâ yaşıyor</h2>
<p>Hasattan sonra yaprak <b>nefes almaya ve su kaybetmeye</b> devam eder; ama artık kökten su gelmez.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">💨</div><p style="font-size:30px"><b>Su kaybı:</b> yaprak pörsür, gevrekliği gider.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🔥</div><p style="font-size:30px"><b>Sıcak:</b> solunumu hızlandırır; sıcakta bekleyen yeşillik çok daha çabuk bozulur.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">❄️</div><p style="font-size:30px"><b>Serin + nemli ortam</b> bu süreci yavaşlatır. Çoğu yeşilliğin yeri <span class="hl">buzdolabı.</span></p></div></div>"""

k3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Hangisi<br>nerede durur?</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <!-- buzdolabı -->
  <rect x="50" y="40" width="380" height="580" rx="24" fill="#E3EEF2" stroke="#7FB0C9" stroke-width="5"/>
  <text x="240" y="90" font-size="28" fill="#2F5D2D" text-anchor="middle">BUZDOLABI</text>
  <rect x="80" y="120" width="320" height="200" rx="14" fill="#FFF9EE"/>
  <text x="240" y="165" font-size="24" fill="#2F5D2D" text-anchor="middle">Raf: bardakta su</text>
  <g stroke="#7FB04F" stroke-width="5"><path d="M220 290 L210 205"/><path d="M240 290 L240 200"/><path d="M260 290 L272 205"/></g>
  <g fill="#5E9A3E"><circle cx="208" cy="200" r="16"/><circle cx="240" cy="192" r="16"/><circle cx="274" cy="200" r="16"/></g>
  <rect x="210" y="240" width="60" height="60" rx="8" fill="#BFDCEA" opacity="0.8"/>
  <text x="240" y="315" font-size="18" fill="#7A6A52" text-anchor="middle" font-weight="600">maydanoz, dereotu, kişniş</text>
  <rect x="80" y="350" width="320" height="240" rx="14" fill="#D9E8C8"/>
  <text x="240" y="395" font-size="24" fill="#2F5D2D" text-anchor="middle">Sebzelik çekmecesi</text>
  <g fill="#7FB04F"><ellipse cx="180" cy="480" rx="60" ry="36"/><ellipse cx="300" cy="480" rx="55" ry="32"/></g>
  <text x="240" y="560" font-size="18" fill="#2E3B2A" text-anchor="middle" font-weight="600">marul, ıspanak, roka</text>
  <text x="240" y="582" font-size="18" fill="#2E3B2A" text-anchor="middle" font-weight="600">kâğıt havlulu kap / delikli poşet</text>
  <!-- tezgah -->
  <rect x="490" y="330" width="360" height="290" rx="24" fill="#F7D98B"/>
  <text x="670" y="380" font-size="28" fill="#2F5D2D" text-anchor="middle">TEZGÂH</text>
  <g stroke="#7FB04F" stroke-width="5"><path d="M650 540 L640 455"/><path d="M670 540 L670 450"/><path d="M690 540 L702 455"/></g>
  <g fill="#4E8A3A"><ellipse cx="638" cy="448" rx="20" ry="14"/><ellipse cx="670" cy="440" rx="20" ry="14"/><ellipse cx="704" cy="448" rx="20" ry="14"/></g>
  <rect x="635" y="490" width="70" height="70" rx="8" fill="#BFDCEA" opacity="0.8"/>
  <text x="670" y="595" font-size="22" fill="#2E3B2A" text-anchor="middle" font-weight="600">fesleğen, bardakta su</text>
  <text x="670" y="150" font-size="26" fill="#2F5D2D" text-anchor="middle">Fesleğen soğuğu</text>
  <text x="670" y="185" font-size="26" fill="#2F5D2D" text-anchor="middle">sevmez:</text>
  <text x="670" y="225" font-size="22" fill="#7A6A52" text-anchor="middle" font-weight="600">buzdolabında yaprakları</text>
  <text x="670" y="255" font-size="22" fill="#7A6A52" text-anchor="middle" font-weight="600">kararabilir</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Saplı otları <tspan fill="#2F5D2D" font-weight="800">buket gibi suya</tspan> koy, üstünü</text>
  <text x="20" y="755">gevşekçe bir poşetle ört; fesleğen tezgâhta kalsın.</text>
 </g>
</svg></div>"""

k4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Hasattan<br>buzdolabına</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌅</div><p style="font-size:29px"><b>Serin saatte hasat et,</b> sonra bekletmeden serin bir yere al.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌱</div><p style="font-size:29px"><b>Köklü hasat:</b> marulu küpü ve kökleriyle alıp kökleri nemli kâğıda sarmak tazeliği uzatabilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧺</div><p style="font-size:29px"><b>Ayıkla:</b> sararmış, ezik yaprağı at; çürüme diğerlerine geçer.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💧</div><p style="font-size:29px"><b>Islak kapatma:</b> yıkadıysan iyice kurula; en iyisi <span class="hl">yemeden hemen önce</span> yıkamak.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📦</div><p style="font-size:29px"><b>Kâğıt havlulu kapta</b> ya da delikli poşette sebzelik çekmecesine koy.</p></div></div>"""

k5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🍎</div><p style="font-size:29px"><b>Elma, muz, domates</b> etilen gazı salar; marulda kahverengi benek ve yeşilliklerde sararma yapabilir. <span class="hl">Ayrı koy.</span></p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🛍️</div><p style="font-size:29px"><b>Hava almayan poşette ıslak yaprak</b> kısa sürede kayganlaşır, çürür.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🥶</div><p style="font-size:29px"><b>Dondurucu bölmeye yakın raf:</b> yaprak donar, çözülünce lapa olur.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧊</div><p style="font-size:29px"><b>Hafif pörsüyen marul</b> birkaç dakika soğuk suda bekletilince çoğu zaman toparlanır; sonra kurula.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌿</div><p style="font-size:29px"><b>Topraksızın avantajı:</b> ihtiyacın kadar kes; gerisi sistemde taze kalsın.</p></div></div>"""

k6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">❄️</div><p style="font-size:33px">Yeşillik <b>serin ve nemli</b> sever.</p></div>
<div class="card"><div class="ic">💧</div><p style="font-size:33px"><b>Islak kapatma,</b> kuru sakla.</p></div>
<div class="card"><div class="ic">🍎</div><p style="font-size:33px">Meyvelerden <b>ayrı tut.</b></p></div>
<div class="card"><div class="ic">🌿</div><p style="font-size:33px">Fesleğen <span class="hl">tezgâhta,</span> bardakta.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Senin yeşilliklerin kaç gün dayanıyor?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">Semizotunda<br>omega-3 var! 🌿</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Yapraklı sebzeler arasında <span class="hl">bitkisel omega-3 (ALA)</span> bakımından en zenginlerden biri semizotudur.</p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🌱</div><p style="font-size:40px"><b>Kışın topraksız yetişir mi?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([s1, s2, s3, s4, s5, s6], "gun31/semizotu")
    render_post([k1, k2, k3, k4, k5, k6], "gun31/saklama")
    render_story(story, "gun31/hikaye")
