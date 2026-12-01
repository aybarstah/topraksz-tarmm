import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

# ---------- GÖNDERİ 1: TOPRAKSIZ BEZELYE ----------
b1 = """<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ BEZELYE</span>
<h1 style="margin-top:50px">Bezelye<br>suda da<br>bakla verir mi? 🫛</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Verir; ama <span class="hl">serinlik, destek ve</span><br><span class="hl">zamanında hasat</span> ister.</p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(600 0)">
  <path d="M40 0 L40 240 M150 0 L150 240 M260 0 L260 240 M20 60 L280 60 M20 140 L280 140" stroke="#C9B48E" stroke-width="5"/>
  <path d="M150 240 C140 200 165 170 150 130 C135 95 160 60 150 20" stroke="#5E9A3E" stroke-width="9" fill="none" stroke-linecap="round"/>
  <path d="M152 70 C175 60 180 45 170 35" stroke="#7FB04F" stroke-width="4" fill="none"/>
  <ellipse cx="115" cy="150" rx="30" ry="16" fill="#7FB04F" transform="rotate(-25 115 150)"/>
  <ellipse cx="188" cy="110" rx="30" ry="16" fill="#7FB04F" transform="rotate(25 188 110)"/>
  <path d="M160 175 C200 165 235 180 245 205 C215 215 180 205 160 175 Z" fill="#6FA84B"/>
  <g fill="#A7C77A"><circle cx="190" cy="186" r="8"/><circle cx="208" cy="191" r="8"/><circle cx="226" cy="197" r="8"/></g>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Sülükleriyle tırmanır →</text><text x="0" y="160" fill="#7A6A52" font-size="26">file ya da ip şart</text></g>
</svg></div>"""

b2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Serin seven<br>bir baklagil</h2>
<p><i>Pisum sativum</i>, baklagiller ailesindendir. Yaprak uçlarındaki <b>sülüklerle</b> (ince tellerle) tutunarak tırmanır.</p>
<div class="card" style="margin-top:30px;padding:22px 32px"><div class="ic">❄️</div><p style="font-size:30px"><b>Serin mevsim bitkisidir;</b> sıcakta çiçek ve bakla tutumu azalır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">📏</div><p style="font-size:30px"><b>Bodur çeşitler</b> kısa kalır; <b>sırık çeşitler</b> boylanır, daha çok destek ister.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🫛</div><p style="font-size:30px"><b>Şeker bezelyesinde</b> bakla <span class="hl">kabuğuyla birlikte</span> yenir.</p></div></div>"""

b3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Kovada bezelye<br>düzeni</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g font-family="Poppins" font-weight="700">
 <!-- file -->
 <g stroke="#C9B48E" stroke-width="4">
  <path d="M180 60 L180 400 M260 60 L260 400 M340 60 L340 400 M420 60 L420 400"/>
  <path d="M160 100 L440 100 M160 180 L440 180 M160 260 L440 260 M160 340 L440 340"/>
 </g>
 <!-- bitki -->
 <path d="M300 440 C285 380 320 330 300 270 C280 210 320 160 300 90" stroke="#5E9A3E" stroke-width="10" fill="none" stroke-linecap="round"/>
 <path d="M302 180 C330 170 340 150 335 135" stroke="#7FB04F" stroke-width="4" fill="none"/>
 <path d="M300 300 C270 290 262 270 268 255" stroke="#7FB04F" stroke-width="4" fill="none"/>
 <ellipse cx="260" cy="330" rx="30" ry="15" fill="#7FB04F" transform="rotate(-20 260 330)"/>
 <ellipse cx="345" cy="230" rx="30" ry="15" fill="#7FB04F" transform="rotate(20 345 230)"/>
 <path d="M310 380 C345 372 375 385 385 405 C355 412 325 402 310 380 Z" fill="#6FA84B"/>
 <!-- kova -->
 <path d="M190 440 L410 440 L390 600 L210 600 Z" fill="#5B6B57"/>
 <rect x="180" y="430" width="240" height="22" rx="8" fill="#2E3B2A"/>
 <path d="M220 470 L380 470" stroke="#7FB0C9" stroke-width="6"/>
 <circle cx="300" cy="575" r="10" fill="#F4EBDD"/><circle cx="285" cy="545" r="6" fill="#F4EBDD"/><circle cx="312" cy="520" r="5" fill="#F4EBDD"/>
 <!-- etiketler -->
 <path d="M440 140 L520 140" stroke="#B59A6E" stroke-width="3"/>
 <text x="530" y="130" font-size="28" fill="#2F5D2D">File / ip</text>
 <text x="530" y="165" font-size="23" fill="#7A6A52" font-weight="600">sülükler buna sarılır</text>
 <path d="M390 395 L520 300" stroke="#B59A6E" stroke-width="3"/>
 <text x="530" y="290" font-size="28" fill="#2F5D2D">Bakla</text>
 <text x="530" y="325" font-size="23" fill="#7A6A52" font-weight="600">dolgunken topla</text>
 <path d="M420 441 L520 441" stroke="#B59A6E" stroke-width="3"/>
 <text x="530" y="432" font-size="28" fill="#2F5D2D">Hidroton + file saksı</text>
 <text x="530" y="467" font-size="23" fill="#7A6A52" font-weight="600">bitkiyi sabitler</text>
 <path d="M320 560 L520 560" stroke="#B59A6E" stroke-width="3"/>
 <text x="530" y="552" font-size="28" fill="#2F5D2D">Hava taşı</text>
 <text x="530" y="587" font-size="23" fill="#7A6A52" font-weight="600">DWC'de kök oksijen ister</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">DWC kova ya da <tspan fill="#2F5D2D" font-weight="800">damla + cocopeat</tspan> iyi gider;</text>
  <text x="20" y="755">desteği bitki boylanmadan önce kur.</text>
 </g>
