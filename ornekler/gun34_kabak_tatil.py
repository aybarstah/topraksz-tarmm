import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ KABAK ----------
s1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ KABAK</span>
<h1 style="margin-top:50px">Kabak çiçeği<br>açtı ama kabak<br>yok mu? 🌼</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Sebebi çoğu zaman <span class="hl">tozlaşma.</span><br>Topraksız kabağın sırları burada.</p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(560 10)">
  <ellipse cx="90" cy="150" rx="95" ry="55" fill="#6BA34A" transform="rotate(-15 90 150)"/>
  <ellipse cx="260" cy="140" rx="90" ry="50" fill="#5E9A3E" transform="rotate(12 260 140)"/>
  <rect x="120" y="170" width="150" height="44" rx="22" fill="#4E7D2E"/>
  <rect x="140" y="180" width="80" height="10" rx="5" fill="#7FAE55"/>
  <path d="M270 192 L300 175 L310 192 L300 210 Z" fill="#E9A92C"/>
  <path d="M300 192 C320 160 345 160 340 192 C345 224 320 224 300 192 Z" fill="#F2B632"/>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Dişi çiçeğin arkasında →</text><text x="0" y="160" fill="#7A6A52" font-size="26">minik bir kabak vardır</text></g>
</svg></div>"""

s2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Salatalığın<br>akrabası</h2>
<p>Sakız kabağı (<i>Cucurbita pepo</i>) <b>kabakgiller</b> ailesindendir; salatalık, kavun ve karpuzla akrabadır.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">☀️</div><p style="font-size:30px"><b>Sıcak ve ışık sever;</b> soğuğa hassastır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌼</div><p style="font-size:30px"><b>Aynı bitkide ayrı erkek ve dişi çiçek</b> açar. Meyveyi <span class="hl">dişi çiçek</span> verir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌳</div><p style="font-size:30px"><b>İri yapraklı, yer kaplayan</b> bir bitkidir; bodur (çalı tipi) çeşitler daha az yer ister.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌅</div><p style="font-size:30px"><b>Çiçekler sabah açar,</b> genellikle aynı gün kapanır.</p></div></div>"""

s3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Erkek mi,<br>dişi mi?</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="420" height="640" rx="26" fill="#FFF9EE"/>
 <rect x="472" y="10" width="420" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <text x="230" y="70" font-size="34" fill="#2F5D2D" text-anchor="middle">♂ ERKEK</text>
  <path d="M230 400 L230 230" stroke="#5E9A3E" stroke-width="8"/>
  <path d="M230 230 C170 180 160 120 185 100 C205 140 220 160 230 170 C240 160 255 140 275 100 C300 120 290 180 230 230 Z" fill="#F2B632"/>
  <path d="M230 210 L230 150" stroke="#C9861A" stroke-width="10" stroke-linecap="round"/>
  <text x="230" y="460" font-size="25" fill="#2F5D2D" text-anchor="middle">İnce, uzun sap</text>
  <text x="230" y="500" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">ortada polenli başçık</text>
  <text x="230" y="540" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">çoğu zaman önce açar</text>
  <text x="230" y="590" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">meyve vermez</text>

  <text x="682" y="70" font-size="34" fill="#2F5D2D" text-anchor="middle">♀ DİŞİ</text>
  <rect x="660" y="260" width="44" height="160" rx="22" fill="#4E7D2E"/>
  <rect x="670" y="280" width="10" height="110" rx="5" fill="#7FAE55"/>
  <path d="M682 260 C622 210 612 150 637 130 C657 170 672 190 682 200 C692 190 707 170 727 130 C752 150 742 210 682 260 Z" fill="#F2B632"/>
  <circle cx="682" cy="200" r="16" fill="#E09A1E"/>
  <text x="682" y="460" font-size="25" fill="#2F5D2D" text-anchor="middle">Arkasında minik kabak</text>
  <text x="682" y="500" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">ortada dişicik tepesi</text>
  <text x="682" y="540" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">tozlaşırsa kabak büyür</text>
  <text x="682" y="590" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">tozlaşmazsa sararıp düşer</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Kapalı alanda arı yoksa erkek çiçeğin</text>
  <text x="20" y="755">polenini <tspan fill="#2F5D2D" font-weight="800">elle dişi çiçeğe</tspan> sürebilirsin.</text>
 </g>
