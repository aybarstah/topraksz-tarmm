import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ KEREVİZ ----------
k1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ KEREVİZ</span>
<h1 style="margin-top:50px">Kereviz<br>suda yetişir mi?<br>🌿</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Yetişir; ama <span class="hl">sabır, bol su ve</span><br><span class="hl">dengeli besin</span> ister.</p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(620 0)">
  <path d="M100 250 C95 180 90 120 70 60" stroke="#8DBB5A" stroke-width="16" fill="none" stroke-linecap="round"/>
  <path d="M130 250 C130 170 130 110 130 40" stroke="#7FB04F" stroke-width="18" fill="none" stroke-linecap="round"/>
  <path d="M160 250 C165 180 175 120 195 65" stroke="#8DBB5A" stroke-width="16" fill="none" stroke-linecap="round"/>
  <g fill="#5E9A3E"><circle cx="62" cy="48" r="26"/><circle cx="88" cy="40" r="20"/><circle cx="130" cy="28" r="28"/><circle cx="105" cy="22" r="18"/><circle cx="156" cy="24" r="18"/><circle cx="200" cy="52" r="26"/><circle cx="176" cy="42" r="18"/></g>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Sapı da yaprağı da yenir →</text><text x="0" y="160" fill="#7A6A52" font-size="26">dıştan topla, yeniden çıksın</text></g>
</svg></div>"""

k2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Bir tür,<br>üç farklı kereviz</h2>
<p><i>Apium graveolens</i>, maydanozgiller ailesindendir. Aynı türün farklı tipleri vardır:</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">🥬</div><p style="font-size:30px"><b>Sap kerevizi:</b> kalın, gevrek saplar için yetiştirilir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌿</div><p style="font-size:30px"><b>Yaprak kerevizi:</b> ince saplı, bol yapraklı; <span class="hl">topraksızda en kolayı.</span></p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🥔</div><p style="font-size:30px"><b>Kök kereviz:</b> bildiğimiz yumru; topraksız sistemde daha zahmetlidir.</p></div></div>"""

k3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Kovada kereviz<br>düzeni</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
 <!-- bitki -->
 <path d="M280 440 C272 360 255 260 220 170" stroke="#8DBB5A" stroke-width="16" fill="none" stroke-linecap="round"/>
 <path d="M300 440 C300 350 300 240 300 140" stroke="#7FB04F" stroke-width="18" fill="none" stroke-linecap="round"/>
 <path d="M320 440 C330 360 350 260 385 175" stroke="#8DBB5A" stroke-width="16" fill="none" stroke-linecap="round"/>
 <path d="M292 440 C292 390 294 340 296 300" stroke="#B9D98C" stroke-width="10" fill="none" stroke-linecap="round"/>
 <g fill="#5E9A3E"><circle cx="212" cy="155" r="30"/><circle cx="245" cy="140" r="22"/><circle cx="300" cy="120" r="32"/><circle cx="270" cy="110" r="20"/><circle cx="330" cy="112" r="20"/><circle cx="390" cy="158" r="30"/><circle cx="360" cy="145" r="22"/></g>
 <!-- kova -->
 <path d="M190 440 L410 440 L390 600 L210 600 Z" fill="#5B6B57"/>
 <rect x="180" y="430" width="240" height="22" rx="8" fill="#2E3B2A"/>
 <path d="M220 470 L380 470" stroke="#7FB0C9" stroke-width="6"/>
 <circle cx="300" cy="575" r="10" fill="#F4EBDD"/><circle cx="285" cy="545" r="6" fill="#F4EBDD"/><circle cx="312" cy="520" r="5" fill="#F4EBDD"/>
 <!-- etiketler -->
 <path d="M400 230 L520 160" stroke="#B59A6E" stroke-width="3"/>
 <text x="530" y="150" font-size="28" fill="#2F5D2D">Dış saplar</text>
 <text x="530" y="185" font-size="23" fill="#7A6A52" font-weight="600">hasat buradan başlar</text>
 <path d="M300 320 L520 300" stroke="#B59A6E" stroke-width="3"/>
 <text x="530" y="290" font-size="28" fill="#2F5D2D">Orta / genç saplar</text>
 <text x="530" y="325" font-size="23" fill="#7A6A52" font-weight="600">bunlara dokunma</text>
 <path d="M420 441 L520 441" stroke="#B59A6E" stroke-width="3"/>
 <text x="530" y="432" font-size="28" fill="#2F5D2D">Hidroton + file saksı</text>
 <text x="530" y="467" font-size="23" fill="#7A6A52" font-weight="600">bitkiyi sabitler</text>
 <path d="M320 560 L520 560" stroke="#B59A6E" stroke-width="3"/>
 <text x="530" y="552" font-size="28" fill="#2F5D2D">Hava taşı</text>
 <text x="530" y="587" font-size="23" fill="#7A6A52" font-weight="600">DWC'de kök oksijen ister</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Sap kerevizi için <tspan fill="#2F5D2D" font-weight="800">DWC kova ya da damla + cocopeat;</tspan></text>
  <text x="20" y="755">yaprak kerevizi NFT ve Kratky'de de olur.</text>
 </g>
