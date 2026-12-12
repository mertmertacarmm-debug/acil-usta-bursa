from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>İnegöl & Bursa 7/24 Nöbetçi Yerler, Gece Açık Yemek, Çilingir ve Çekici</title>
<meta name="description" content="İnegöl ve Bursa'da şu an açık olan gece çorbacısı, kokoreççi, dönerci, 7/24 market, acil çilingir, oto çekici, tesisatçı ve nöbetçi taksi rehberi.">
<meta name="keywords" content="inegöl gece açık yemek, inegöl çorbacı, inegöl acil çilingir, inegöl oto çekici, bursa gece açık yerler, inegöl nöbetçi taksi, 7/24 açık mekanlar inegöl">
<meta name="robots" content="index, follow">
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:'Segoe UI',system-ui,sans-serif}
body{background:#090d16;color:#f8fafc;padding:14px}
.c{max-width:860px;margin:0 auto}
.hero{background:linear-gradient(135deg,#dc2626,#991b1b);border-radius:16px;padding:20px 16px;text-align:center;box-shadow:0 8px 25px rgba(220,38,38,0.35);margin-bottom:12px}
.hero h1{font-size:22px;font-weight:800;margin-bottom:5px;color:#fff}
.hero p{font-size:13px;color:#fee2e2}
.clock-bar{display:inline-flex;align-items:center;gap:8px;background:#0f172a;border:1px solid #334155;color:#fde68a;font-size:12px;font-weight:700;padding:5px 12px;border-radius:20px;margin-top:10px}
.sponsor-bar{background:linear-gradient(90deg,#1e293b,#0f172a);border:1px dashed #f59e0b;border-radius:12px;padding:12px 14px;display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:12px;flex-wrap:wrap}
.sponsor-bar div{flex:1;min-width:210px}
.sponsor-bar h3{font-size:14px;color:#fbbf24;margin-bottom:2px}
.sponsor-bar p{font-size:11px;color:#94a3b8}
.btn-wp-top{background:#22c55e;color:#000;font-weight:800;font-size:12px;padding:9px 14px;border-radius:8px;text-decoration:none;white-space:nowrap}
.cats{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin-bottom:12px}
@media(max-width:640px){.cats{grid-template-columns:repeat(2,1fr)}}
.cat-btn{background:#1e293b;border:1px solid #334155;color:#e2e8f0;padding:10px 6px;border-radius:10px;font-size:12px;font-weight:700;cursor:pointer;transition:0.2s;text-align:center}
.cat-btn:hover,.cat-btn.active{background:#f59e0b;color:#000;border-color:#f59e0b}
.filters{display:flex;gap:8px;margin-bottom:14px;flex-wrap:wrap}
select,input{flex:1;min-width:140px;background:#1e293b;border:1px solid #334155;color:#fff;padding:10px;border-radius:10px;font-size:13px;outline:none}
.open-toggle{background:#1e293b;border:1px solid #22c55e;color:#4ade80;padding:10px 14px;border-radius:10px;font-size:12px;font-weight:800;cursor:pointer;white-space:nowrap}
.open-toggle.active{background:#22c55e;color:#000}
.list{display:flex;flex-direction:column;gap:12px}
.card{background:#1e293b;border:1px solid #334155;border-left:4px solid #f59e0b;border-radius:12px;padding:14px;display:flex;flex-direction:column;gap:9px}
.card.vitrin{background:linear-gradient(135deg,#1e293b,#141c2f);border:1px dashed #fbbf24;border-left:4px solid #22c55e}
.card-top{display:flex;justify-content:space-between;align-items:flex-start;gap:8px;flex-wrap:wrap}
.card-title{font-size:15px;font-weight:800;color:#fff}
.badges{display:flex;gap:5px;align-items:center;flex-wrap:wrap}
.status-open{background:#14532d;color:#4ade80;border:1px solid #22c55e;font-size:10px;font-weight:800;padding:2px 7px;border-radius:6px}
.status-closed{background:#450a0a;color:#fca5a5;border:1px solid #ef4444;font-size:10px;font-weight:800;padding:2px 7px;border-radius:6px}
.card-tag{background:#334155;color:#fbbf24;font-size:10px;font-weight:800;padding:3px 8px;border-radius:6px}
.card-desc{font-size:12px;color:#cbd5e1;line-height:1.4}
.card-meta{display:flex;justify-content:space-between;font-size:11px;color:#94a3b8;flex-wrap:wrap;gap:6px}
.btn-rent{display:block;background:#f59e0b;color:#000;text-align:center;padding:10px;border-radius:8px;text-decoration:none;font-weight:800;font-size:13px}
footer{text-align:center;margin-top:24px;padding:14px;color:#64748b;font-size:11px;border-top:1px solid #1e293b}
</style>
</head><body>
<div class="c">
  <div class="hero">
    <h1>🌙 İnegöl & Bursa 7/24 Nöbetçi & Gece Açık Rehber</h1>
    <p>Gece Açık Yemek, Çorbacı, Market, Çilingir, Oto Çekici ve Tüm Acil Hizmetler</p>
    <div class="clock-bar" id="saatKutusu">🕒 Saat yükleniyor...</div>
  </div>
  <div class="sponsor-bar">
    <div>
      <h3>📢 İşletmenizi veya Dükkanınızı Ekleyin!</h3>
      <p>Gece açık restoran, çorbacı, market, çekici, çilingir veya usta mısınız? Müşteriler sizi anında bulsun.</p>
    </div>
    <a class="btn-wp-top" target="_blank" href="https://wa.me.">📲 İşletme Ekle (0530 728 91 16)</a>
  </div>
  <div class="cats">
    <button class="cat-btn active" onclick="secCat('HEPSI', this)">🔥 Tümü</button>
    <button class="cat-btn" onclick="secCat('YEMEK', this)">🍲 Gece Yemek & Çorba</button>
    <button class="cat-btn" onclick="secCat('MARKET', this)">🛒 7/24 Market & Tekel</button>
    <button class="cat-btn" onclick="secCat('CILINGIR', this)">🔑 Acil Çilingir</button>
    <button class="cat-btn" onclick="secCat('CEKICI', this)">🚛 Oto Çekici & Lastik</button>
    <button class="cat-btn" onclick="secCat('USTA', this)">🔧 Tesisat & Elektrik</button>
    <button class="cat-btn" onclick="secCat('TAKSI', this)">🚕 7/24 Taksi</button>
    <button class="cat-btn" onclick="secCat('VETERINER', this)">🐾 Acil Veteriner</button>
  </div>
  <div class="filters">
    <select id="ilceSel" onchange="listele()">
      <option value="HEPSI">Tüm Bursa İlçeleri</option>
      <option value="İnegöl" selected>İnegöl</option>
      <option value="Nilüfer">Nilüfer</option>
      <option value="Osmangazi">Osmangazi</option>
      <option value="Yıldırım">Yıldırım</option>
      <option value="Gemlik">Gemlik</option>
    </select>
    <input type="text" id="araInp" onkeyup="listele()" placeholder="Çorba, kokoreç, çilingir, çekici ara...">
    <button class="open-toggle active" id="acikBtn" onclick="toggleAcik()">🟢 Sadece Şu An Açıklar</button>
  </div>
  <div class="list" id="liste"></div>
  <footer>İnegöl & Bursa 7/24 Nöbetçi Yerler ve Acil Hizmet Rehberi • Vitrin & Reklam Hattı: 0530 728 91 16</footer>
</div><script>
let aktifKat = 'HEPSI';
let sadeceAcik = true;
const kayitlar = [
  {no:1, kat:'YEMEK', katAd:'GECE YEMEK & ÇORBA', ilce:'İnegöl', bas:0, bit:24, saatMetni:'7/24 Açık', ad:'🍲 İNEGÖL GECE ÇORBACISI & KELLE PAÇA ALANI #1', aciklama:'Gece yarısı sıcak çorba, kelle paça, işkembe ve paket servis hizmeti veren restoranlar için kiralık vitrin.'},
  {no:2, kat:'YEMEK', katAd:'GECE YEMEK & DÖNER', ilce:'İnegöl', bas:17, bit:5, saatMetni:'17:00 - 05:00 Açık', ad:'🌯 İNEGÖL GECE DÖNERCİ & KOKOREÇ ALANI #2', aciklama:'Sabaha kadar açık kokoreç, köfte, tantuni ve gece paket servis işletmeleri için vitrin alanı.'},
  {no:3, kat:'MARKET', katAd:'7/24 MARKET & BÜFE', ilce:'İnegöl', bas:0, bit:24, saatMetni:'7/24 Açık', ad:'🛒 İNEGÖL 7/24 AÇIK MARKET & TEKEL BÜFE #3', aciklama:'Gece açık market, kuruyemiş, içecek ve temel ihtiyaç ürünleri satan işletmeler için kiralık alan.'},
  {no:4, kat:'CILINGIR', katAd:'ACİL ÇİLİNGİR', ilce:'İnegöl', bas:0, bit:24, saatMetni:'7/24 Nöbetçi', ad:'🔑 İNEGÖL 7/24 ACİL ÇİLİNGİR VİTRİNİ #4', aciklama:'15 dakikada kapıda hasarsız ev ve oto çilingir hizmeti veren ustalar için kiralık vitrin.'},
  {no:5, kat:'CEKICI', katAd:'OTO ÇEKİCİ & LASTİK', ilce:'İnegöl', bas:0, bit:24, saatMetni:'7/24 Yol Yardım', ad:'🚛 İNEGÖL OTO ÇEKİCİ & GECE LASTİKÇİ #5', aciklama:'İnegöl-Bursa yolu ve şehir içi 7/24 oto kurtarıcı, çekici ve mobil lastik tamiri alanı.'},
  {no:6, kat:'USTA', katAd:'TESİSAT & ELEKTRİK', ilce:'İnegöl', bas:0, bit:24, saatMetni:'7/24 Acil Servis', ad:'🔧 İNEGÖL NÖBETÇİ TESİSATÇI & ELEKTRİKÇİ #6', aciklama:'Gece su patlağı, tıkanıklık, elektrik arızası ve kombi servisi için kiralık usta vitrini.'},
  {no:7, kat:'TAKSI', katAd:'7/24 TAKSİ', ilce:'İnegöl', bas:0, bit:24, saatMetni:'7/24 Aktif', ad:'🚕 İNEGÖL 7/24 NÖBETÇİ TAKSİ DURAĞI #7', aciklama:'Gece hastane, eczane ve şehir içi hızlı ulaşım sağlayan taksi durakları için vitrin.'},
  {no:8, kat:'VETERINER', katAd:'ACİL VETERİNER', ilce:'İnegöl', bas:0, bit:24, saatMetni:'7/24 Nöbetçi', ad:'🐾 İNEGÖL 7/24 ACİL VETERİNER KLİNİĞİ #8', aciklama:'Gece acil müdahale ve muayene hizmeti veren veteriner klinikleri için kiralık alan.'}
];
function suAnAcikMi(bas, bit){
  if(bas === 0 && bit === 24) return true;
  const saat = new Date().getHours();
  if(bas < bit) return saat >= bas && saat < bit;
  return saat >= bas || saat < bit;
}
function saatiGuncelle(){
  const simdi = new Date();
  const s = String(simdi.getHours()).padStart(2,'0') + ':' + String(simdi.getMinutes()).padStart(2,'0');
  document.getElementById('saatKutusu').innerText = `🕒 Anlık Saat: ${s} • Şu An Açık Mekanlar Gösteriliyor`;
}
function secCat(k, btn){
  aktifKat = k;
  document.querySelectorAll('.cat-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  listele();
}
function toggleAcik(){
  sadeceAcik = !sadeceAcik;
  const btn = document.getElementById('acikBtn');
  btn.classList.toggle('active', sadeceAcik);
  btn.innerText = sadeceAcik ? '🟢 Sadece Şu An Açıklar' : '⚪ Tüm Saatleri Göster';
  listele();
}
function listele(){
  const ilce = document.getElementById('ilceSel').value;
  const ara = document.getElementById('araInp').value.toLowerCase();
  const kutu = document.getElementById('liste');
  kutu.innerHTML = '';
  const filtreli = kayitlar.filter(x => (!sadeceAcik || suAnAcikMi(x.bas, x.bit)) && (aktifKat === 'HEPSI' || x.kat === aktifKat) && (ilce === 'HEPSI' || x.ilce === ilce) && (x.ad.toLowerCase().includes(ara) || x.aciklama.toLowerCase().includes(ara)));
  filtreli.forEach(x => {
    const acik = suAnAcikMi(x.bas, x.bit);
    const durumHtml = acik ? `<span class="status-open">🟢 ŞU AN AÇIK (${x.saatMetni})</span>` : `<span class="status-closed">🔴 ŞU AN KAPALI (${x.saatMetni})</span>`;
    const wpMsg = encodeURIComponent(`Merhaba, İnegöl & Bursa 7/24 Rehber sitenizdeki #${x.no} (${x.ilce} - ${x.katAd}) vitrin alanını kiralamak istiyorum.`);
    kutu.innerHTML += `<div class="card vitrin"><div class="card-top"><div class="card-title">${x.ad}</div><div class="badges">${durumHtml}<span class="card-tag">${x.ilce}</span></div></div><div class="card-desc">${x.aciklama}</div><div class="card-meta"><span>📍 Bölge: ${x.ilce} / Bursa</span><span>💼 Durum: Esnaf Kiralamasına Açık</span></div><a class="btn-rent" target="_blank" href="https://wa.me.">📲 Bu Vitrin Alanını Kirala (0530 728 91 16)</a></div>`;
  });
}
saatiGuncelle();
setInterval(saatiGuncelle, 30000);
listele();
</script>
</body>
</html>"""

@app.route('/ping')
def ping():
    return 'OK', 200

@app.route('/')
def index():
    return render_template_string(HTML)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)