</svg></div>"""

b4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ADIM ADIM</span>
<h2 style="font-size:60px;margin:22px 0 26px">Tohumdan<br>baklaya</h2>
<div class="card" style="padding:20px 32px"><div class="ic">💧</div><p style="font-size:29px"><b>Tohumu birkaç saat</b> suda beklet; çok uzun bekletme, çürüyebilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌱</div><p style="font-size:29px"><b>Kaya yünü küpte ya da cocopeatte</b> çimlendir; kök küpten çıkınca sisteme aktar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🪢</div><p style="font-size:29px"><b>Fide boylanmadan</b> file ya da ip ger; sülükler tutunacak yer arar.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌸</div><p style="font-size:29px"><b>Çiçekler kendi kendini tozlar;</b> arı ya da elle tozlaşma gerekmez.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">✂️</div><p style="font-size:29px"><b>Baklaları düzenli topla;</b> toplandıkça bitki <span class="hl">yeni bakla</span> yapmayı sürdürür.</p></div></div>"""

b5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">⏰</div><p style="font-size:29px"><b>Geç hasat:</b> bakla fazla bekleyince taneler sertleşir, şeker nişastaya döner.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">⚪</div><p style="font-size:29px"><b>Yapraklarda beyaz pudra</b> külleme olabilir; hava akışını artır, hasta yaprağı al.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔥</div><p style="font-size:29px"><b>Sıcak ortamda</b> çiçek dökülebilir; bezelyeyi serin mevsime ya da serin köşeye planla.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🐛</div><p style="font-size:29px"><b>Yaprak biti</b> taze uçlarda toplanır; yaprak altlarını düzenli kontrol et.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🥗</div><p style="font-size:29px"><b>Bonus:</b> genç uç filizler de yenir; ama hepsini kesersen <span class="hl">bakla azalır.</span></p></div></div>"""

b6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">❄️</div><p style="font-size:33px"><b>Serinlik sever,</b> sıcağı sevmez.</p></div>
<div class="card"><div class="ic">🪢</div><p style="font-size:33px"><b>Desteği</b> erken kur.</p></div>
<div class="card"><div class="ic">🌸</div><p style="font-size:33px">Tozlaşmayı <b>kendisi yapar.</b></p></div>
<div class="card"><div class="ic">✂️</div><p style="font-size:33px">Sık topla, <span class="hl">çok topla.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Hiç topraksız bezelye denedin mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- GÖNDERİ 2: GÜBRE ETİKETİ OKUMA ----------
e1 = """<div class="pad" style="padding-top:150px">
<span class="tag">GÜBRE ETİKETİ</span>
<h1 style="margin-top:50px;font-size:88px">"20-20-20"<br>aslında ne<br>demek? 🧪</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Şişenin arkası, içindekini söyler;<br><span class="hl">yeter ki okumayı bil.</span></p>
<svg width="912" height="250" viewBox="0 0 912 250" style="position:absolute;bottom:105px;left:84px">
 <g transform="translate(640 0)">
  <rect x="95" y="0" width="70" height="36" rx="8" fill="#3C6E3A"/>
  <path d="M75 50 C75 36 185 36 185 50 L215 90 L215 235 C215 245 205 250 195 250 L65 250 C55 250 45 245 45 235 L45 90 Z" fill="#FFF9EE" stroke="#C9B48E" stroke-width="5"/>
  <rect x="60" y="110" width="140" height="100" rx="10" fill="#F7D98B"/>
  <text x="130" y="152" font-family="Poppins" font-size="30" font-weight="800" fill="#2F5D2D" text-anchor="middle">N-P-K</text>
  <text x="130" y="190" font-family="Poppins" font-size="24" font-weight="700" fill="#7A6A52" text-anchor="middle">20-20-20</text>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="120">Üç sayı, üç besin →</text><text x="0" y="160" fill="#7A6A52" font-size="26">ama hikâye orada bitmiyor</text></g>