</svg></div>"""

k4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Tohumdan<br>hasada</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🔆</div><p style="font-size:29px"><b>Tohum çok küçüktür</b> ve çimlenmek için ışığı sever; gömme, nemli küpün <span class="hl">üstüne serp.</span></p></div>
<div class="card" style="padding:20px 32px"><div class="ic">⏳</div><p style="font-size:29px"><b>Çimlenme yavaştır,</b> çoğu zaman 2-3 hafta sürer; küpü kurutma.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌱</div><p style="font-size:29px"><b>Kökler küpten görününce</b> sisteme aktar; fide başta yavaş büyür.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💧</div><p style="font-size:29px"><b>Kökü hiç susuz bırakma;</b> su sıkıntısı çeken kerevizin sapı lifli ve acı olur.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Dış sapları dipten kes;</b> ortadaki genç saplar büyümeye devam eder.</p></div></div>"""

k5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🖤</div><p style="font-size:29px"><b>Göbekteki genç yapraklar kararıyorsa</b> kalsiyum taşınamıyor olabilir; hava akışını artır, su düzenli olsun.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪓</div><p style="font-size:29px"><b>Saplarda enine çatlaklar</b> bor eksikliğinin işareti olabilir; mikro elementli gübre kullan.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">❄️</div><p style="font-size:29px"><b>Genç bitki uzun süre soğukta</b> kalırsa erken çiçeğe kalkabilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🐛</div><p style="font-size:29px"><b>Yaprakta kıvrım kıvrım beyaz yollar</b> galeri sineğidir; yaprak bitine de bak.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌥️</div><p style="font-size:29px"><b>Sapları ışıktan saklamak</b> (beyazlatma) şart değil; sadece daha açık renk, daha yumuşak tat verir.</p></div></div>"""

k6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🌿</div><p style="font-size:33px">Başlangıç için <b>yaprak kerevizi.</b></p></div>
<div class="card"><div class="ic">🔆</div><p style="font-size:33px">Tohumu <b>gömme,</b> sabırla bekle.</p></div>
<div class="card"><div class="ic">💧</div><p style="font-size:33px">Su <b>hiç kesilmesin.</b></p></div>
<div class="card"><div class="ic">✂️</div><p style="font-size:33px">Dıştan topla, <span class="hl">içi büyüsün.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sen kerevizin en çok hangisini seversin: sap, yaprak, kök?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: YETİŞTİRME ÇADIRI ----------
c1 = """<div class="pad" style="padding-top:150px">
<span class="tag">YETİŞTİRME ÇADIRI</span>
<h1 style="margin-top:50px;font-size:90px">Evde bir oda<br>yerine bir<br>çadır ⛺</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Kışın ışık, ısı ve nemi<br><span class="hl">tek kutuda yönetmenin</span> yolu.</p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(620 0)">
  <rect x="20" y="10" width="250" height="235" rx="10" fill="#2E3B2A"/>
  <rect x="34" y="24" width="222" height="207" rx="6" fill="#D9DDE0"/>
  <rect x="80" y="40" width="130" height="16" rx="4" fill="#3C6E3A"/>
  <path d="M90 56 L60 200 L230 200 L200 56 Z" fill="#F7D98B" opacity="0.55"/>
  <rect x="85" y="195" width="120" height="30" rx="6" fill="#5B6B57"/>
  <g fill="#5E9A3E"><circle cx="110" cy="188" r="14"/><circle cx="145" cy="182" r="16"/><circle cx="180" cy="188" r="14"/></g>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">İçi parlak, dışı karanlık →</text><text x="0" y="160" fill="#7A6A52" font-size="26">ışık içeride kalır</text></g>
</svg></div>"""

