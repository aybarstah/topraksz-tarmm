import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ BROKOLİ ----------
b1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ BROKOLİ</span>
<h1 style="margin-top:50px">Aslında<br>bir buket<br>çiçek 🥦</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Yediğimiz baş,<br><span class="hl">henüz açmamış tomurcuklar.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(600 0)">
  <path d="M120 245 L120 130" stroke="#7DB04F" stroke-width="34" stroke-linecap="round"/>
  <path d="M120 160 L70 120 M120 160 L170 120" stroke="#7DB04F" stroke-width="18" stroke-linecap="round"/>
  <circle cx="60" cy="95" r="45" fill="#3F7A33"/><circle cx="120" cy="70" r="55" fill="#4E8A3C"/>
  <circle cx="180" cy="95" r="45" fill="#3F7A33"/><circle cx="95" cy="40" r="35" fill="#5E9A3E"/>
  <circle cx="150" cy="40" r="35" fill="#5E9A3E"/>
  <g fill="#2F5D2D" opacity="0.5"><circle cx="50" cy="90" r="6"/><circle cx="75" cy="110" r="6"/><circle cx="110" cy="60" r="6"/><circle cx="135" cy="85" r="6"/><circle cx="170" cy="100" r="6"/><circle cx="190" cy="80" r="6"/><circle cx="100" cy="30" r="6"/><circle cx="155" cy="35" r="6"/></g>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Sarı çiçek açmadan topla →</text><text x="0" y="160" fill="#7A6A52" font-size="26">sıkı, koyu yeşil baş</text></g>
</svg></div>"""

b2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Lahananın<br>kardeşi</h2>
<p>Brokoli (<i>Brassica oleracea</i>) <b>turpgiller</b> ailesindendir.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">🥬</div><p style="font-size:30px"><b>Lahana, karnabahar, karalahana</b> ve brüksel lahanası ile <span class="hl">aynı türdür.</span></p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌼</div><p style="font-size:30px"><b>Baş,</b> açmamış çiçek tomurcuklarından oluşur; bekletilirse sarı çiçek açar.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">⛅</div><p style="font-size:30px"><b>Serin mevsim bitkisidir;</b> sıcakta baş gevşer, tomurcuklar erken açar.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">📏</div><p style="font-size:30px"><b>İri bir bitkidir;</b> geniş yer, bol ışık ve büyük bir kök bölgesi ister.</p></div></div>"""

b3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Ana baştan<br>yan başlara</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g transform="translate(110 40)">
  <path d="M150 560 L150 150" stroke="#7DB04F" stroke-width="30" stroke-linecap="round"/>
  <path d="M150 400 C110 380 70 380 30 330 M150 330 C200 310 240 300 270 250" stroke="#4E7D2E" stroke-width="12" stroke-linecap="round" fill="none"/>
  <circle cx="30" cy="315" r="34" fill="#5E9A3E"/><circle cx="270" cy="235" r="34" fill="#5E9A3E"/>
  <path d="M150 470 C90 470 30 520 0 560 C60 540 110 520 150 500 Z" fill="#8FBF63"/>
  <path d="M150 440 C220 430 280 470 310 520 C250 505 200 490 150 470 Z" fill="#8FBF63"/>
  <path d="M110 150 L190 150" stroke="#C0392B" stroke-width="5" stroke-dasharray="12 8"/>
  <circle cx="150" cy="100" r="62" fill="#4E8A3C" opacity="0.35"/>
 </g>
 <g font-family="Poppins" font-weight="700" font-size="26" fill="#2F5D2D">
  <path d="M330 140 L520 110" stroke="#B59A6E" stroke-width="4"/>
  <text x="530" y="100">1. Ana başı kes</text><text x="530" y="135" font-size="22" fill="#7A6A52" font-weight="600">altından birkaç cm sapla</text>
  <path d="M390 275 L520 290" stroke="#B59A6E" stroke-width="4"/>
  <text x="530" y="280">2. Yan sürgünler</text><text x="530" y="315">büyür</text><text x="530" y="350" font-size="22" fill="#7A6A52" font-weight="600">yaprak koltuklarından</text>
  <path d="M170 355 L520 455" stroke="#B59A6E" stroke-width="4"/>
  <text x="530" y="450">3. Küçük başları</text><text x="530" y="485">da topla</text><text x="530" y="520" font-size="22" fill="#7A6A52" font-weight="600">çoğu çeşitte haftalarca</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Bitkiyi <tspan fill="#2F5D2D" font-weight="800">sökme;</tspan> ana baştan sonra da</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">ürün vermeye devam edebilir.</tspan></text>
 </g>
