import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sablon.base import render_post, render_story

def card(ic, txt, fs=29, pad="20px 32px"):
    return f'<div class="card" style="padding:{pad}"><div class="ic">{ic}</div><p style="font-size:{fs}px">{txt}</p></div>'

def page(tag, title, body, h2=""):
    return f'<div class="pad" style="padding-top:150px"><span class="tag">{tag}</span><h2 style="{h2}">{title}</h2>{body}</div>'

SMALL = "font-size:60px;margin:22px 0 26px"

def lavender(x, y, h, s=1.0):
    """Lavanta başağı: (x,y) sapın dibi, h sap boyu."""
    top = y - h
    o = f'<path d="M{x} {y} L{x} {top}" stroke="#7F9A6A" stroke-width="{6*s}" stroke-linecap="round"/>'
    for i in range(6):
        yy = top + i*17*s
        w = (9 + i*1.6)*s
        c = "#8E79B8" if i % 2 else "#7560A6"
        o += f'<ellipse cx="{x-w*.8}" cy="{yy}" rx="{w}" ry="{9*s}" fill="{c}"/><ellipse cx="{x+w*.8}" cy="{yy}" rx="{w}" ry="{9*s}" fill="{c}"/>'
    return o + f'<ellipse cx="{x}" cy="{top-12*s}" rx="{8*s}" ry="{11*s}" fill="#8E79B8"/>'

# ---------- GÖNDERİ 1: TOPRAKSIZ LAVANTA ----------
l1 = f"""<div class="pad" style="padding-top:150px">
<span class="tag">TOPRAKSIZ LAVANTA</span>
<h1 style="margin-top:50px">Lavanta suda<br>yaşar mı? 💜</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">Topraksız olur ama<br><span class="hl">kökü hep ıslak kalırsa olmaz.</span></p>
<svg width="912" height="420" viewBox="0 0 912 420" style="position:absolute;bottom:115px;left:84px">
 <g>{lavender(610,300,190)}{lavender(660,300,235)}{lavender(710,300,260)}{lavender(760,300,230)}{lavender(810,300,185)}</g>
 <g stroke="#8FA67C" stroke-width="9" stroke-linecap="round"><path d="M640 300 L600 235 M680 300 L660 220 M710 300 L735 215 M745 300 L770 225 M780 300 L825 240"/></g>
 <path d="M580 295 L840 295 L812 405 L608 405 Z" fill="#C98E62"/><rect x="568" y="280" width="284" height="32" rx="10" fill="#B57A4F"/>
 <g font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D"><text x="0" y="320">Bol ışık, havadar kök →</text><text x="0" y="362" fill="#7A6A52" font-size="26">sık ve mis kokulu başaklar</text></g>
</svg></div>"""

l2 = page("TANIYALIM", "Akdeniz'in<br>mor çalısı", """<p>Lavanta (<b><i>Lavandula</i></b>), nane, kekik ve biberiye gibi <b>ballıbabagiller</b> ailesindendir.</p><div style="height:30px"></div>"""
 + card("🌿", "<b>Çok yıllıktır;</b> alt gövdesi zamanla odunlaşır, küçük bir çalıya dönüşür.", 30)
 + card("☀️", "<b>Güneş ve kuruluk bitkisi:</b> gri-yeşil dar yaprakları su kaybını azaltır.", 30)
 + card("💜", "<b>Tıbbi lavanta</b> (<i>L. angustifolia</i>): daha ufak yapılı, kokusu yumuşak.", 30)
 + card("🌾", "<b>Lavandin</b> (<i>L. × intermedia</i>): iri bir melez; kokusu daha keskin, <span class='hl'>tohum vermez.</span>", 30))

