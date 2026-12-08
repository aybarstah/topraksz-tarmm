import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ TAZE FASULYE ----------
f1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ FASULYE</span>
<h1 style="margin-top:50px">Taze fasulye<br>topraksız<br>yetişir mi? 🫛</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Evet! Ama bezelyeden çok farklı:<br><span class="hl">sıcak sever.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(560 0)">
  <path d="M170 0 L170 240" stroke="#B59A6E" stroke-width="10"/>
  <path d="M170 230 C120 200 220 170 170 140 C120 110 220 80 170 50 C140 30 180 10 170 0" stroke="#5E9A3E" stroke-width="6" fill="none"/>
  <ellipse cx="110" cy="120" rx="40" ry="22" fill="#6BA34A" transform="rotate(-20 110 120)"/>
  <ellipse cx="235" cy="70" rx="40" ry="22" fill="#6BA34A" transform="rotate(20 235 70)"/>
  <path d="M185 150 C215 160 240 190 250 235" stroke="#4E7D2E" stroke-width="14" stroke-linecap="round" fill="none"/>
  <path d="M155 170 C130 185 115 205 110 240" stroke="#4E7D2E" stroke-width="14" stroke-linecap="round" fill="none"/>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Sırığa sarılarak tırmanır →</text><text x="0" y="160" fill="#7A6A52" font-size="26">bodur çeşitleri destek istemez</text></g>
</svg></div>"""

f2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Bezelyenin<br>sıcak seven akrabası</h2>
<p>Taze fasulye (<i>Phaseolus vulgaris</i>) bezelye gibi <b>baklagiller</b> ailesindendir.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">☀️</div><p style="font-size:30px"><b>Sıcak ve ışık sever;</b> soğuğa ve dona hassastır. Bezelye ise serin sever.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌀</div><p style="font-size:30px"><b>Sırık çeşit gövdesiyle sarılarak</b> tırmanır; bezelyedeki gibi sülük yoktur.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌸</div><p style="font-size:30px"><b>Çiçeği kendi kendini tozlar;</b> kapalı alanda arı şart değildir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🧪</div><p style="font-size:30px">Toprakta kök bakterileriyle azot bağlar; <b>topraksızda azotu çözeltiden alır.</b></p></div></div>"""

f3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Bodur mu,<br>sırık mı?</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="420" height="640" rx="26" fill="#FFF9EE"/>
 <rect x="472" y="10" width="420" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <text x="230" y="70" font-size="34" fill="#2F5D2D" text-anchor="middle">BODUR</text>
  <path d="M170 400 L290 400 L280 330 L180 330 Z" fill="#5B6B57"/>
  <path d="M230 330 L230 260" stroke="#5E9A3E" stroke-width="7"/>
  <ellipse cx="185" cy="250" rx="45" ry="24" fill="#6BA34A" transform="rotate(-20 185 250)"/>
  <ellipse cx="275" cy="250" rx="45" ry="24" fill="#6BA34A" transform="rotate(20 275 250)"/>
  <ellipse cx="230" cy="215" rx="42" ry="24" fill="#7DB04F"/>
  <path d="M215 270 C205 290 200 305 200 320" stroke="#4E7D2E" stroke-width="10" stroke-linecap="round" fill="none"/>
  <text x="230" y="460" font-size="25" fill="#2F5D2D" text-anchor="middle">Alçak, çalı gibi</text>
  <text x="230" y="500" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">destek gerekmez</text>
  <text x="230" y="540" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">ürünü daha kısa sürede</text>
  <text x="230" y="580" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">topluca verir</text>

  <text x="682" y="70" font-size="34" fill="#2F5D2D" text-anchor="middle">SIRIK</text>
  <path d="M622 400 L742 400 L732 330 L632 330 Z" fill="#5B6B57"/>
  <path d="M682 330 L682 100" stroke="#B59A6E" stroke-width="8"/>
  <path d="M682 330 C650 300 714 270 682 240 C650 210 714 180 682 150 C660 130 700 115 682 100" stroke="#5E9A3E" stroke-width="5" fill="none"/>
  <ellipse cx="645" cy="275" rx="30" ry="16" fill="#6BA34A" transform="rotate(-20 645 275)"/>
  <ellipse cx="720" cy="200" rx="30" ry="16" fill="#6BA34A" transform="rotate(20 720 200)"/>
  <ellipse cx="648" cy="150" rx="28" ry="15" fill="#7DB04F" transform="rotate(-20 648 150)"/>
  <text x="682" y="460" font-size="25" fill="#2F5D2D" text-anchor="middle">Uzun, tırmanıcı</text>
  <text x="682" y="500" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">ip ya da file ister</text>
  <text x="682" y="540" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">daha uzun süre</text>
  <text x="682" y="580" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">ürün verir</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Küçük çadır ya da balkon için <tspan fill="#2F5D2D" font-weight="800">bodur,</tspan></text>
  <text x="20" y="755">yüksek tavanlı sera için <tspan fill="#2F5D2D" font-weight="800">sırık</tspan> çeşit seç.</text>
 </g>