</svg></div>"""

s4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Tohumdan<br>hasada</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌡️</div><p style="font-size:29px"><b>Çimlendir:</b> iri tohumu nemli küpe ya da ortama ek; <span class="hl">ılıkta</span> hızlı, soğukta yavaş çimlenir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪣</div><p style="font-size:29px"><b>Geniş yer ver:</b> kova + damla (perlit, cocopeat) ya da hava taşlı büyük DWC kova.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🖌️</div><p style="font-size:29px"><b>Elle tozlaştır:</b> sabah, erkek çiçeğin polenini fırça ya da çiçeğin kendisiyle dişiye sür.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📏</div><p style="font-size:29px"><b>Genç hasat et:</b> kabak çok hızlı büyür; her gün bak, iriyi bekleme.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Sapından makasla kes;</b> düzenli hasat yeni meyveyi teşvik eder.</p></div></div>"""

s5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">⚠️</div><p style="font-size:29px"><b>Acı tadan kabağı yeme, at.</b> Acılık, sağlığa zararlı <span class="hl">kukurbitasin</span> maddesinden olabilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🤍</div><p style="font-size:29px"><b>Yapraklarda beyaz pudra:</b> külleme. Hava akışı sağla, hasta yaprakları kes.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🟤</div><p style="font-size:29px"><b>Meyvenin ucu kararıyorsa</b> çiçek burnu çürüklüğü olabilir; sulamayı düzenli tut.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧤</div><p style="font-size:29px"><b>Sap ve yapraklar batıcı tüylüdür;</b> çalışırken eldiven tak.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌼</div><p style="font-size:29px"><b>Kabak çiçeği yenir!</b> Dolma için erkek çiçekleri topla, tozlaşmaya birkaçını bırak.</p></div></div>"""

s6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">☀️</div><p style="font-size:33px"><b>Sıcak, ışık</b> ve geniş kök alanı.</p></div>
<div class="card"><div class="ic">🌼</div><p style="font-size:33px">Meyve <b>dişi çiçekten</b> gelir.</p></div>
<div class="card"><div class="ic">🖌️</div><p style="font-size:33px">Arı yoksa <b>elle tozlaştır.</b></p></div>
<div class="card"><div class="ic">📏</div><p style="font-size:33px">Kabağı <span class="hl">genç</span> topla.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Kabak çiçeği dolması mı, mücver mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: TATİLE GİDERKEN SİSTEM ----------
t1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TATİL REHBERİ</span>
<h1 style="margin-top:50px;font-size:88px">Tatile gidiyorsun,<br>bitkiler ne<br>olacak? 🧳</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Yola çıkmadan önce<br><span class="hl">sistemini hazırla.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(600 20)">
  <rect x="0" y="70" width="170" height="140" rx="18" fill="#B5525E"/>
  <rect x="55" y="40" width="60" height="34" rx="10" fill="none" stroke="#7A6A52" stroke-width="8"/>
  <rect x="0" y="125" width="170" height="14" fill="#8E3D48"/>
  <circle cx="30" cy="220" r="10" fill="#5B6B57"/><circle cx="140" cy="220" r="10" fill="#5B6B57"/>
  <path d="M220 210 L300 210 L290 120 L230 120 Z" fill="#5B6B57"/>
  <path d="M260 120 L260 60" stroke="#5E9A3E" stroke-width="6"/>
  <ellipse cx="240" cy="80" rx="26" ry="12" fill="#6BA34A" transform="rotate(-25 240 80)"/>
  <ellipse cx="282" cy="70" rx="26" ry="12" fill="#6BA34A" transform="rotate(25 282 70)"/>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Bavul hazır, sistem hazır mı? →</text><text x="0" y="160" fill="#7A6A52" font-size="26">gitmeden önce kontrol listesi</text></g>
</svg></div>"""

t2 = """<div class="pad" style="padding-top:150px">
<span class="tag">NEDEN ÖNEMLİ?</span>
<h2>Kimse bakmazsa<br>ne olur?</h2>
<p>Bitki her gün su içer; depo azalır, EC ve pH kayar. Sen yokken küçük bir arıza <b>büyük kayba</b> dönüşebilir.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">💧</div><p style="font-size:30px"><b>Su biterse</b> pompa kuru çalışır, kökler kurur.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🔌</div><p style="font-size:30px"><b>Elektrik kesilirse</b> pompa ya da hava taşı durur, zamanlayıcı kayabilir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌊</div><p style="font-size:30px"><b>Hortum çıkar ya da dirsek tıkanırsa</b> su yere akar, depo boşalır.</p></div></div>"""