</svg></div>"""

e2 = """<div class="pad" style="padding-top:150px">
<span class="tag">TANIYALIM</span>
<h2>Üç sayı =<br>ağırlıkça yüzde</h2>
<div class="card" style="padding:22px 32px"><div class="ic">🟢</div><p style="font-size:30px"><b>1. sayı – Azot (N):</b> 20-20-20'de gübrenin <b>%20'si</b> azottur.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🟠</div><p style="font-size:30px"><b>2. sayı – Fosfor:</b> çoğu etikette saf P değil, <span class="hl">P₂O₅</span> (fosfor pentoksit) olarak yazılır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">🟣</div><p style="font-size:30px"><b>3. sayı – Potasyum:</b> o da genelde <span class="hl">K₂O</span> (potasyum oksit) olarak yazılır.</p></div>
<div class="card" style="padding:22px 32px"><div class="ic">⚖️</div><p style="font-size:30px"><b>Kalan kısım</b> boş değil; besinlerin bağlı olduğu diğer elementler ve yardımcı maddelerdir.</p></div></div>"""

e3 = """<div class="pad" style="padding-top:150px">
<span class="tag">ŞEMA</span>
<h2 style="font-size:60px;margin:22px 0 20px">Oksitten<br>saf besine</h2>
<svg width="912" height="800" viewBox="0 0 912 800">
 <g font-family="Poppins" font-weight="700">
 <rect x="20" y="10" width="872" height="250" rx="26" fill="#FFF9EE"/>
 <text x="60" y="80" font-size="34" fill="#2F5D2D">Fosfor</text>
 <rect x="60" y="110" width="320" height="70" rx="14" fill="#F7D98B"/>
 <text x="220" y="157" font-size="32" text-anchor="middle" fill="#2E3B2A">%10 P₂O₅</text>
 <path d="M400 145 L500 145" stroke="#3C6E3A" stroke-width="8" stroke-linecap="round"/><path d="M500 145 l-22 -14 l0 28 Z" fill="#3C6E3A"/>
 <text x="450" y="125" font-size="24" text-anchor="middle" fill="#7A6A52">× 0,44</text>
 <rect x="520" y="110" width="330" height="70" rx="14" fill="#A7C77A"/>
 <text x="685" y="157" font-size="32" text-anchor="middle" fill="#2E3B2A">≈ %4,4 saf P</text>
 <text x="60" y="230" font-size="25" fill="#7A6A52" font-weight="600">Fosforun gerçek payı, yazanın yarısından az.</text>

 <rect x="20" y="285" width="872" height="250" rx="26" fill="#FFF9EE"/>
 <text x="60" y="355" font-size="34" fill="#2F5D2D">Potasyum</text>
 <rect x="60" y="385" width="320" height="70" rx="14" fill="#F7D98B"/>
 <text x="220" y="432" font-size="32" text-anchor="middle" fill="#2E3B2A">%10 K₂O</text>
 <path d="M400 420 L500 420" stroke="#3C6E3A" stroke-width="8" stroke-linecap="round"/><path d="M500 420 l-22 -14 l0 28 Z" fill="#3C6E3A"/>
 <text x="450" y="400" font-size="24" text-anchor="middle" fill="#7A6A52">× 0,83</text>
 <rect x="520" y="385" width="330" height="70" rx="14" fill="#A7C77A"/>
 <text x="685" y="432" font-size="32" text-anchor="middle" fill="#2E3B2A">≈ %8,3 saf K</text>
 <text x="60" y="505" font-size="25" fill="#7A6A52" font-weight="600">Potasyumda fark daha küçük.</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="610">Azot zaten <tspan fill="#2F5D2D" font-weight="800">saf N</tspan> olarak yazılır, çevirme gerekmez.</text>
  <text x="20" y="655">İki gübreyi kıyaslarken bu farkı unutma;</text>
  <text x="20" y="700">asıl kontrolü yine <tspan fill="#2F5D2D" font-weight="800">EC ölçerle</tspan> yap.</text>
 </g>
