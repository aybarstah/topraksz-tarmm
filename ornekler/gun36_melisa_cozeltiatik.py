import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ MELİSA ----------
m1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ MELİSA</span>
<h1 style="margin-top:50px">Limon kokan<br>ama limon<br>olmayan ot 🍋</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Melisa (oğul otu) topraksızda<br><span class="hl">kolayca yetişir.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(600 0)">
  <path d="M150 245 L150 40" stroke="#4E7D2E" stroke-width="8"/>
  <path d="M150 190 C110 175 80 190 70 215 C100 225 135 215 150 190 Z" fill="#7DB04F"/>
  <path d="M150 190 C190 175 220 190 230 215 C200 225 165 215 150 190 Z" fill="#7DB04F"/>
  <path d="M150 120 C115 105 90 118 80 140 C108 150 138 142 150 120 Z" fill="#6BA34A"/>
  <path d="M150 120 C185 105 210 118 220 140 C192 150 162 142 150 120 Z" fill="#6BA34A"/>
  <path d="M150 55 C128 45 112 52 105 68 C125 76 142 70 150 55 Z" fill="#5E9A3E"/>
  <path d="M150 55 C172 45 188 52 195 68 C175 76 158 70 150 55 Z" fill="#5E9A3E"/>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Yaprağı ov, limon gibi koksun →</text><text x="0" y="160" fill="#7A6A52" font-size="26">çay, limonata, salata</text></g>
</svg></div>"""

m2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Nanenin<br>limonlu akrabası</h2>
<p>Melisa (<i>Melissa officinalis</i>) nane ve fesleğen gibi <b>ballıbabagiller</b> ailesindendir.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">🟩</div><p style="font-size:30px"><b>Kare (dört köşeli) gövde</b> ve karşılıklı yapraklar bu ailenin işaretidir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🔁</div><p style="font-size:30px"><b>Çok yıllıktır;</b> dibinden kestikçe yeniden sürer, öbek oluşturur.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🐝</div><p style="font-size:30px"><b>Küçük beyazımsı çiçeklerini</b> arılar çok sever; Türkçe adı <span class="hl">oğul otu.</span></p></div>
<div class="card" style="padding:22px 32px"><div class="ic">⛅</div><p style="font-size:30px"><b>Yarı gölgeye dayanır;</b> ama bol ışıkta daha gür ve kokulu olur.</p></div></div>"""

m3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Nane mi,<br>melisa mı?</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="420" height="640" rx="26" fill="#FFF9EE"/>
 <rect x="472" y="10" width="420" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
  <text x="230" y="70" font-size="34" fill="#2F5D2D" text-anchor="middle">NANE</text>
  <path d="M230 120 C175 160 165 260 230 360 C295 260 285 160 230 120 Z" fill="#5E9A3E"/>
  <path d="M230 130 L230 355" stroke="#3C6E3A" stroke-width="4"/>
  <path d="M230 190 L200 170 M230 230 L195 205 M230 270 L200 250 M230 190 L260 170 M230 230 L265 205 M230 270 L260 250" stroke="#3C6E3A" stroke-width="3"/>
  <text x="230" y="440" font-size="25" fill="#2F5D2D" text-anchor="middle">Daha sivri, uzun yaprak</text>
  <text x="230" y="485" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">serinletici nane kokusu</text>
  <text x="230" y="525" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">kökten sürgünle</text>
  <text x="230" y="565" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">hızla yayılır</text>

  <text x="682" y="70" font-size="34" fill="#2F5D2D" text-anchor="middle">MELİSA</text>
  <path d="M682 140 C600 150 590 300 682 350 C774 300 764 150 682 140 Z" fill="#8DBE5A"/>
  <path d="M682 148 L682 345" stroke="#4E7D2E" stroke-width="4"/>
  <path d="M682 200 L645 180 M682 250 L640 225 M682 300 L650 280 M682 200 L719 180 M682 250 L724 225 M682 300 L714 280" stroke="#4E7D2E" stroke-width="3"/>
  <text x="682" y="440" font-size="25" fill="#2F5D2D" text-anchor="middle">Geniş, yuvarlakça yaprak</text>
  <text x="682" y="485" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">ovunca limon kokusu</text>
  <text x="682" y="525" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">öbek halinde büyür,</text>
  <text x="682" y="565" font-size="21" fill="#7A6A52" text-anchor="middle" font-weight="600">nane kadar yayılmaz</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Emin değilsen <tspan fill="#2F5D2D" font-weight="800">bir yaprağı parmakların</tspan></text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">arasında ov,</tspan> koku hemen söyler.</text>
 </g>
