import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ MARUL ÇEŞİTLERİ ----------
m1 = """<div class="pad" style="padding-top:150px">
<span class="tag">MARUL ÇEŞİTLERİ</span>
<h1 style="margin-top:50px">Hangi marul<br>topraksıza<br>daha uygun? 🥬</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Kıvırcık, göbekli, yedikule…<br><span class="hl">hepsi aynı hızda büyümez.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(600 10)">
  <g fill="#7FB04F"><ellipse cx="60" cy="170" rx="48" ry="40"/><ellipse cx="30" cy="150" rx="34" ry="30"/><ellipse cx="92" cy="150" rx="34" ry="30"/><ellipse cx="60" cy="130" rx="30" ry="28"/></g>
  <g fill="#9C3D4A"><ellipse cx="170" cy="175" rx="40" ry="34"/><ellipse cx="150" cy="150" rx="28" ry="26"/><ellipse cx="192" cy="150" rx="28" ry="26"/></g>
  <g fill="#5E9A3E"><path d="M250 210 C232 150 236 70 262 20 C290 70 292 150 276 210 Z"/><path d="M262 210 C266 140 280 80 300 50 C306 110 296 170 286 210 Z" fill="#6FA84B"/></g>
  <rect x="0" y="205" width="312" height="14" rx="7" fill="#C9B48E"/>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Aynı tür, farklı tip →</text><text x="0" y="160" fill="#7A6A52" font-size="26">seçim hasat süresini değiştirir</text></g>
</svg></div>"""

m2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Hepsi aynı tür:<br><i>Lactuca sativa</i></h2>
<p>Tezgâhtaki marulların çoğu <b>tek bir türün</b> farklı tipleridir. Fark; yaprak yapısında, baş bağlayıp bağlamamasında ve <b>büyüme süresinde.</b></p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">🌿</div><p style="font-size:30px"><b>Baş bağlamayanlar</b> (yaprak marul) daha çabuk hasada gelir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🥬</div><p style="font-size:30px"><b>Sıkı baş bağlayanlar</b> (göbekli) daha uzun sürer, serinlik ister.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌡️</div><p style="font-size:30px"><b>Hepsi serin sever;</b> sıcak ve uzun günde <span class="hl">tohuma kalkar.</span></p></div></div>"""

m3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">4 tip, 4 karakter</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <g font-family="Poppins" font-weight="700">
 <rect x="20" y="10" width="425" height="375" rx="26" fill="#FFF9EE"/>
 <rect x="467" y="10" width="425" height="375" rx="26" fill="#FFF9EE"/>
 <rect x="20" y="405" width="425" height="375" rx="26" fill="#FFF9EE"/>
 <rect x="467" y="405" width="425" height="375" rx="26" fill="#FFF9EE"/>
 <!-- 1 yaprak/kıvırcık -->
 <g fill="#7FB04F"><path d="M232 200 C170 200 140 160 150 120 C175 140 190 130 200 105 C215 130 235 125 232 90 C255 120 270 120 290 100 C300 130 320 140 330 125 C340 165 300 200 232 200 Z"/></g>
 <g fill="#9C3D4A" opacity=".9"><path d="M232 205 C200 205 180 190 178 172 C196 180 206 170 210 155 C222 170 240 168 245 150 C255 170 270 172 286 165 C284 190 262 205 232 205 Z"/></g>
 <text x="232" y="260" font-size="32" text-anchor="middle" fill="#2F5D2D">Yaprak (kıvırcık)</text>
 <text x="232" y="300" font-size="24" text-anchor="middle" fill="#7A6A52" font-weight="600">lolo, meşe yaprağı…</text>
 <text x="232" y="345" font-size="25" text-anchor="middle" fill="#3C6E3A">✅ en kolay, en hızlı</text>
 <!-- 2 tereyağı -->
 <g><ellipse cx="679" cy="160" rx="95" ry="55" fill="#A7C77A"/><ellipse cx="679" cy="150" rx="65" ry="42" fill="#C7DD9A"/><ellipse cx="679" cy="142" rx="35" ry="25" fill="#E3EDBE"/></g>
 <text x="679" y="260" font-size="32" text-anchor="middle" fill="#2F5D2D">Tereyağı marulu</text>
 <text x="679" y="300" font-size="24" text-anchor="middle" fill="#7A6A52" font-weight="600">yumuşak, gevşek baş</text>
 <text x="679" y="345" font-size="25" text-anchor="middle" fill="#3C6E3A">✅ topraksızda çok yaygın</text>
 <!-- 3 yedikule -->
 <g><path d="M210 610 C195 540 205 470 232 430 C260 470 270 540 255 610 Z" fill="#5E9A3E"/><path d="M222 610 C222 550 236 500 262 470 C272 530 262 580 250 610 Z" fill="#7FB04F"/><path d="M232 610 L232 450" stroke="#E3EDBE" stroke-width="5"/></g>
 <text x="232" y="655" font-size="32" text-anchor="middle" fill="#2F5D2D">Yedikule (marul)</text>
 <text x="232" y="695" font-size="24" text-anchor="middle" fill="#7A6A52" font-weight="600">uzun, dik yapraklar</text>
 <text x="232" y="740" font-size="25" text-anchor="middle" fill="#B5683E">⚠️ yükseklik ve aralık ister</text>
 <!-- 4 göbekli -->
 <g><circle cx="679" cy="545" r="78" fill="#A7C77A"/><circle cx="679" cy="550" r="55" fill="#C7DD9A"/><path d="M630 545 C650 520 708 520 728 545" stroke="#E3EDBE" stroke-width="6" fill="none"/></g>
 <text x="679" y="655" font-size="32" text-anchor="middle" fill="#2F5D2D">Göbekli (aysberg)</text>
 <text x="679" y="695" font-size="24" text-anchor="middle" fill="#7A6A52" font-weight="600">sıkı, gevrek baş</text>
 <text x="679" y="740" font-size="25" text-anchor="middle" fill="#B5683E">⚠️ en uzun süren, serin ister</text>
 </g>