</svg></div>"""

f4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Tohumdan<br>hasada</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌡️</div><p style="font-size:29px"><b>Ilıkta çimlendir:</b> iri tohumu nemli küpe ya da ortama ek. <span class="hl">Soğukta</span> geç çimlenir, çürüyebilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌱</div><p style="font-size:29px"><b>Erken aktar:</b> fasulye kök bozulmasını sevmez; kök küpten görününce hemen yerleştir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪣</div><p style="font-size:29px"><b>Sistem:</b> kova + damla (perlit, cocopeat), Hollanda kovası ya da hava taşlı DWC kova.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪢</div><p style="font-size:29px"><b>Sırık çeşide</b> ipi ya da fileyi baştan kur; gövde kendiliğinden sarılır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Genç hasat et:</b> içindeki taneler belirginleşmeden topla; düzenli hasat yeni çiçeği sürdürür.</p></div></div>"""

f5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">⚠️</div><p style="font-size:29px"><b>Fasulyeyi çiğ yeme!</b> Çiğ fasulyedeki <span class="hl">lektin</span> mideyi bozar; pişirince parçalanır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🥀</div><p style="font-size:29px"><b>Çiçek dökülüyorsa:</b> aşırı sıcak, kuru hava ya da düzensiz sulama olabilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🕷️</div><p style="font-size:29px"><b>Yaprak altında ince ağ ve benekler:</b> kırmızı örümcek. Kuru-sıcak havada artar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💧</div><p style="font-size:29px"><b>Tohumu uzun süre suda bekletme;</b> iri tohum çatlayıp çürüyebilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🫘</div><p style="font-size:29px"><b>Geç kalırsan</b> kabuk liflenir, taneler irileşir; taze fasulye sertleşir.</p></div></div>"""

f6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">☀️</div><p style="font-size:33px"><b>Sıcak ve ışık</b> sever.</p></div>
<div class="card"><div class="ic">🌱</div><p style="font-size:33px">Fideyi <b>erken aktar.</b></p></div>
<div class="card"><div class="ic">🪢</div><p style="font-size:33px">Sırık çeşide <b>baştan destek.</b></p></div>
<div class="card"><div class="ic">🍳</div><p style="font-size:33px"><span class="hl">Genç topla,</span> pişirerek ye.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Zeytinyağlı mı, kavurma mı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: KISALTMALAR SÖZLÜĞÜ ----------
k1 = """<div class="pad" style="padding-top:150px">
<span class="tag">MİNİ SÖZLÜK</span>
<h1 style="margin-top:50px;font-size:88px">EC, ppm,<br>DWC, PPFD…<br>ne demek? 🤯</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Topraksız tarımın<br><span class="hl">kısaltmaları tek yerde.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(600 30)" font-family="Poppins" font-weight="800">
  <rect x="0" y="0" width="130" height="70" rx="16" fill="#3C6E3A"/><text x="65" y="47" font-size="32" fill="#F4EBDD" text-anchor="middle">EC</text>
  <rect x="150" y="0" width="150" height="70" rx="16" fill="#B7C95A"/><text x="225" y="47" font-size="32" fill="#2F5D2D" text-anchor="middle">pH</text>
  <rect x="0" y="90" width="150" height="70" rx="16" fill="#F7D98B"/><text x="75" y="137" font-size="32" fill="#2F5D2D" text-anchor="middle">DWC</text>
  <rect x="170" y="90" width="130" height="70" rx="16" fill="#E3B54A"/><text x="235" y="137" font-size="32" fill="#2F5D2D" text-anchor="middle">NFT</text>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Bir kere oku, hep kullan →</text><text x="0" y="160" fill="#7A6A52" font-size="26">kaydet, lazım olunca bak</text></g>
</svg></div>"""

k2 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÇÖZELTİ</span>
<h2>Suyu ölçen<br>kısaltmalar</h2>
<div class="card" style="padding:22px 32px"><div class="ic">⚡</div><p style="font-size:30px"><b>EC</b> – elektriksel iletkenlik. Suda çözünmüş tuz (gübre) ne kadar? Birim: <b>mS/cm</b> ya da <b>µS/cm.</b></p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🧂</div><p style="font-size:30px"><b>TDS / ppm</b> – çözünmüş katı madde, milyonda bir. Çoğu ölçer bunu <span class="hl">EC'den hesaplar.</span></p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🧪</div><p style="font-size:30px"><b>pH</b> – asitlik/bazlık, 0–14 arası. 7 nötrdür; düşük asidik, yüksek bazik.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">💧</div><p style="font-size:30px"><b>RO</b> – ters ozmoz. Suyu zar filtreden geçirip tuzunun çoğunu ayıran arıtma.</p></div></div>"""

