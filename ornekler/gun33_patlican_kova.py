import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ PATLICAN ----------
s1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ PATLICAN</span>
<h1 style="margin-top:50px">Topraksız<br>patlıcan olur<br>mu? 🍆</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Olur! Sıcak, ışık ve <span class="hl">sağlam destek</span><br>verirsen uzun süre ürün verir.</p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(600 0)">
  <path d="M150 0 L150 240" stroke="#5E9A3E" stroke-width="8"/>
  <path d="M150 70 C190 60 230 70 255 95" stroke="#5E9A3E" stroke-width="6" fill="none"/>
  <ellipse cx="85" cy="70" rx="55" ry="28" fill="#6BA34A" transform="rotate(-20 85 70)"/>
  <ellipse cx="225" cy="160" rx="55" ry="26" fill="#6BA34A" transform="rotate(15 225 160)"/>
  <path d="M255 95 C250 120 235 140 230 150" stroke="#5E9A3E" stroke-width="5" fill="none"/>
  <ellipse cx="225" cy="200" rx="34" ry="52" fill="#5B2A63"/>
  <ellipse cx="214" cy="186" rx="8" ry="22" fill="#8A5A93"/>
  <path d="M200 152 L225 140 L250 152 L238 162 L212 162 Z" fill="#4E8A3A"/>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Parlak kabuk, sağlam meyve →</text><text x="0" y="160" fill="#7A6A52" font-size="26">hasat zamanı geldi</text></g>
</svg></div>"""

s2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Ailesine adını<br>veren sebze</h2>
<p><i>Solanum melongena</i>; domates, biber ve patatesle aynı aileden: <b>patlıcangiller.</b></p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">☀️</div><p style="font-size:30px"><b>Sıcak ve ışık sever:</b> serin havada büyümesi yavaşlar, soğuğa hassastır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌳</div><p style="font-size:30px"><b>İri ve uzun ömürlü bir bitki:</b> <span class="hl">aylarca</span> meyve verebilir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌸</div><p style="font-size:30px"><b>Çiçeği kendi kendini tozlar;</b> erkek ve dişi kısım aynı çiçektedir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🔬</div><p style="font-size:30px"><b>Botanik olarak meyvedir;</b> tıpkı domates gibi.</p></div></div>"""

s3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Hangi sistem<br>uygun?</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="420" height="640" rx="26" fill="#FFF9EE"/>
 <rect x="472" y="10" width="420" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <text x="230" y="70" font-size="34" fill="#2F5D2D" text-anchor="middle">✅ UYGUN</text>
  <path d="M230 110 L230 330" stroke="#5E9A3E" stroke-width="7"/>
  <path d="M290 100 L290 330" stroke="#B59A6E" stroke-width="5"/>
  <ellipse cx="190" cy="170" rx="40" ry="18" fill="#6BA34A" transform="rotate(-20 190 170)"/>
  <ellipse cx="265" cy="230" rx="40" ry="18" fill="#6BA34A" transform="rotate(20 265 230)"/>
  <ellipse cx="200" cy="270" rx="20" ry="32" fill="#5B2A63"/>
  <path d="M150 330 L310 330 L295 440 L165 440 Z" fill="#5B6B57"/>
  <path d="M120 300 C150 300 200 300 225 318" stroke="#7FB0C9" stroke-width="4" fill="none"/>
  <text x="230" y="500" font-size="25" fill="#2F5D2D" text-anchor="middle">Kova + damla</text>
  <text x="230" y="535" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">perlit, cocopeat, kaya yünü</text>
  <text x="230" y="585" font-size="25" fill="#2F5D2D" text-anchor="middle">Büyük DWC kova</text>
  <text x="230" y="620" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">hava taşı şart</text>

  <text x="682" y="70" font-size="34" fill="#B5525E" text-anchor="middle">❌ ZOR</text>
  <rect x="540" y="300" width="280" height="40" rx="14" fill="#7FB0C9"/>
  <g fill="#5E9A3E"><circle cx="600" cy="280" r="22"/><circle cx="680" cy="280" r="22"/><circle cx="760" cy="280" r="22"/></g>
  <rect x="580" y="140" width="160" height="110" rx="14" fill="#C9B79A"/>
  <text x="660" y="205" font-size="26" fill="#FFF9EE" text-anchor="middle">küçük kap</text>
  <text x="682" y="500" font-size="25" fill="#2F5D2D" text-anchor="middle">NFT, Kratky, fitil</text>
  <text x="682" y="535" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">iri kök ve uzun ömür</text>
  <text x="682" y="570" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">bu sistemleri zorlar</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Patlıcan <tspan fill="#2F5D2D" font-weight="800">bol kök alanı</tspan> ve gövdesine</text>
  <text x="20" y="755">mutlaka bir destek (ip ya da kazık) ister.</text>
 </g>