</svg></div>"""

m4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Çelikten<br>hasada</h2>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>En kolayı çelik:</b> 10 cm'lik taze bir dal kes, alt yapraklarını temizle, <span class="hl">suya koy.</span></p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌱</div><p style="font-size:29px"><b>Tohumdan da olur:</b> çok küçük tohumu gömmeden küpün üstüne serp; yavaş çimlenir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🫧</div><p style="font-size:29px"><b>Sistem:</b> Kratky, hava taşlı DWC, NFT ya da damla + perlit/cocopeat.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌿</div><p style="font-size:29px"><b>Yaprak çiftinin üstünden kes;</b> bitki oradan dallanıp gürleşir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌼</div><p style="font-size:29px"><b>Çiçeklenmeden önce</b> topla; koku ve tat o dönemde en güçlüdür.</p></div></div>"""

m5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🌡️</div><p style="font-size:29px"><b>Ilık, durgun su</b> kök çürümesini davet eder; DWC'de hava taşını kapatma.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔪</div><p style="font-size:29px"><b>Hepsini birden kesme;</b> bir seferde bitkinin <span class="hl">üçte birinden</span> fazlasını alma.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌫️</div><p style="font-size:29px"><b>Sık ve havasız ortamda</b> yapraklarda külleme ve mantar lekesi çıkabilir; fan kullan.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🥀</div><p style="font-size:29px"><b>Çiçeğe kalkınca</b> yapraklar sertleşir, koku azalır. Çiçek saplarını erken kes.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">💡</div><p style="font-size:29px"><b>Az ışıkta</b> boğum araları uzar, bitki cılız ve kokusuz kalır.</p></div></div>"""

m6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">✂️</div><p style="font-size:33px"><b>Bir dal suda</b> kök salar.</p></div>
<div class="card"><div class="ic">🫧</div><p style="font-size:33px"><b>Serin, havalı</b> kök bölgesi.</p></div>
<div class="card"><div class="ic">🌿</div><p style="font-size:33px">Yaprak çiftinin <b>üstünden kes.</b></p></div>
<div class="card"><div class="ic">🍋</div><p style="font-size:33px"><span class="hl">Çiçeklenmeden</span> topla.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Melisa çayı mı, limonata mı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: KULLANILMIŞ ÇÖZELTİ ----------
a1 = """<div class="pad" style="padding-top:150px">
<span class="tag">ESKİ ÇÖZELTİ</span>
<h1 style="margin-top:50px;font-size:88px">Eski çözeltiyi<br>nereye<br>dökmeli? 🪣</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">O su çöp değil:<br><span class="hl">seyreltik bir gübre.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(580 10)">
  <path d="M20 40 L160 40 L145 220 L35 220 Z" fill="#5B6B57"/>
  <rect x="10" y="30" width="160" height="18" rx="9" fill="#3C6E3A"/>
  <path d="M40 75 L140 75 L130 205 L50 205 Z" fill="#9CC3D9" opacity="0.7"/>
  <path d="M190 120 C215 120 230 140 240 170" stroke="#9CC3D9" stroke-width="12" stroke-linecap="round" fill="none"/>
  <path d="M260 230 L260 190 M260 190 C240 175 235 160 245 150 C258 160 262 175 260 190 C262 175 275 160 290 158 C292 172 280 186 260 190" stroke="#4E7D2E" stroke-width="5" fill="#7DB04F"/>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Doğru yere dök →</text><text x="0" y="160" fill="#7A6A52" font-size="26">bahçen kazansın, doğa zarar görmesin</text></g>
</svg></div>"""

a2 = """<div class="pad" style="padding-top:150px">
<span class="tag">NEDEN?</span>
<h2>İçinde hâlâ<br>besin var</h2>
<div class="card" style="padding:22px 32px"><div class="ic">⚖️</div><p style="font-size:30px"><b>Bitki her besini aynı hızda almaz;</b> zamanla oran bozulur. Bu yüzden çözeltiyi değiştiririz.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🧪</div><p style="font-size:30px"><b>Ama içinde azot, fosfor, potasyum</b> gibi besinler kalır. Yani seyreltik bir gübredir.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌊</div><p style="font-size:30px"><b>Dereye, göle karışırsa</b> bu besinler yosun patlamasına yol açabilir (<span class="hl">ötrofikasyon</span>).</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🌳</div><p style="font-size:30px"><b>Toprakta ise</b> çiçeklerin, çimin, ağaçların işine yarar.</p></div></div>"""