l3 = page("ŞEMA", "Kök ne<br>ister?", f"""<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g transform="translate(60 40)">
  <g stroke="#A79A6E" stroke-width="6" stroke-linecap="round" fill="none"><path d="M180 215 C175 170 140 140 110 140 M180 215 C180 160 190 130 180 100 M180 215 C185 170 220 140 255 150"/></g>
  <g fill="#B9AE8C"><ellipse cx="108" cy="148" rx="20" ry="9"/><ellipse cx="180" cy="95" rx="10" ry="20"/><ellipse cx="258" cy="158" rx="20" ry="9"/><ellipse cx="145" cy="170" rx="18" ry="8"/><ellipse cx="215" cy="175" rx="18" ry="8"/></g>
  <path d="M60 220 L60 400 L300 400 L300 220" fill="#CFE2E9" stroke="#7FA7B5" stroke-width="5"/>
  <rect x="50" y="206" width="260" height="18" rx="6" fill="#7A6A52"/>
  <g stroke="#8A6A4A" stroke-width="6" fill="none" stroke-linecap="round"><path d="M180 224 L180 350 M180 250 C150 280 140 310 135 345 M180 250 C210 280 220 310 226 345"/></g>
  <text x="180" y="462" font-family="Poppins" font-size="30" font-weight="700" fill="#C0392B" text-anchor="middle">✘ Sürekli su içinde</text>
  <text x="180" y="502" font-family="Poppins" font-size="22" font-weight="600" fill="#7A6A52" text-anchor="middle">havasız kalan kök kararır,</text>
  <text x="180" y="534" font-family="Poppins" font-size="22" font-weight="600" fill="#7A6A52" text-anchor="middle">bitki solar</text>
 </g>
 <g transform="translate(490 40)">
  {lavender(120,215,130,.8)}{lavender(160,215,165,.8)}{lavender(200,215,165,.8)}{lavender(240,215,130,.8)}
  <path d="M60 220 L80 385 L280 385 L300 220 Z" fill="#E9DFCC" stroke="#B59A6E" stroke-width="5"/>
  <g fill="#FFFFFF" stroke="#CBBE9F" stroke-width="2"><circle cx="95" cy="245" r="11"/><circle cx="130" cy="262" r="11"/><circle cx="235" cy="250" r="11"/><circle cx="268" cy="275" r="11"/><circle cx="105" cy="310" r="11"/><circle cx="150" cy="345" r="11"/><circle cx="215" cy="350" r="11"/><circle cx="258" cy="330" r="11"/><circle cx="112" cy="360" r="11"/><circle cx="208" cy="300" r="11"/><circle cx="152" cy="300" r="11"/></g>
  <g stroke="#FFFDF6" stroke-width="10" fill="none" stroke-linecap="round"><path d="M180 225 L180 340 M180 245 C150 270 130 290 125 330 M180 245 C210 270 230 290 235 330"/></g>
  <g stroke="#C9A877" stroke-width="5" fill="none" stroke-linecap="round"><path d="M180 225 L180 340 M180 245 C150 270 130 290 125 330 M180 245 C210 270 230 290 235 330"/></g>
  <g fill="#7FA7B5"><circle cx="150" cy="404" r="6"/><circle cx="180" cy="412" r="6"/><circle cx="210" cy="404" r="6"/></g>
  <text x="180" y="462" font-family="Poppins" font-size="30" font-weight="700" fill="#2F5D2D" text-anchor="middle">✔ Süzek ortam</text>
  <text x="180" y="502" font-family="Poppins" font-size="22" font-weight="600" fill="#7A6A52" text-anchor="middle">sulanır, süzülür,</text>
  <text x="180" y="534" font-family="Poppins" font-size="22" font-weight="600" fill="#7A6A52" text-anchor="middle">arada hava alır</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Perlit veya hidroton + damla ya da gel-git:</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">iki sulama arasında kök nefes alsın.</tspan></text>
 </g>
</svg>""", "font-size:60px;margin:22px 0 20px")

l4 = page("ADIM ADIM", "Böyle<br>yetiştir",
   card("✂️", "<b>Çelikle başla:</b> çiçeksiz taze uçtan kes, alt yapraklarını sıyır, nemli perlite dik.")
 + card("⏳", "<b>Sabret:</b> çelik çoğu zaman birkaç haftada köklenir. Tohum daha yavaş ve düzensiz çıkar.")
 + card("🪴", "<b>Süzek ortama al:</b> perlitli veya hidrotonlu kap, <span class='hl'>damla ya da gel-git.</span>")
 + card("☀️", "<b>En aydınlık yeri ver;</b> içeride güçlü LED olmadan kolay kolay çiçek açmaz.")
 + card("🧪", "<b>Az besle:</b> azotu fazla kaçarsa bol yaprak, az çiçek alırsın."), SMALL)