</svg></div>"""

s4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Tohumdan<br>hasada</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌡️</div><p style="font-size:29px"><b>Çimlendir:</b> nemli küpte, <span class="hl">ılık</span> ortamda; soğukta çimlenme çok gecikir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪴</div><p style="font-size:29px"><b>Aktar:</b> fide güçlenip kökler küpten çıkınca kovaya yerleştir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪢</div><p style="font-size:29px"><b>Destekle:</b> gövdeyi ipe sar ya da kazığa bağla; seralarda çoğu zaman 2-3 ana dal bırakılır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🐝</div><p style="font-size:29px"><b>Çiçeği salla:</b> kapalı alanda hafif sarsmak tozlaşmaya yardım edebilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Hasat:</b> kabuk parlakken, sapından makasla kes; sapı dikenli olabilir.</p></div></div>"""

s5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">⏰</div><p style="font-size:29px"><b>Geç hasat:</b> kabuk donuklaşır, tohumlar sertleşip kararır. <span class="hl">Parlaklık</span> en iyi işarettir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🥀</div><p style="font-size:29px"><b>Çiçekler dökülüyorsa</b> az ışık, aşırı sıcak/soğuk ya da düzensiz beslenme sebep olabilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🕷️</div><p style="font-size:29px"><b>Kuru, sıcak havada</b> kırmızı örümcek; ayrıca beyaz sinek ve yaprak bitine bak.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪢</div><p style="font-size:29px"><b>Desteksiz bırakma:</b> meyve yükü dalları kırabilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧊</div><p style="font-size:29px"><b>Hasattan sonra</b> soğuğa hassastır; çok soğukta uzun bekletme kahverengileştirebilir.</p></div></div>"""

s6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">☀️</div><p style="font-size:33px"><b>Sıcak ve bol ışık.</b></p></div>
<div class="card"><div class="ic">🪣</div><p style="font-size:33px"><b>Geniş kök alanı:</b> kova + damla.</p></div>
<div class="card"><div class="ic">🪢</div><p style="font-size:33px"><b>Destek</b> ilk günden.</p></div>
<div class="card"><div class="ic">✨</div><p style="font-size:33px">Kabuk <span class="hl">parlakken</span> hasat.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">En sevdiğin patlıcan yemeği hangisi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: HOLLANDA KOVASI ----------
k1 = """<div class="pad" style="padding-top:150px">
<span class="tag">HOLLANDA KOVASI</span>
<h1 style="margin-top:50px;font-size:88px">Domates, biber,<br>patlıcan için<br>kova sistemi 🪣</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Her bitkiye ayrı kova,<br><span class="hl">ortak besin hattı.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(540 20)">
  <path d="M10 30 L360 30" stroke="#3C6E3A" stroke-width="6"/>
  <g fill="#5B6B57"><path d="M20 70 L120 70 L110 170 L30 170 Z"/><path d="M140 70 L240 70 L230 170 L150 170 Z"/><path d="M260 70 L360 70 L350 170 L270 170 Z"/></g>
  <g stroke="#3C6E3A" stroke-width="4"><path d="M70 30 L70 70"/><path d="M190 30 L190 70"/><path d="M310 30 L310 70"/></g>
  <path d="M10 200 L370 215" stroke="#7FB0C9" stroke-width="12" stroke-linecap="round"/>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Üstten damla, alttan dönüş →</text><text x="0" y="160" fill="#7A6A52" font-size="26">fazla çözelti depoya akar</text></g>
</svg></div>"""

k2 = """<div class="pad" style="padding-top:150px">
<span class="tag">NEDİR?</span>
<h2>Büyük bitkilerin<br>sistemi</h2>
<p>İngilizcede <b>Dutch bucket</b> ya da <b>Bato kovası</b> denir. Kovalar yan yana dizilir, hepsi aynı depodan beslenir.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">🪴</div><p style="font-size:30px"><b>Her kovada bir ya da iki bitki;</b> kökler geniş bir ortamda rahatça yayılır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">💧</div><p style="font-size:30px"><b>Damla ile beslenir,</b> fazla çözelti dönüş borusuyla depoya geri akar.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🍅</div><p style="font-size:30px"><b>Uzun yaşayan, iri bitkiler</b> için idealdir: domates, biber, <span class="hl">patlıcan,</span> salatalık.</p></div></div>"""