a3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Dökmeden önce<br>tek soru</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <g font-family="Poppins" font-weight="700">
  <rect x="156" y="10" width="600" height="110" rx="26" fill="#3C6E3A"/>
  <text x="456" y="58" font-size="30" fill="#F4EBDD" text-anchor="middle">Bitkiler ve kökler</text>
  <text x="456" y="98" font-size="30" fill="#F4EBDD" text-anchor="middle">sağlıklı mıydı?</text>
  <path d="M300 120 L200 190" stroke="#B59A6E" stroke-width="6"/>
  <path d="M612 120 L712 190" stroke="#B59A6E" stroke-width="6"/>
  <rect x="20" y="200" width="420" height="440" rx="26" fill="#FFF9EE"/>
  <rect x="472" y="200" width="420" height="440" rx="26" fill="#FFF9EE"/>
  <text x="230" y="260" font-size="34" fill="#2F5D2D" text-anchor="middle">EVET ✅</text>
  <text x="230" y="320" font-size="24" fill="#2F5D2D" text-anchor="middle">EC yüksekse</text>
  <text x="230" y="355" font-size="24" fill="#2F5D2D" text-anchor="middle">temiz suyla seyrelt</text>
  <text x="230" y="420" font-size="22" fill="#7A6A52" text-anchor="middle" font-weight="600">saksı çiçeklerine,</text>
  <text x="230" y="455" font-size="22" fill="#7A6A52" text-anchor="middle" font-weight="600">bahçeye, çime,</text>
  <text x="230" y="490" font-size="22" fill="#7A6A52" text-anchor="middle" font-weight="600">ağaç diplerine</text>
  <text x="230" y="555" font-size="22" fill="#7A6A52" text-anchor="middle" font-weight="600">her seferinde</text>
  <text x="230" y="590" font-size="22" fill="#7A6A52" text-anchor="middle" font-weight="600">farklı yere dağıt</text>
  <text x="682" y="260" font-size="34" fill="#A4532E" text-anchor="middle">HAYIR ⚠️</text>
  <text x="682" y="320" font-size="24" fill="#2F5D2D" text-anchor="middle">kök çürümesi,</text>
  <text x="682" y="355" font-size="24" fill="#2F5D2D" text-anchor="middle">hastalık vardı</text>
  <text x="682" y="420" font-size="22" fill="#7A6A52" text-anchor="middle" font-weight="600">başka bitkiye verme;</text>
  <text x="682" y="455" font-size="22" fill="#7A6A52" text-anchor="middle" font-weight="600">mikrop suyla taşınır</text>
  <text x="682" y="520" font-size="22" fill="#7A6A52" text-anchor="middle" font-weight="600">lavaboya dök,</text>
  <text x="682" y="555" font-size="22" fill="#7A6A52" text-anchor="middle" font-weight="600">sonra sistemi</text>
  <text x="682" y="590" font-size="22" fill="#7A6A52" text-anchor="middle" font-weight="600">temizle</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Asla <tspan fill="#2F5D2D" font-weight="800">yağmur ızgarasına, dereye</tspan></text>
  <text x="20" y="755">ya da <tspan fill="#2F5D2D" font-weight="800">göle</tspan> dökme.</text>
 </g>
</svg></div>"""

a4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bahçede<br>kullanmak</h2>
<div class="card" style="padding:20px 32px"><div class="ic">⚡</div><p style="font-size:29px"><b>EC'yi ölç:</b> yüksekse temiz suyla seyrelt. Tuz fazlası köke zarar verir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧪</div><p style="font-size:29px"><b>pH'a bak:</b> çok asidik ya da bazikse önce dengele.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪴</div><p style="font-size:29px"><b>Normal sulama yerine</b> ara ara ver; her sulamada gübre gerekmez.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔄</div><p style="font-size:29px"><b>Aynı noktaya</b> sürekli dökme; toprakta <span class="hl">tuz birikir.</span></p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🧹</div><p style="font-size:29px"><b>Dipteki tortu ve yosun</b> çözeltiyle birlikte toprağa gitmesin; ayır.</p></div></div>"""

a5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🧴</div><p style="font-size:29px"><b>Çamaşır suyu ya da dezenfektanla</b> temizlik suyunu bitkiye dökme.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🐟</div><p style="font-size:29px"><b>Akvaryuma, balık havuzuna</b> dökme; besinler yosunu patlatır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌵</div><p style="font-size:29px"><b>Kaktüs, sukulent</b> gibi az gübre isteyenlere sık verme.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🥬</div><p style="font-size:29px"><b>Hasada yakın sebzenin yaprağına</b> değil, toprağına ver.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">♻️</div><p style="font-size:29px"><b>Daha az atık için</b> erken tam değişim yapma; <span class="hl">EC'ye göre tamamla.</span></p></div></div>"""

a6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🧪</div><p style="font-size:33px">Eski çözelti <b>seyreltik gübredir.</b></p></div>
<div class="card"><div class="ic">💧</div><p style="font-size:33px"><b>Seyrelt,</b> toprağa dağıt.</p></div>
<div class="card"><div class="ic">⚠️</div><p style="font-size:33px"><b>Hasta sistemin</b> suyu başka bitkiye değil.</p></div>
<div class="card"><div class="ic">🌊</div><p style="font-size:33px"><span class="hl">Dereye, göle</span> asla.</p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sen eski çözeltiyi ne yapıyorsun?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">"Melisa"<br>bal arısı<br>demek! 🐝</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Adı Yunanca'da <span class="hl">bal arısı</span> anlamına gelir. Arılar çiçeğini o kadar sever ki Türkçe adı da <b>oğul otu.</b></p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🌿</div><p style="font-size:40px"><b>Topraksız melisa nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([m1, m2, m3, m4, m5, m6], "gun36/melisa")
    render_post([a1, a2, a3, a4, a5, a6], "gun36/cozelti")
    render_story(story, "gun36/hikaye")