</svg></div>"""

b4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Tohumdan<br>hasada</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌱</div><p style="font-size:29px"><b>Küpe 1-2 tohum</b> koy; serin-ılık ortamda çoğu zaman <span class="hl">birkaç günde</span> çimlenir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔀</div><p style="font-size:29px"><b>Kök küpten çıkınca</b> aktar; fidenin küpte uzun bekleyip sıkışmasına izin verme.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪣</div><p style="font-size:29px"><b>Hava taşlı DWC kova</b>, Hollanda kovası ya da damla + cocopeat/perlit uygundur.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">☀️</div><p style="font-size:29px"><b>Bol ışık ver;</b> az ışıkta bitki uzar, baş küçük kalır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Baş sıkı ve koyu yeşilken</b> makasla kes. Süre çeşide göre değişir; paketteki gün sayısına bak.</p></div></div>"""

b5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌼</div><p style="font-size:29px"><b>Sarı çiçek göründüyse</b> geç kaldın; hemen topla, baş dağılır ve sertleşir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔘</div><p style="font-size:29px"><b>Fide stres yaşarsa</b> (soğuk, kök sıkışması) erkenden <span class="hl">minik bir baş</span> yapabilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🕳️</div><p style="font-size:29px"><b>Gövdenin içi boşsa</b> çok hızlı büyüme ya da bor eksikliği olabilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🐛</div><p style="font-size:29px"><b>Lahana kelebeği tırtılı</b> ve yaprak biti sever; yaprak altlarına bak, böcek tülü kullan.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🍃</div><p style="font-size:29px"><b>Yaprakları da yenir;</b> lahana yaprağı gibi pişirilebilir.</p></div></div>"""

b6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">⛅</div><p style="font-size:33px"><b>Serin</b> ve aydınlık ortam.</p></div>
<div class="card"><div class="ic">🪣</div><p style="font-size:33px"><b>Büyük</b> kök bölgesi.</p></div>
<div class="card"><div class="ic">🥦</div><p style="font-size:33px"><b>Sıkı ve yeşilken</b> hasat.</p></div>
<div class="card"><div class="ic">🔁</div><p style="font-size:33px">Ana baştan sonra <span class="hl">yan başlar.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Brokoliyi sapıyla mı yersin,<br>sadece başını mı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: KARBONDİOKSİT (CO₂) ----------
c1 = """<div class="pad" style="padding-top:150px">
<span class="tag">KARBONDİOKSİT</span>
<h1 style="margin-top:50px;font-size:88px">Bitkin<br>havada ne<br>arıyor? 🫧</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Işık ve suyun yanında<br><span class="hl">CO₂ de bir besin kaynağı.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(600 10)">
  <path d="M120 235 L120 120" stroke="#4E7D2E" stroke-width="8"/>
  <path d="M120 150 C70 140 40 110 40 70 C90 75 115 105 120 150 Z" fill="#7DB04F"/>
  <path d="M120 125 C170 115 200 85 200 45 C150 50 125 80 120 125 Z" fill="#6BA34A"/>
  <g font-family="Poppins" font-size="22" font-weight="800" fill="#7A6A52">
   <circle cx="250" cy="70" r="30" fill="#E3D3B8"/><text x="250" y="78" text-anchor="middle">CO₂</text>
   <circle cx="20" cy="30" r="30" fill="#E3D3B8"/><text x="20" y="38" text-anchor="middle">CO₂</text>
  </g>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Yaprak havadan karbon alır →</text><text x="0" y="160" fill="#7A6A52" font-size="26">gövde, yaprak, meyveye dönüşür</text></g>
</svg></div>"""

c2 = """<div class="pad" style="padding-top:150px">
<span class="tag">NEDEN?</span>
<h2>Fotosentezin<br>hammaddesi</h2>
<div class="card" style="padding:22px 32px"><div class="ic">☀️</div><p style="font-size:30px"><b>Bitki ışık enerjisiyle</b> havadaki CO₂ ve sudan şeker yapar.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌍</div><p style="font-size:30px"><b>Dış havada CO₂</b> yaklaşık <span class="hl">420 ppm</span> (milyonda 420 pay).</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🏠</div><p style="font-size:30px"><b>Kapalı sera ya da çadırda</b> güneşli günlerde bitkiler CO₂'yi tüketip dış havanın altına düşürebilir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌙</div><p style="font-size:30px"><b>Gece fotosentez yoktur;</b> bitki solunumla CO₂ verir.</p></div></div>"""