k3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Bir kovanın<br>içi</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <path d="M120 60 L460 60" stroke="#3C6E3A" stroke-width="8" stroke-linecap="round"/>
  <path d="M300 60 L300 150" stroke="#3C6E3A" stroke-width="5"/>
  <circle cx="300" cy="156" r="9" fill="#7FB0C9"/>
  <path d="M180 140 L420 140 L400 520 L200 520 Z" fill="#5B6B57"/>
  <path d="M196 170 L404 170 L390 440 L210 440 Z" fill="#E8DFCF"/>
  <g fill="#FFFFFF" opacity="0.9"><circle cx="240" cy="200" r="7"/><circle cx="300" cy="230" r="6"/><circle cx="350" cy="210" r="7"/><circle cx="270" cy="290" r="6"/><circle cx="340" cy="320" r="7"/><circle cx="250" cy="380" r="6"/><circle cx="320" cy="400" r="7"/><circle cx="370" cy="360" r="6"/></g>
  <g stroke="#D8C9A8" stroke-width="3" fill="none"><path d="M300 170 L280 300 L260 420"/><path d="M300 170 L320 300 L345 425"/><path d="M300 170 L300 430"/></g>
  <path d="M212 470 L388 470 L386 515 L214 515 Z" fill="#7FB0C9"/>
  <path d="M360 485 L360 450 L470 450" stroke="#B59A6E" stroke-width="10" fill="none" stroke-linecap="round"/>
  <path d="M470 450 L470 560" stroke="#B59A6E" stroke-width="10" stroke-linecap="round"/>
  <path d="M420 575 L860 600" stroke="#7FB0C9" stroke-width="18" stroke-linecap="round"/>
  <path d="M800 560 L850 598 L800 625" stroke="#3C6E3A" stroke-width="5" fill="none"/>
  <text x="540" y="70" font-size="26" fill="#2F5D2D">① Damla hattı</text>
  <text x="540" y="102" font-size="21" fill="#7A6A52" font-weight="600">pompa + zamanlayıcı</text>
  <text x="540" y="230" font-size="26" fill="#2F5D2D">② Gözenekli ortam</text>
  <text x="540" y="262" font-size="21" fill="#7A6A52" font-weight="600">perlit, hidroton, cocopeat</text>
  <text x="540" y="380" font-size="26" fill="#2F5D2D">③ Drenaj dirseği</text>
  <text x="540" y="412" font-size="21" fill="#7A6A52" font-weight="600">dipte biraz çözelti tutar</text>
  <text x="540" y="520" font-size="26" fill="#2F5D2D">④ Dönüş borusu</text>
  <text x="540" y="552" font-size="21" fill="#7A6A52" font-weight="600">eğimli, depoya akar</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Dipteki az miktar çözelti, pompa durunca</text>
  <text x="20" y="755">köklere <tspan fill="#2F5D2D" font-weight="800">kısa bir güvenlik payı</tspan> bırakır.</text>
 </g>
</svg></div>"""

k4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Kurulum</h2>
<div class="card" style="padding:20px 32px"><div class="ic">⬛</div><p style="font-size:29px"><b>Koyu, ışık geçirmeyen kova</b> seç; ışık alan çözeltide yosun büyür.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🚿</div><p style="font-size:29px"><b>Ortamı yıka:</b> perlit ve hidrotonun tozu boruları tıkar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📐</div><p style="font-size:29px"><b>Dönüş borusuna eğim ver;</b> çözelti kendiliğinden depoya aksın.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">⏲️</div><p style="font-size:29px"><b>Pompayı zamanlayıcıya bağla:</b> sık ama kısa sulama; sıklığı bitki boyu ve havaya göre ayarla.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📊</div><p style="font-size:29px"><b>Depoda EC ve pH'ı</b> düzenli ölç, <span class="hl">eksileni tamamla.</span></p></div></div>"""

k5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌿</div><p style="font-size:29px"><b>Kökler drenaj dirseğini tıkayabilir;</b> taşma olmasın diye ara ara kontrol et.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🦠</div><p style="font-size:29px"><b>Kovalar ayrı ama su ortak:</b> kök hastalığı tüm kovalara yayılabilir. Hasta bitkiyi hemen çıkar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌊</div><p style="font-size:29px"><b>Dönüş borusu dar kalırsa</b> taşar; damlatıcı sayısını artırırken bunu düşün.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔌</div><p style="font-size:29px"><b>Kaçak akım rölesi kullan,</b> priz ve fişi suyun üstünde tut.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">♻️</div><p style="font-size:29px"><b>Sezon sonunda</b> perlit ve hidroton yıkanıp <span class="hl">yeniden kullanılabilir.</span></p></div></div>"""

k6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🪣</div><p style="font-size:33px">Her bitkiye <b>ayrı kova.</b></p></div>
<div class="card"><div class="ic">💧</div><p style="font-size:33px">Üstten <b>damla,</b> alttan <b>dönüş.</b></p></div>
<div class="card"><div class="ic">📐</div><p style="font-size:33px">Boruya <b>eğim,</b> dirseğe <b>kontrol.</b></p></div>
<div class="card"><div class="ic">🍆</div><p style="font-size:33px">İri bitkiler için <span class="hl">ideal.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Kovada ilk ne yetiştirirdin?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">Domatesin ailesinin<br>adı ne? 🍆</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Domates, biber ve patates aynı ailedendir; Türkçede bu ailenin adı <span class="hl">patlıcangiller.</span></p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🌱</div><p style="font-size:40px"><b>Patlıcan topraksız nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([s1, s2, s3, s4, s5, s6], "gun33/patlican")
    render_post([k1, k2, k3, k4, k5, k6], "gun33/kova")
    render_story(story, "gun33/hikaye")