k3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Aynı su,<br>farklı sayılar</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <path d="M90 90 L190 90 L180 300 L100 300 Z" fill="#9CC3D9" opacity="0.6"/>
  <path d="M90 90 L190 90 L180 300 L100 300 Z" fill="none" stroke="#5B6B57" stroke-width="6"/>
  <text x="140" y="350" font-size="24" fill="#7A6A52" text-anchor="middle" font-weight="600">aynı çözelti</text>
  <path d="M215 195 L285 195" stroke="#B59A6E" stroke-width="6"/>
  <path d="M285 180 L305 195 L285 210 Z" fill="#B59A6E"/>
  <rect x="330" y="60" width="520" height="80" rx="18" fill="#3C6E3A"/>
  <text x="590" y="113" font-size="36" fill="#F4EBDD" text-anchor="middle">EC 1,0 mS/cm</text>
  <rect x="330" y="155" width="520" height="80" rx="18" fill="#B7C95A"/>
  <text x="590" y="208" font-size="36" fill="#2F5D2D" text-anchor="middle">= 1000 µS/cm</text>
  <rect x="330" y="250" width="520" height="80" rx="18" fill="#F7D98B"/>
  <text x="590" y="303" font-size="36" fill="#2F5D2D" text-anchor="middle">≈ 500 ppm (0,5 çarpan)</text>
  <rect x="330" y="345" width="520" height="80" rx="18" fill="#E3B54A"/>
  <text x="590" y="398" font-size="36" fill="#2F5D2D" text-anchor="middle">≈ 700 ppm (0,7 çarpan)</text>
  <text x="60" y="500" font-size="26" fill="#2F5D2D">ppm ölçeri EC'yi bir çarpanla çevirir.</text>
  <text x="60" y="545" font-size="24" fill="#7A6A52" font-weight="600">Çarpan markaya göre değişir; bu yüzden</text>
  <text x="60" y="585" font-size="24" fill="#7A6A52" font-weight="600">iki ölçer aynı suya farklı ppm gösterebilir.</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Tarif paylaşırken ppm yerine</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">EC (mS/cm)</tspan> yazmak karışıklığı önler.</text>
 </g>
</svg></div>"""

k4 = """<div class="pad" style="padding-top:150px">
<span class="tag">SİSTEM &amp; IŞIK</span>
<h2 style="font-size:60px;margin:22px 0 26px">Sistem ve<br>ışık kısaltmaları</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🫧</div><p style="font-size:29px"><b>DWC</b> – Deep Water Culture, derin su kültürü. Kökler havalandırılan çözeltide durur.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">〰️</div><p style="font-size:29px"><b>NFT</b> – Nutrient Film Technique, besin filmi tekniği. Eğimli kanalda ince çözelti akar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌊</div><p style="font-size:29px"><b>Ebb &amp; Flow</b> – gel-git. Tava belli aralıklarla doldurulup boşaltılır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💡</div><p style="font-size:29px"><b>PAR / PPFD</b> – bitkinin kullandığı ışık (400–700 nm) ve bir anda gelen miktarı (µmol/m²/s).</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📅</div><p style="font-size:29px"><b>DLI</b> – günlük ışık miktarı (mol/m²/gün): PPFD'nin gün boyu toplamı.</p></div></div>"""

k5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Sık yapılan<br>karışıklıklar</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🔢</div><p style="font-size:29px"><b>1,5 ile 1500'ü karıştırma:</b> biri mS/cm, öteki µS/cm olabilir. <span class="hl">Birime bak.</span></p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📏</div><p style="font-size:29px"><b>ppm tarifini körü körüne uygulama;</b> yazarın ölçeri hangi çarpanı kullanıyor, sor.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💡</div><p style="font-size:29px"><b>Lümen ve lüks</b> insan gözüne göre ölçer; bitki ışığı için PPFD daha doğru ölçüdür.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧪</div><p style="font-size:29px"><b>pH ölçeği logaritmiktir:</b> 1 birim fark, asitlikte <b>10 kat</b> fark demektir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌡️</div><p style="font-size:29px"><b>EC sıcaklıkla değişir;</b> ölçerin sıcaklık dengelemesi (ATC) var mı, kontrol et.</p></div></div>"""

k6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">⚡</div><p style="font-size:33px"><b>EC:</b> çözeltide ne kadar gübre var.</p></div>
<div class="card"><div class="ic">🧪</div><p style="font-size:33px"><b>pH:</b> besin alımının kapısı.</p></div>
<div class="card"><div class="ic">🫧</div><p style="font-size:33px"><b>DWC, NFT, gel-git:</b> sistem türleri.</p></div>
<div class="card"><div class="ic">💡</div><p style="font-size:33px"><b>PPFD anlık,</b> <span class="hl">DLI günlük</span> ışık.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sözlüğe hangi kısaltma eklensin?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">Taze fasulye<br>çiğ yenmez! 🫛</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Çiğ fasulyede mideyi bozan bir <span class="hl">lektin</span> bulunur. Pişirince parçalanır; o yüzden fasulyeyi hep pişirerek ye.</p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🌱</div><p style="font-size:40px"><b>Topraksız fasulye nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([f1, f2, f3, f4, f5, f6], "gun35/fasulye")
    render_post([k1, k2, k3, k4, k5, k6], "gun35/kisaltma")
    render_story(story, "gun35/hikaye")
