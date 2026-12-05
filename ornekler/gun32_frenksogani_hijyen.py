import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ FRENK SOĞANI ----------
s1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ FRENK SOĞANI</span>
<h1 style="margin-top:50px">Bir kez ek,<br>defalarca kes:<br>frenk soğanı ✂️</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Mutfağın en kolay yeşilliklerinden;<br><span class="hl">dibinden kestikçe</span> yeniden sürer.</p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(600 0)">
  <g stroke="#5E9A3E" stroke-width="9" fill="none" stroke-linecap="round">
   <path d="M150 240 C140 170 110 110 90 50"/><path d="M150 240 C150 160 150 100 150 30"/>
   <path d="M150 240 C160 170 190 110 215 55"/><path d="M150 240 C130 190 90 150 55 110"/>
   <path d="M150 240 C170 190 215 150 250 115"/>
  </g>
  <path d="M150 240 C152 170 175 110 180 60" stroke="#7FB04F" stroke-width="5" fill="none"/>
  <circle cx="180" cy="48" r="22" fill="#B98CC4"/><circle cx="172" cy="40" r="6" fill="#D8B9E0"/><circle cx="188" cy="52" r="5" fill="#D8B9E0"/>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">İnce, içi boş yapraklar →</text><text x="0" y="160" fill="#7A6A52" font-size="26">hafif soğan aroması</text></g>
</svg></div>"""

s2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Soğanın ince<br>yapraklı akrabası</h2>
<p><i>Allium schoenoprasum</i>; soğan, sarımsak ve pırasa ile aynı cinstendir (<b>Allium</b>).</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">🌿</div><p style="font-size:30px"><b>Yaprakları ince ve içi boş</b> (boru gibi); tadı soğandan çok daha hafiftir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">♻️</div><p style="font-size:30px"><b>Çok yıllıktır:</b> zamanla sık bir <span class="hl">öbek</span> oluşturur, yıllarca üretir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🧅</div><p style="font-size:30px"><b>Taze soğan değildir:</b> ayrı bir türdür, iri baş yapmaz.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">💜</div><p style="font-size:30px"><b>Mor-pembe top çiçekleri</b> de yenir; salataya renk katar.</p></div></div>"""

s3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">İki yoldan<br>başlayabilirsin</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="420" height="640" rx="26" fill="#FFF9EE"/>
 <rect x="472" y="10" width="420" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <text x="230" y="70" font-size="34" fill="#2F5D2D" text-anchor="middle">1) TOHUMDAN</text>
  <rect x="130" y="200" width="200" height="200" rx="14" fill="#C9B79A"/>
  <g stroke="#B3A07F" stroke-width="3"><path d="M130 250 L330 250"/><path d="M130 300 L330 300"/><path d="M130 350 L330 350"/></g>
  <g fill="#2A241F"><circle cx="200" cy="196" r="7"/><circle cx="225" cy="192" r="7"/><circle cx="250" cy="197" r="7"/><circle cx="270" cy="193" r="6"/><circle cx="214" cy="204" r="6"/></g>
  <g stroke="#5E9A3E" stroke-width="5" stroke-linecap="round"><path d="M210 190 L205 120"/><path d="M230 188 L232 110"/><path d="M252 190 L262 122"/></g>
  <text x="230" y="460" font-size="25" fill="#2F5D2D" text-anchor="middle">Bir küpe birkaç tohum</text>
  <text x="230" y="495" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">birlikte büyüyüp öbek olur</text>
  <text x="230" y="555" font-size="25" fill="#2F5D2D" text-anchor="middle">Çimlenme yavaş</text>
  <text x="230" y="590" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">çoğu zaman 1-2 hafta</text>

  <text x="682" y="70" font-size="34" fill="#2F5D2D" text-anchor="middle">2) ÖBEKTEN</text>
  <g stroke="#5E9A3E" stroke-width="6" stroke-linecap="round"><path d="M620 300 L605 150"/><path d="M640 300 L640 140"/><path d="M660 300 L672 150"/>
   <path d="M710 300 L700 160"/><path d="M730 300 L735 145"/><path d="M750 300 L770 165"/></g>
  <g fill="#EDE3CF" stroke="#C9B79A" stroke-width="3"><ellipse cx="640" cy="310" rx="38" ry="16"/><ellipse cx="732" cy="310" rx="38" ry="16"/></g>
  <g stroke="#D8C9A8" stroke-width="3" fill="none"><path d="M625 322 L615 380"/><path d="M640 324 L642 390"/><path d="M655 322 L668 378"/>
   <path d="M718 322 L708 380"/><path d="M732 324 L734 392"/><path d="M748 322 L760 378"/></g>
  <path d="M686 120 L686 400" stroke="#B5525E" stroke-width="4" stroke-dasharray="12 10"/>
  <text x="682" y="460" font-size="25" fill="#2F5D2D" text-anchor="middle">Köklü öbeği böl</text>
  <text x="682" y="495" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">birkaç sürgünlük parçalar</text>
  <text x="682" y="555" font-size="25" fill="#2F5D2D" text-anchor="middle">Toprağı tamamen yıka</text>
  <text x="682" y="590" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">sisteme toprak girmesin</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Soğangil tohumları <tspan fill="#2F5D2D" font-weight="800">çabuk bayatlar;</tspan> paketteki</text>
  <text x="20" y="755">tarihe bak, mümkünse taze tohum kullan.</text>
 </g>