c3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">En kısa tahta<br>kazanır</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <g fill="#B5895A" stroke="#7A5A3A" stroke-width="3">
   <rect x="100" y="90" width="80" height="520" rx="6"/>
   <rect x="190" y="130" width="80" height="480" rx="6"/>
   <rect x="280" y="300" width="80" height="310" rx="6" fill="#D9A066"/>
   <rect x="370" y="110" width="80" height="500" rx="6"/>
   <rect x="460" y="150" width="80" height="460" rx="6"/>
  </g>
  <rect x="100" y="302" width="440" height="308" rx="6" fill="#5DA0C8" opacity="0.6"/>
  <g font-size="22" fill="#2E3B2A" text-anchor="middle">
   <text x="140" y="80">CO₂</text><text x="230" y="120">Su</text><text x="320" y="290">IŞIK</text>
   <text x="410" y="100">Besin</text><text x="500" y="140">Isı</text>
  </g>
  <path d="M540 302 L600 302" stroke="#C0392B" stroke-width="4" stroke-dasharray="10 8"/>
  <text x="610" y="285" font-size="26" fill="#2F5D2D">Su seviyesi</text>
  <text x="610" y="320" font-size="26" fill="#2F5D2D">en kısa tahtada</text>
  <text x="610" y="355" font-size="22" fill="#7A6A52" font-weight="600">gerisi taşar, gitmez</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Işık yetersizse <tspan fill="#2F5D2D" font-weight="800">CO₂ eklemek</tspan></text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">büyümeyi pek artırmaz.</tspan></text>
 </g>
</svg></div>"""

c4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Önce taze hava,<br>sonra ek CO₂</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌀</div><p style="font-size:29px"><b>Evde ve çadırda</b> egzoz fanıyla taze hava çoğu zaman yeterlidir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📟</div><p style="font-size:29px"><b>Ölçmek istersen</b> NDIR sensörlü CO₂ ölçer kullan; ucuz "eCO₂" sensörleri yalnızca tahmin eder.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🏭</div><p style="font-size:29px"><b>Ticari seralar</b> ek CO₂ verir; hedef çoğu zaman <span class="hl">800-1000 ppm</span> civarıdır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">⏰</div><p style="font-size:29px"><b>Sadece ışık açıkken</b> ve havalandırma kapalıyken anlamlıdır; yoksa dışarı kaçar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💡</div><p style="font-size:29px"><b>Önce ışığı, sıcaklığı</b> ve beslemeyi düzelt; CO₂ en son gelir.</p></div></div>"""

c5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">⚠️</div><p style="font-size:29px"><b>Yüksek CO₂ insan için tehlikelidir;</b> baş ağrısı ve sersemlik yapar. Yaşam alanında tüple deneme.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔥</div><p style="font-size:29px"><b>Yanmalı ısıtıcı ya da jeneratör</b> karbonmonoksit de üretebilir; <span class="hl">CO dedektörü</span> şart.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">⬇️</div><p style="font-size:29px"><b>CO₂ havadan ağırdır;</b> kapalı alanda aşağıda birikebilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🍞</div><p style="font-size:29px"><b>Maya + şeker şişesi</b> az ve kontrolsüz CO₂ verir; fark beklemek zor.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌙</div><p style="font-size:29px"><b>Gece CO₂ vermek</b> boşa gider; bitki o saatte kullanmaz.</p></div></div>"""

c6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🫧</div><p style="font-size:33px"><b>CO₂</b> fotosentezin hammaddesi.</p></div>
<div class="card"><div class="ic">🌀</div><p style="font-size:33px">Evde <b>taze hava</b> çoğu zaman yeter.</p></div>
<div class="card"><div class="ic">💡</div><p style="font-size:33px">Işık azsa <b>ek CO₂ işe yaramaz.</b></p></div>
<div class="card"><div class="ic">⚠️</div><p style="font-size:33px"><span class="hl">Güvenlik</span> önce gelir.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Çadırında egzoz fanı var mı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">Brokoli<br>aslında bir<br>çiçek buketi 🥦</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Yediğimiz baş, <span class="hl">açmamış çiçek tomurcukları.</span> Lahana ve karnabaharla da <b>aynı türdür.</b></p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🌿</div><p style="font-size:40px"><b>Topraksız brokoli nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([b1, b2, b3, b4, b5, b6], "gun38/brokoli")
    render_post([c1, c2, c3, c4, c5, c6], "gun38/co2")
    render_story(story, "gun38/hikaye")