t3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Hangi sistem<br>ne kadar dayanır?</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <rect x="60" y="60" width="200" height="34" rx="17" fill="#7DB04F"/>
  <text x="300" y="88" font-size="28" fill="#2F5D2D">Kratky, fitil</text>
  <text x="300" y="122" font-size="21" fill="#7A6A52" font-weight="600">pompa yok; depo yeterliyse en rahatı</text>

  <rect x="60" y="200" width="160" height="34" rx="17" fill="#B7C95A"/>
  <text x="300" y="228" font-size="28" fill="#2F5D2D">Damla + ortam</text>
  <text x="300" y="262" font-size="21" fill="#7A6A52" font-weight="600">ortam bir süre nem tutar (tampon)</text>

  <rect x="60" y="340" width="120" height="34" rx="17" fill="#E3B54A"/>
  <text x="300" y="368" font-size="28" fill="#2F5D2D">DWC</text>
  <text x="300" y="402" font-size="21" fill="#7A6A52" font-weight="600">hava pompası durursa oksijen azalır</text>

  <rect x="60" y="480" width="70" height="34" rx="17" fill="#D0704F"/>
  <text x="300" y="508" font-size="28" fill="#2F5D2D">NFT, aeroponik</text>
  <text x="300" y="542" font-size="21" fill="#7A6A52" font-weight="600">pompa durunca kökler hızla kurur</text>

  <text x="60" y="610" font-size="21" fill="#7A6A52" font-weight="600">Çubuk: kendi başına dayanma (göreli)</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Riskli sistemde uzun tatil için birinin</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">uğrayıp kontrol etmesi</tspan> en güvenlisidir.</text>
 </g>
</svg></div>"""

t4 = """<div class="pad" style="padding-top:150px">
<span class="tag">KONTROL LİSTESİ</span>
<h2 style="font-size:60px;margin:22px 0 26px">Gitmeden<br>önce</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🔄</div><p style="font-size:29px"><b>Tam değişimi birkaç gün önce yap;</b> son gün yeni bir şey deneme, sorun çıkarsa göremezsin.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪣</div><p style="font-size:29px"><b>Depoyu doldur,</b> EC ve pH'ı ölç. Gerekirse <span class="hl">yedek depo</span> ya da şamandıralı vana ekle.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧺</div><p style="font-size:29px"><b>Hasat et:</b> olgun meyveyi ve çiçeğe kalkmak üzere olan yeşillikleri topla.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔍</div><p style="font-size:29px"><b>Hortum, dirsek, zamanlayıcı</b> ve zararlıları kontrol et.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📝</div><p style="font-size:29px"><b>Uğrayacak kişiye kısa not bırak:</b> su seviyesi nerede olmalı, ne eklenecek.</p></div></div>"""

t5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🫧</div><p style="font-size:29px"><b>Kratky'de depoyu ağzına kadar doldurma;</b> havaya alışan kökler suda boğulabilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💦</div><p style="font-size:29px"><b>Taşma tavası koy;</b> sızıntı hem bitkiye hem eve zarar verir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📱</div><p style="font-size:29px"><b>Akıllı priz ya da kamera</b> ile uzaktan pompanın çalıştığını görebilirsin.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌡️</div><p style="font-size:29px"><b>Sistemi sıcak yerden uzak tut;</b> sıcakta su tüketimi artar, depo çabuk biter.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🏠</div><p style="font-size:29px"><b>Dönünce önce</b> su seviyesine, sonra <span class="hl">EC, pH ve köklere</span> bak.</p></div></div>"""

t6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🔄</div><p style="font-size:33px">Değişiklikleri <b>önceden</b> yap.</p></div>
<div class="card"><div class="ic">🪣</div><p style="font-size:33px">Depo <b>dolu,</b> EC/pH <b>ölçülmüş.</b></p></div>
<div class="card"><div class="ic">🧺</div><p style="font-size:33px">Olgunları <b>hasat et.</b></p></div>
<div class="card"><div class="ic">🤝</div><p style="font-size:33px">Bir <span class="hl">yardımcı</span> ve kısa not.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Bitkilerin en uzun kaç gün yalnız kaldı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">Kabak çiçeğinin<br>erkeği ve dişisi<br>var! 🌼</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Kabak verecek olan, arkasında <span class="hl">minik bir kabak</span> taşıyan dişi çiçektir. Tozlaşmazsa sararıp düşer.</p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🌱</div><p style="font-size:40px"><b>Topraksız kabak nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([s1, s2, s3, s4, s5, s6], "gun34/kabak")
    render_post([t1, t2, t3, t4, t5, t6], "gun34/tatil")
    render_story(story, "gun34/hikaye")