c2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Çadır neden<br>işe yarar?</h2>
<p>Metal iskelet, dışı ışık geçirmez kumaş, içi <b>yansıtıcı</b> (gümüş renkli) kaplama.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">🪞</div><p style="font-size:30px"><b>Yansıtıcı iç yüzey</b> duvara kaçan ışığı bitkiye geri gönderir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌡️</div><p style="font-size:30px"><b>Kapalı alan:</b> sıcaklık ve nem daha kolay kontrol edilir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🏠</div><p style="font-size:30px"><b>Ev rahat eder:</b> LED ışığı odaya taşmaz, toprak/su dağınıklığı içeride kalır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">📐</div><p style="font-size:30px"><b>Yaygın ölçüler:</b> 60×60, 80×80, 120×120 cm. Tavan yüksekliğini de ölç.</p></div></div>"""

c3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Çadırın<br>içi nasıl kurulur?</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
 <!-- çadır -->
 <rect x="60" y="40" width="400" height="580" rx="10" fill="#2E3B2A"/>
 <rect x="74" y="54" width="372" height="552" rx="6" fill="#D9DDE0"/>
 <!-- egzoz -->
 <rect x="330" y="70" width="90" height="46" rx="10" fill="#7A6A52"/>
 <path d="M420 93 L470 93" stroke="#7A6A52" stroke-width="22"/>
 <path d="M478 93 l20 -12 M478 93 l20 12" stroke="#B59A6E" stroke-width="4"/>
 <!-- askı + led -->
 <path d="M160 58 L160 150 M260 58 L260 150" stroke="#5B6B57" stroke-width="3"/>
 <rect x="130" y="150" width="160" height="20" rx="5" fill="#3C6E3A"/>
 <path d="M140 170 L100 470 L320 470 L280 170 Z" fill="#F7D98B" opacity="0.5"/>
 <!-- klips fan -->
 <circle cx="410" cy="330" r="26" fill="#FFF9EE" stroke="#5B6B57" stroke-width="5"/>
 <path d="M410 310 L410 350 M390 330 L430 330" stroke="#5B6B57" stroke-width="5"/>
 <!-- higrometre -->
 <rect x="96" y="380" width="46" height="34" rx="6" fill="#FFF9EE" stroke="#5B6B57" stroke-width="3"/>
 <!-- depo + bitki -->
 <rect x="130" y="490" width="200" height="70" rx="10" fill="#5B6B57"/>
 <g fill="#5E9A3E"><circle cx="165" cy="478" r="20"/><circle cx="230" cy="470" r="24"/><circle cx="295" cy="478" r="20"/></g>
 <!-- giriş -->
 <rect x="74" y="570" width="60" height="26" rx="5" fill="#B59A6E"/>
 <path d="M10 583 L66 583" stroke="#7FB0C9" stroke-width="6"/><path d="M66 583 l-16 -10 l0 20 Z" fill="#7FB0C9"/>
 <!-- etiketler -->
 <text x="510" y="85" font-size="28" fill="#2F5D2D">Egzoz fanı (üstte)</text>
 <text x="510" y="118" font-size="23" fill="#7A6A52" font-weight="600">sıcak, nemli havayı atar</text>
 <path d="M290 160 L500 200" stroke="#B59A6E" stroke-width="3"/>
 <text x="510" y="195" font-size="28" fill="#2F5D2D">Ayarlı askıda LED</text>
 <text x="510" y="228" font-size="23" fill="#7A6A52" font-weight="600">bitki boyuna göre in/kalk</text>
 <path d="M436 330 L500 320" stroke="#B59A6E" stroke-width="3"/>
 <text x="510" y="315" font-size="28" fill="#2F5D2D">İç fan</text>
 <text x="510" y="348" font-size="23" fill="#7A6A52" font-weight="600">yaprakları hafif sallasın</text>
 <path d="M142 397 L500 430" stroke="#B59A6E" stroke-width="3"/>
 <text x="510" y="425" font-size="28" fill="#2F5D2D">Termometre/higrometre</text>
 <text x="510" y="458" font-size="23" fill="#7A6A52" font-weight="600">bitki hizasında</text>
 <text x="510" y="565" font-size="28" fill="#2F5D2D">Alt hava girişi</text>
 <text x="510" y="598" font-size="23" fill="#7A6A52" font-weight="600">temiz hava alttan girer</text>
 <path d="M134 583 L500 583" stroke="#B59A6E" stroke-width="3" stroke-dasharray="8 8"/>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Sıcak hava yükselir: <tspan fill="#2F5D2D" font-weight="800">üstten at, alttan al.</tspan></text>
  <text x="20" y="755">Işık ve fanı zamanlayıcıya bağla.</text>
 </g>
</svg></div>"""