</svg></div>"""

m4 = """<div class="pad" style="padding-top:150px">
<span class="tag">SİSTEME GÖRE</span>
<h2 style="font-size:60px;margin:22px 0 26px">Nerede hangisi<br>iyi gider?</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🫙</div><p style="font-size:29px"><b>Kratky ve küçük DWC:</b> yaprak ve tereyağı marulu; tek kapta bile hasat alınır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">〰️</div><p style="font-size:29px"><b>NFT:</b> yaprak ve tereyağı marulu kanala rahat sığar; yedikuleye daha geniş aralık ver.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Uzun hasat istiyorsan:</b> yaprak marul seç, <b>dış yapraklardan</b> kopararak topla.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🥗</div><p style="font-size:29px"><b>Baş bağlayan tipleri</b> tek seferde, <span class="hl">bütün olarak</span> hasat edersin.</p></div></div>"""

m5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌼</div><p style="font-size:29px"><b>Pakette "geç tohuma kalkan"</b> yazan çeşit, ılık ortamda daha uzun hasat verir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔴</div><p style="font-size:29px"><b>Kırmızı yapraklı çeşitler</b> az ışıkta soluk ve yeşilimsi kalabilir; renk ışıkla koyulaşır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔥</div><p style="font-size:29px"><b>Çok sıcakta</b> marul tohumunun çimlenmesi düşer; serin bir köşede çimlendir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🟤</div><p style="font-size:29px"><b>Göbekli tiplerde</b> iç yapraklar kapalı kaldığı için <span class="hl">uç yanığı</span> riski daha yüksektir.</p></div></div>"""

m6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🌿</div><p style="font-size:33px"><b>Yeni başlıyorsan</b> yaprak marul.</p></div>
<div class="card"><div class="ic">🥬</div><p style="font-size:33px"><b>Tereyağı marulu</b> da kolay ve hızlı.</p></div>
<div class="card"><div class="ic">📏</div><p style="font-size:33px"><b>Yedikuleye</b> yer, <b>göbekliye</b> sabır.</p></div>
<div class="card"><div class="ic">🌡️</div><p style="font-size:33px">Hepsi <span class="hl">serinlik sever.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sen hangisini yetiştiriyorsun: kıvırcık mı, yedikule mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: SU POMPASI SEÇİMİ ----------
p1 = """<div class="pad" style="padding-top:150px">
<span class="tag">POMPA REHBERİ</span>
<h1 style="margin-top:50px;font-size:84px">Kutudaki<br>"1000 L/saat"<br>seni yanıltmasın 💧</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Doğru pompa = doğru debi<br><span class="hl">doğru yükseklikte.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(620 0)">
  <rect x="20" y="120" width="260" height="120" rx="14" fill="#5B6B57"/>
  <rect x="32" y="132" width="236" height="96" rx="8" fill="#7FB0C9"/>
  <rect x="110" y="170" width="80" height="50" rx="10" fill="#2E3B2A"/>
  <path d="M150 170 L150 30 L250 30" stroke="#3C6E3A" stroke-width="12" fill="none" stroke-linecap="round"/>
  <path d="M255 40 L255 80" stroke="#7FB0C9" stroke-width="8" stroke-dasharray="8 8" stroke-linecap="round"/>
  <text x="162" y="105" font-family="Poppins" font-size="22" font-weight="700" fill="#7A6A52">yükseklik ↑</text>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Dalgıç pompa →</text><text x="0" y="160" fill="#7A6A52" font-size="26">iki değere bak: debi + Hmax</text></g>
</svg></div>"""

p2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Etikette yazan<br>2 sayı</h2>
<div class="card" style="padding:22px 32px"><div class="ic">🌊</div><p style="font-size:30px"><b>Debi (L/saat):</b> pompanın saatte bastığı su. Genelde <span class="hl">hiç yükseltmeden</span> ölçülen en yüksek değerdir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">📏</div><p style="font-size:30px"><b>Hmax (metre):</b> suyu en fazla kaç metreye çıkarabildiği. Bu yükseklikte <b>akış neredeyse durur.</b></p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🧩</div><p style="font-size:30px"><b>Hortum boyu, dar hortum, dirsek ve damlatıcılar</b> da debiyi düşürür.</p></div></div>"""