</svg></div>"""

s4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Küpten<br>hasada</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌱</div><p style="font-size:29px"><b>Çimlendir:</b> nemli kaya yünü küpe birkaç tohum ek, ılık tut.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪴</div><p style="font-size:29px"><b>Aktar:</b> kökler küpten görününce Kratky, DWC ya da NFT sistemine al.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💡</div><p style="font-size:29px"><b>Işık:</b> yarı gölgeye dayanır ama bol ışıkta yapraklar daha gür ve dolgun olur.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Hasat:</b> yapraklar boylanınca makasla <span class="hl">dipten birkaç santim</span> bırakarak kes.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔁</div><p style="font-size:29px"><b>Bekle:</b> kesilen öbek yeni yapraklar sürer; hasadı dönüşümlü yap.</p></div></div>"""

s5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Sadece uçları kırpma:</b> kesik uçlar kuruyup sararabilir. Dipten kes, yerine taze yaprak gelsin.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💜</div><p style="font-size:29px"><b>Çiçek sapı serttir,</b> yenmez. Çiçeği topla, sapı dipten kes; yaprak üretimi sürsün.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🫧</div><p style="font-size:29px"><b>Ilık, durgun su</b> kök çürümesine yol açabilir; DWC'de hava taşı kullan.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔍</div><p style="font-size:29px"><b>Yapraklarda gümüşi çizgiler</b> thrips belirtisi olabilir; yaprak altlarını kontrol et.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧺</div><p style="font-size:29px"><b>Öbek çok sıklaşınca</b> böl; <span class="hl">yeni bitkiler</span> kazanırsın.</p></div></div>"""

s6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🌰</div><p style="font-size:33px">Küpe <b>birkaç tohum</b> birlikte.</p></div>
<div class="card"><div class="ic">🧼</div><p style="font-size:33px">Öbekten başlarsan <b>toprağı yıka.</b></p></div>
<div class="card"><div class="ic">✂️</div><p style="font-size:33px"><b>Dipten kes,</b> uçtan kırpma.</p></div>
<div class="card"><div class="ic">♻️</div><p style="font-size:33px">Çok yıllık: <span class="hl">yıllarca üretir.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Frenk soğanını en çok neye katarsın?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: SİSTEMDE HİJYEN ----------
k1 = """<div class="pad" style="padding-top:150px">
<span class="tag">SİSTEMDE HİJYEN</span>
<h1 style="margin-top:50px;font-size:88px">Bir bitki<br>hastalanınca<br>hepsi mi gider? 🦠</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Ortak su kullanan sistemde<br><span class="hl">önlem, tedaviden kolaydır.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(560 30)">
  <rect x="0" y="120" width="340" height="44" rx="22" fill="#7FB0C9"/>
  <g fill="#5E9A3E"><circle cx="50" cy="80" r="30"/><circle cx="130" cy="80" r="30"/><circle cx="210" cy="80" r="30"/></g>
  <circle cx="290" cy="80" r="30" fill="#C2A35A"/>
  <g stroke="#3C6E3A" stroke-width="5"><path d="M50 110 L50 128"/><path d="M130 110 L130 128"/><path d="M210 110 L210 128"/></g>
  <path d="M290 110 L290 128" stroke="#8A6B3A" stroke-width="5"/>
  <path d="M280 142 L40 142" stroke="#B5525E" stroke-width="4" stroke-dasharray="10 8"/>
  <path d="M52 134 L36 142 L52 150" stroke="#B5525E" stroke-width="4" fill="none"/>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Aynı su, aynı risk →</text><text x="0" y="160" fill="#7A6A52" font-size="26">hastalık suyla yayılabilir</text></g>
</svg></div>"""

k2 = """<div class="pad" style="padding-top:150px">
<span class="tag">NEDEN?</span>
<h2>Bütün kökler<br>aynı suda</h2>
<p>NFT, gel-git ya da ortak depolu sistemlerde tüm bitkiler <b>aynı besin çözeltisini</b> paylaşır.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">🦠</div><p style="font-size:30px"><b>Suyla taşınan hastalıklar</b> (ör. <i>Pythium</i> kök çürümesi) bir bitkiden diğerlerine geçebilir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🚪</div><p style="font-size:30px"><b>Sorun çoğu zaman dışarıdan girer:</b> yeni fide, kirli alet, eller, toz ve böcekler.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🛡️</div><p style="font-size:30px"><b>Kapıyı kapatmak,</b> hastalık başladıktan sonra uğraşmaktan <span class="hl">çok daha kolay.</span></p></div></div>"""