c4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Kurulum<br>sırası</h2>
<div class="card" style="padding:20px 32px"><div class="ic">📏</div><p style="font-size:29px"><b>Yeri seç:</b> prize yakın, düz zemin; çadırın yanına ve üstüne fan için boşluk bırak.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💡</div><p style="font-size:29px"><b>LED'i çadır alanına</b> göre seç; üreticinin kapsama alanı tablosuna bak.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌬️</div><p style="font-size:29px"><b>Egzoz fanını üste,</b> iç fanı bitkilerin yanına kur; havayı hiç durgun bırakma.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">⏲️</div><p style="font-size:29px"><b>Zamanlayıcı bağla:</b> ışık süresini bitkiye göre ayarla, her gün aynı saatte açılsın.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌡️</div><p style="font-size:29px"><b>İlk gün boş çalıştır,</b> sıcaklık ve nemi ölç; bitkileri <span class="hl">sonra</span> koy.</p></div></div>"""

c5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🍄</div><p style="font-size:29px"><b>Fansız kapalı çadır:</b> nem birikir; küf ve yoğuşma kaçınılmaz olur.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔥</div><p style="font-size:29px"><b>LED'i çok yakın asmak</b> yaprakları ağartır; bitki boylandıkça yüksekliği ayarla.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧊</div><p style="font-size:29px"><b>Kışın soğuk zemin</b> depoyu soğutur; altına yalıtım levhası koy.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔌</div><p style="font-size:29px"><b>Prizler yerde, depo prizin üstünde</b> olmasın; uzatmaları yüksekte tut, kaçak akım rölesi kullan.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌙</div><p style="font-size:29px"><b>Karanlık süresinde</b> fermuarı kapalı tut; ışık sızması bazı bitkilerin çiçeklenmesini bozar.</p></div></div>"""

c6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🪞</div><p style="font-size:33px"><b>Yansıtıcı iç</b> = ışık boşa gitmez.</p></div>
<div class="card"><div class="ic">🌬️</div><p style="font-size:33px"><b>Üstten at,</b> alttan al, içte salla.</p></div>
<div class="card"><div class="ic">⏲️</div><p style="font-size:33px">Işık ve fan <b>zamanlayıcıda.</b></p></div>
<div class="card"><div class="ic">🌡️</div><p style="font-size:33px">Önce ölç, <span class="hl">sonra bitki koy.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sen bitkilerini nerede yetiştiriyorsun: çadır, raf, pencere önü?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">Sap kerevizi<br>ile kök kereviz<br>aynı tür! 🌿</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Sap kerevizi, yaprak kerevizi ve bildiğimiz yumru kereviz: hepsi <span class="hl"><i>Apium graveolens</i>.</span> Fark, hangi kısmı için seçildikleri.</p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">💧</div><p style="font-size:40px"><b>Kereviz suda nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([k1, k2, k3, k4, k5, k6], "gun29/kereviz")
    render_post([c1, c2, c3, c4, c5, c6], "gun29/cadir")
    render_story(story, "gun29/hikaye")