p3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Yükseldikçe<br>debi düşer</h2>
<svg width="912" height="760" viewBox="0 0 912 760">
 <rect x="20" y="10" width="872" height="560" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
 <path d="M130 470 L820 470" stroke="#2E3B2A" stroke-width="5"/>
 <path d="M130 470 L130 60" stroke="#2E3B2A" stroke-width="5"/>
 <path d="M820 470 l-18 -10 l0 20 Z M130 60 l-10 18 l20 0 Z" fill="#2E3B2A"/>
 <path d="M130 110 C320 120 520 190 760 470" stroke="#3C6E3A" stroke-width="10" fill="none" stroke-linecap="round"/>
 <circle cx="130" cy="110" r="14" fill="#F7D98B" stroke="#B59A6E" stroke-width="4"/>
 <circle cx="760" cy="470" r="14" fill="#F7D98B" stroke="#B59A6E" stroke-width="4"/>
 <circle cx="520" cy="250" r="14" fill="#7FB0C9" stroke="#3C6E3A" stroke-width="4"/>
 <path d="M520 250 L520 470" stroke="#7FB0C9" stroke-width="4" stroke-dasharray="10 8"/>
 <text x="155" y="95" font-size="26" fill="#2F5D2D">Kutudaki debi</text>
 <text x="680" y="430" font-size="26" fill="#2F5D2D" text-anchor="end">Hmax: akış ≈ 0</text>
 <text x="545" y="240" font-size="26" fill="#3C6E3A">Senin sistemin</text>
 <text x="475" y="530" font-size="26" fill="#2E3B2A" text-anchor="middle">Yükseklik (pompadan çıkışa) →</text>
 <text x="70" y="270" font-size="26" fill="#2E3B2A" text-anchor="middle" transform="rotate(-90 70 270)">Debi →</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="640">Pompa seçerken <tspan fill="#2F5D2D" font-weight="800">kendi yüksekliğindeki</tspan> debiye bak;</text>
  <text x="20" y="680">üretici çoğu zaman bu eğriyi kutuda ya da kılavuzda verir.</text>
 </g>
</svg></div>"""

p4 = """<div class="pad" style="padding-top:150px">
<span class="tag">SEÇİM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Sisteme göre<br>pompa</h2>
<div class="card" style="padding:20px 32px"><div class="ic">〰️</div><p style="font-size:29px"><b>NFT:</b> pompa genelde <b>sürekli</b> çalışır; ince, kesintisiz bir su filmi yeter, sel gerekmez.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌊</div><p style="font-size:29px"><b>Gel-git:</b> zamanlayıcıyla çalışır; tavayı makul sürede dolduracak debi seç.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💧</div><p style="font-size:29px"><b>Damla:</b> damlatıcıların toplam ihtiyacını karşılayan, <b>basıncı yetecek</b> bir pompa al.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🫧</div><p style="font-size:29px"><b>DWC ve Kratky:</b> su pompası şart değil; DWC'de iş <span class="hl">hava pompasında.</span></p></div></div>"""

p5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; GÜVENLİK</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🎚️</div><p style="font-size:29px"><b>Biraz güçlü pompa al,</b> fazlasını vana ya da depoya geri dönen bir kolla kıs.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧽</div><p style="font-size:29px"><b>Ön süngeri düzenli temizle;</b> kök ve tortu tıkayınca debi sessizce düşer.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌡️</div><p style="font-size:29px"><b>Dalgıç pompa suyu biraz ısıtır;</b> küçük depoda ve yazın su sıcaklığını izle.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">⚡</div><p style="font-size:29px"><b>Kaçak akım rölesi olan priz</b> kullan, kabloya <span class="hl">damla halkası</span> bırak; suya elini sokmadan fişi çek.</p></div></div>"""

p6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">📏</div><p style="font-size:33px"><b>Debiye kendi yüksekliğinde</b> bak.</p></div>
<div class="card"><div class="ic">📉</div><p style="font-size:33px"><b>Hmax'ta</b> akış neredeyse sıfır.</p></div>
<div class="card"><div class="ic">🎚️</div><p style="font-size:33px"><b>Biraz güçlü al,</b> vanayla kıs.</p></div>
<div class="card"><div class="ic">⚡</div><p style="font-size:33px">Su + elektrik: <span class="hl">önce güvenlik.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Senin sisteminde pompa kaç saat çalışıyor?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:88px">Kıvırcık da,<br>göbekli de<br>aynı tür! 🥬</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Kıvırcık, tereyağı, yedikule ve göbekli marul; hepsi <i>Lactuca sativa</i> türünün <span class="hl">farklı tipleri.</span></p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🌱</div><p style="font-size:40px"><b>Topraksızda hangisi daha kolay?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([m1, m2, m3, m4, m5, m6], "gun27/marul")
    render_post([p1, p2, p3, p4, p5, p6], "gun27/pompa")
    render_story(story, "gun27/hikaye")