</svg></div>"""

e4 = """<div class="pad" style="padding-top:150px">
<span class="tag">ETİKETTE ARA</span>
<h2 style="font-size:60px;margin:22px 0 26px">Topraksız için<br>şu satırlara bak</h2>
<div class="card" style="padding:20px 32px"><div class="ic">💧</div><p style="font-size:29px"><b>"Suda tamamen çözünür"</b> ya da "hidroponik/topraksız için" ibaresi. Granül ve yavaş salınımlı toprak gübresi olmaz.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🟢</div><p style="font-size:29px"><b>Azotun formu:</b> topraksız gübrelerde azotun çoğu <b>nitrat</b> olur; üre ve amonyum payı düşük tutulur.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🦴</div><p style="font-size:29px"><b>Kalsiyum ve magnezyum</b> var mı? Çoğu genel amaçlı gübrede yoktur, ayrıca eklenir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🔬</div><p style="font-size:29px"><b>Mikro elementler:</b> demir, mangan, çinko, bakır, bor, molibden. Demirin <span class="hl">şelatlı</span> olması iyi işarettir.</p></div></div>"""

e5 = """<div class="pad" style="padding-top:150px">
<span class="tag">İPUCU &amp; HATALAR</span>
<h2 style="font-size:60px;margin:22px 0 26px">Bunlara<br>dikkat</h2>
<div class="card" style="padding:20px 32px"><div class="ic">🧲</div><p style="font-size:29px"><b>Şelat türü:</b> EDTA, DTPA, EDDHA… EDDHA'lı demir yüksek pH'ta daha uzun süre çözünür kalır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🌿</div><p style="font-size:29px"><b>Saksı çiçeği gübresi</b> tek başına topraksız sistemde çoğu zaman eksik kalır.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">🫙</div><p style="font-size:29px"><b>Organik sıvı gübreler</b> depoda koku, biyofilm ve tıkanma yapabilir.</p></div>
<div class="card" style="padding:20px 32px"><div class="ic">📏</div><p style="font-size:29px"><b>Üreticinin dozuyla</b> başla, sonra <span class="hl">EC ve pH ölç</span>; göz kararı ekleme.</p></div></div>"""

e6 = """<div class="pad" style="padding-top:150px">
<span class="tag">ÖZET</span>
<h2>Kısacası…</h2>
<div class="card"><div class="ic">🔢</div><p style="font-size:33px"><b>N-P-K</b> ağırlıkça yüzdedir.</p></div>
<div class="card"><div class="ic">🧮</div><p style="font-size:33px"><b>P₂O₅ ve K₂O</b> saf besin değil.</p></div>
<div class="card"><div class="ic">💧</div><p style="font-size:33px"><b>Suda çözünür</b> ve Ca + Mg + mikro.</p></div>
<div class="card"><div class="ic">📏</div><p style="font-size:33px">Son söz <span class="hl">EC ölçerin.</span></p></div>
<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Sen hangi gübreyi kullanıyorsun: hazır A+B mi, tek parça mı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p></div>"""

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">Bezelye<br>çiçeği açmadan<br>tozlaşabilir! 🌸</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45">Bezelye <span class="hl">kendi kendini tozlar;</span> çoğu zaman bu iş çiçek tam açılmadan biter. Arıya ya da fırçaya gerek yok.</p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🫛</div><p style="font-size:40px"><b>Bezelye suda nasıl yetişir?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([b1, b2, b3, b4, b5, b6], "gun28/bezelye")
    render_post([e1, e2, e3, e4, e5, e6], "gun28/etiket")
    render_story(story, "gun28/hikaye")