k3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Hastalık nereden<br>girer?</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <!-- depo -->
  <rect x="306" y="250" width="300" height="200" rx="20" fill="#5B6B57"/>
  <rect x="326" y="300" width="260" height="130" rx="12" fill="#7FB0C9"/>
  <rect x="296" y="236" width="320" height="26" rx="10" fill="#3C6E3A"/>
  <text x="456" y="380" font-size="30" fill="#FFF9EE" text-anchor="middle">DEPO</text>
  <!-- girdi yolları -->
  <g stroke="#B5525E" stroke-width="4" stroke-dasharray="10 8" fill="none">
   <path d="M230 110 L320 230"/><path d="M682 110 L592 230"/><path d="M230 560 L320 450"/><path d="M682 560 L592 450"/><path d="M210 340 L300 340"/><path d="M702 340 L612 340"/>
  </g>
  <text x="170" y="70" font-size="27" fill="#2F5D2D" text-anchor="middle">🌱 Yeni fide</text>
  <text x="170" y="102" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">hastalık/zararlıyla gelir</text>
  <text x="742" y="70" font-size="27" fill="#2F5D2D" text-anchor="middle">✂️ Kirli makas</text>
  <text x="742" y="102" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">bitkiden bitkiye taşır</text>
  <text x="115" y="335" font-size="27" fill="#2F5D2D" text-anchor="middle">🖐️ Eller</text>
  <text x="115" y="367" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">toprak, sigara</text>
  <text x="800" y="335" font-size="27" fill="#2F5D2D" text-anchor="middle">🐛 Böcek</text>
  <text x="800" y="367" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">yaprak biti, thrips</text>
  <text x="170" y="600" font-size="27" fill="#2F5D2D" text-anchor="middle">🪣 Yerdeki ekipman</text>
  <text x="170" y="632" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">hortum ucu, kova</text>
  <text x="742" y="600" font-size="27" fill="#2F5D2D" text-anchor="middle">🍂 Açık depo</text>
  <text x="742" y="632" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">toz, ölü yaprak</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Her ok bir kapı: <tspan fill="#2F5D2D" font-weight="800">hepsini kapatmak</tspan> birkaç</text>
  <text x="20" y="755">basit alışkanlıkla mümkün.</text>
 </g>
</svg></div>"""

k4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Günlük hijyen<br>alışkanlıkları</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🧼</div><p style="font-size:29px"><b>Elini yıka</b> ya da eldiven giy; özellikle bahçe toprağına dokunduktan sonra.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Makası sil:</b> bitkiler arasında alkolle ya da dezenfektanla temizle.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🚧</div><p style="font-size:29px"><b>Yeni bitkiyi ayrı tut:</b> sisteme almadan önce bir süre gözle, zararlı var mı bak.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔒</div><p style="font-size:29px"><b>Depoyu kapalı tut,</b> hortumu ve kovayı <span class="hl">yere koyma.</span></p></div>
<div class="card" style="padding:20px 32px"><div class="ic">➡️</div><p style="font-size:29px"><b>Sıra önemli:</b> önce sağlıklı bitkilerle, en son şüpheli olanla ilgilen.</p></div></div>"""

k5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🚬</div><p style="font-size:29px"><b>Sigara içiyorsan</b> domates ve biberden önce elini yıka: tütün mozaik virüsü <span class="hl">tütünden bulaşabilir.</span></p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🥀</div><p style="font-size:29px"><b>"Belki düzelir" deme:</b> kökü kahverengi, kaygan bitkiyi hemen kökleriyle çıkar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🍂</div><p style="font-size:29px"><b>Ölü yaprakları</b> depoda ve kanalda bırakma; çürürken hastalığa zemin hazırlar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧽</div><p style="font-size:29px"><b>Tek sünger, her yer:</b> hasta kabı silen bezle temiz sistemi silme.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧪</div><p style="font-size:29px"><b>Temizlik ürünlerini karıştırma:</b> çamaşır suyu + asit zehirli gaz çıkarır.</p></div></div>"""

k6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🧼</div><p style="font-size:33px"><b>Temiz el,</b> temiz makas.</p></div>
<div class="card"><div class="ic">🚧</div><p style="font-size:33px">Yeni bitki <b>önce ayrı.</b></p></div>
<div class="card"><div class="ic">🔒</div><p style="font-size:33px">Depo <b>kapalı,</b> ekipman yerde değil.</p></div>
<div class="card"><div class="ic">🥀</div><p style="font-size:33px">Hasta bitki <span class="hl">hemen dışarı.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sende hangi alışkanlık eksik?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">Frenk soğanını<br>bir kez ekersin ✂️</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Frenk soğanı <span class="hl">çok yıllıktır:</span> dibinden kestikçe yeniden sürer, yıllarca üretir.</p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🌱</div><p style="font-size:40px"><b>Topraksız nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([s1, s2, s3, s4, s5, s6], "gun32/frenksogani")
    render_post([k1, k2, k3, k4, k5, k6], "gun32/hijyen")
    render_story(story, "gun32/hikaye")