l5 = page("İPUCU &amp; HATALAR", "Bunlara<br>dikkat",
   card("💧", "<b>En sık hata fazla su.</b> Kratky ve DWC gibi kökü hep suda tutan sistemler risklidir.")
 + card("🌬️", "<b>Nemli, durgun hava</b> küf getirir; fan çalıştır, yaprağı ıslatma.")
 + card("✂️", "<b>Çiçekten sonra buda,</b> ama yapraksız yaşlı oduna kadar inme; oradan zor sürer.")
 + card("🌾", "<b>Kurutacaksan</b> başaktaki ilk çiçekler açınca kes; <span class='hl'>gölgede ters as.</span>")
 + card("🐈", "<b>Kedi ve köpek</b> yerse rahatsızlanabilir; ulaşamayacağı yere koy."), SMALL)

l6 = page("ÖZET", "Kısacası…",
   card("✂️", "<b>Çelikten</b> başla.", 33, "26px 36px")
 + card("🪴", "<b>Süzek ortam,</b> damla veya gel-git.", 33, "26px 36px")
 + card("☀️", "<b>Bol ışık,</b> az gübre.", 33, "26px 36px")
 + card("💧", "Arada <span class='hl'>kök nefes alsın.</span>", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Balkonunda lavanta var mı?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- GÖNDERİ 2: AŞILI FİDE ----------
a1 = """<div class="pad" style="padding-top:150px">
<span class="tag">AŞILI FİDE</span>
<h1 style="margin-top:50px;font-size:90px">Kökü başka,<br>meyvesi başka<br>bitki 🍅</h1>
<p style="font-size:42px;margin-top:40px;font-weight:600">GDO değil, <span class="hl">aşı.</span><br>İki fide tek bitki oluyor.</p>
<svg width="912" height="360" viewBox="0 0 912 360" style="position:absolute;bottom:110px;left:84px">
 <g transform="translate(600 0)">
  <path d="M130 170 L130 50" stroke="#4E8A3C" stroke-width="16" stroke-linecap="round"/>
  <path d="M130 110 C90 100 70 85 50 60 M130 80 C170 72 195 55 210 30" stroke="#4E8A3C" stroke-width="8" fill="none" stroke-linecap="round"/>
  <g fill="#4E8A3C"><ellipse cx="45" cy="55" rx="36" ry="20" transform="rotate(35 45 55)"/><ellipse cx="214" cy="30" rx="36" ry="20" transform="rotate(-35 214 30)"/><ellipse cx="130" cy="32" rx="22" ry="30"/></g>
  <circle cx="180" cy="118" r="26" fill="#D9533B"/><path d="M134 105 C150 95 168 92 178 94" stroke="#4E8A3C" stroke-width="6" fill="none"/>
  <path d="M130 170 L130 270" stroke="#8B6F3E" stroke-width="18"/>
  <rect x="112" y="148" width="36" height="46" rx="10" fill="#F7D98B" stroke="#B59A6E" stroke-width="4"/>
  <path d="M116 182 L144 160" stroke="#7A6A52" stroke-width="4"/>
  <rect x="75" y="250" width="110" height="60" rx="10" fill="#DDD3C0" stroke="#B59A6E" stroke-width="4"/>
  <g stroke="#B59A6E" stroke-width="6" fill="none" stroke-linecap="round"><path d="M100 312 C90 330 75 335 60 350 M130 312 L130 355 M160 312 C170 330 185 335 200 350"/></g>
 </g>
 <g font-family="Poppins" font-size="30" font-weight="700"><text x="0" y="150" fill="#2F5D2D">Üstü: lezzetli meyve</text><text x="0" y="215" fill="#8B6F3E">Altı: güçlü kök</text></g>
</svg></div>"""

a2 = page("NEDİR?", "İki bitki,<br>tek gövde", """<p>Aşıda bir fidenin <b>kökü</b>, başka bir fidenin <b>tepesiyle</b> birleştirilir; kesik yüzeyler kaynar.</p><div style="height:30px"></div>"""
 + card("🌱", "<b>Anaç:</b> alttaki kısım. Güçlü köklü, hastalığa dayanıklı çeşitten seçilir.", 30)
 + card("🍅", "<b>Kalem:</b> üstteki kısım. <span class='hl'>Meyvenin çeşidini</span> o belirler.", 30)
 + card("🧬", "<b>GDO değildir:</b> genlere laboratuvarda müdahale edilmez, iki doku kaynaştırılır.", 30)
 + card("👪", "<b>Akraba olmalı:</b> domates patatese bile aşılanır ama marula tutmaz.", 30))

a3 = page("ŞEMA", "Aşı nasıl<br>yapılır?", """<svg width="912" height="800" viewBox="0 0 912 800">
 <rect x="20" y="10" width="872" height="640" rx="26" fill="#FFF9EE"/>
 <g transform="translate(50 70)">
  <path d="M60 110 L60 215 M60 215 L60 215" stroke="#4E8A3C" stroke-width="18"/><path d="M51 200 L69 200 L69 215 L51 235 Z" fill="#4E8A3C"/>
  <g fill="#4E8A3C"><ellipse cx="28" cy="100" rx="32" ry="17" transform="rotate(25 28 100)"/><ellipse cx="92" cy="100" rx="32" ry="17" transform="rotate(-25 92 100)"/></g>
  <text x="60" y="55" font-family="Poppins" font-size="22" font-weight="700" fill="#2F5D2D" text-anchor="middle">kalem</text>
  <path d="M171 235 L189 215 L189 370 L171 370 Z" fill="#8B6F3E"/><rect x="135" y="350" width="90" height="55" rx="8" fill="#DDD3C0" stroke="#B59A6E" stroke-width="4"/>
  <text x="180" y="190" font-family="Poppins" font-size="22" font-weight="700" fill="#8B6F3E" text-anchor="middle">anaç</text>
  <text x="120" y="485" font-family="Poppins" font-size="28" font-weight="700" fill="#2F5D2D" text-anchor="middle">1. Eğik kes</text>
  <text x="120" y="520" font-family="Poppins" font-size="21" font-weight="600" fill="#7A6A52" text-anchor="middle">aynı açı, aynı kalınlık</text>
 </g>
 <path d="M300 310 L340 310 M328 298 L343 310 L328 322" fill="none" stroke="#B59A6E" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
 <g transform="translate(360 70)">
  <path d="M100 110 L100 225" stroke="#4E8A3C" stroke-width="18"/><path d="M100 225 L100 360" stroke="#8B6F3E" stroke-width="18"/>
  <g fill="#4E8A3C"><ellipse cx="66" cy="100" rx="34" ry="17" transform="rotate(25 66 100)"/><ellipse cx="134" cy="100" rx="34" ry="17" transform="rotate(-25 134 100)"/></g>
  <rect x="80" y="195" width="40" height="60" rx="10" fill="#F7D98B" stroke="#B59A6E" stroke-width="4"/><path d="M86 238 L114 212" stroke="#7A6A52" stroke-width="4"/>
  <rect x="55" y="350" width="90" height="55" rx="8" fill="#DDD3C0" stroke="#B59A6E" stroke-width="4"/>
  <text x="100" y="485" font-family="Poppins" font-size="28" font-weight="700" fill="#2F5D2D" text-anchor="middle">2. Klipsle</text>
  <text x="100" y="520" font-family="Poppins" font-size="21" font-weight="600" fill="#7A6A52" text-anchor="middle">yüzeyler tam değsin</text>
 </g>
 <path d="M572 310 L612 310 M600 298 L615 310 L600 322" fill="none" stroke="#B59A6E" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
 <g transform="translate(640 70)">
  <path d="M0 405 L0 130 C0 30 220 30 220 130 L220 405 Z" fill="#E3EEF2" stroke="#7FA7B5" stroke-width="5"/>
  <path d="M110 150 L110 240" stroke="#4E8A3C" stroke-width="16"/><path d="M110 240 L110 360" stroke="#8B6F3E" stroke-width="16"/>
  <g fill="#4E8A3C"><ellipse cx="78" cy="142" rx="32" ry="16" transform="rotate(25 78 142)"/><ellipse cx="142" cy="142" rx="32" ry="16" transform="rotate(-25 142 142)"/></g>
  <rect x="92" y="212" width="36" height="54" rx="10" fill="#F7D98B" stroke="#B59A6E" stroke-width="4"/>
  <rect x="65" y="350" width="90" height="53" rx="8" fill="#DDD3C0" stroke="#B59A6E" stroke-width="4"/>
  <g fill="#7FA7B5"><circle cx="35" cy="180" r="6"/><circle cx="185" cy="210" r="6"/><circle cx="40" cy="270" r="6"/><circle cx="180" cy="300" r="6"/><circle cx="110" cy="90" r="6"/></g>
  <text x="110" y="485" font-family="Poppins" font-size="28" font-weight="700" fill="#2F5D2D" text-anchor="middle">3. Kaynat</text>
  <text x="110" y="520" font-family="Poppins" font-size="21" font-weight="600" fill="#7A6A52" text-anchor="middle">ılık, nemli, loş</text>
 </g>
 <g font-family="Poppins" font-size="28" font-weight="600" fill="#2E3B2A">
  <text x="20" y="715">Kaynama çoğu zaman yaklaşık 1 hafta sürer;</text>
  <text x="20" y="755"><tspan fill="#2F5D2D" font-weight="800">sonra fide ışığa ve kuru havaya yavaşça alışır.</tspan></text>
 </g>
</svg>""", "font-size:60px;margin:22px 0 20px")

a4 = page("NE ZAMAN DEĞER?", "Topraksızda<br>işe yarar mı?",
   card("💪", "<b>Güçlü kök,</b> uzun sezonda bitkinin yorulmadan ürün vermesine yardım eder.")
 + card("🛡️", "<b>Kök hastalıkları:</b> dayanıklı anaç, solgunluk gibi bazı hastalıklarda riski düşürür.")
 + card("🍉", "<b>En çok</b> domates, patlıcan, karpuz ve salatalıkta kullanılır.")
 + card("🎃", "<b>Salatalık ve karpuz</b> çoğunlukla <span class='hl'>kabak anacına</span> aşılanır.")
 + card("🥬", "<b>Marul, fesleğen</b> gibi kısa ömürlü yeşilliklerde gerek yok."), SMALL)

a5 = page("İPUCU &amp; HATALAR", "Aşılı fide<br>aldıysan",
   card("📏", "<b>Aşı yerini gömme!</b> Üst kısım kök salarsa <span class='hl'>anacın koruması boşa gider.</span>")
 + card("✂️", "<b>Aşının altından çıkan sürgünü kopar;</b> o anaçtır, istediğin meyveyi vermez.")
 + card("🪢", "<b>Gövdeyi destekle:</b> aşı yeri ilk haftalarda kırılgandır, ipe erken al.")
 + card("🧼", "<b>Kendin yapacaksan</b> bıçağı ve ellerini temizle; virüs kesikten bulaşır.")
 + card("⚠️", "<b>Her derde deva değil:</b> yaprak hastalıkları ve zararlılar için bakım sürer."), SMALL)

a6 = page("ÖZET", "Kısacası…",
   card("🌱", "<b>Anaç</b> kökü, <b>kalem</b> meyveyi verir.", 33, "26px 36px")
 + card("🧬", "<b>GDO değil,</b> doku kaynaması.", 33, "26px 36px")
 + card("🍅", "<b>Uzun sezon</b> domates, salatalık için.", 33, "26px 36px")
 + card("📏", "Aşı yeri <span class='hl'>hep yukarıda</span> kalsın.", 33, "26px 36px")
 + '<p style="margin-top:40px;font-size:38px;font-weight:700;color:#2F5D2D">Hiç aşılı fide denedin mi?<br>Yorumlara yaz, bu kartı kaydet 🔖</p>')

# ---------- HİKÂYE ----------
story = """<div class="pad">
<span class="tag">BİLİYOR MUYDUN?</span>
<h1 style="margin-top:60px;font-size:84px">Bazı lavantalar<br>hiç tohum<br>vermez 💜</h1>
<p style="font-size:44px;margin-top:60px;line-height:1.45"><b>Lavandin</b>, iki lavanta türünün melezidir ve <span class="hl">kısırdır</span>. Bu yüzden yeni bitkiler tohumdan değil, <b>dal parçasından (çelikten)</b> çoğaltılır.</p>
<div class="card" style="margin-top:70px;padding:40px 44px"><div class="ic">🪴</div><p style="font-size:40px"><b>Lavanta topraksız yetişir mi?</b><br><span style="font-size:34px">Bugün 12:30'da anlatıyoruz.</span></p></div>
</div>"""

if __name__ == "__main__":
    render_post([l1, l2, l3, l4, l5, l6], "gun42/lavanta")
    render_post([a1, a2, a3, a4, a5, a6], "gun42/asi")
    render_story(story, "gun42/hikaye")
