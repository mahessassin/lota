# Bangun ~/alih-aksara-lota/dokumen/index.html dari halaman Dokumen Kawi
# Lota (aksara Ende) ditulis dengan kode Unicode Bugis (Lontara) dan ditampilkan dengan font Kelimutu
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Aksara Lota: Tulis dalam Latin, Jadi Aksara Ende, Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam aksara Lota (aksara Ende, Flores) langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis lengkap dengan tanda vokal, tanda pemati, dan huruf khusus bahasa Ende. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#f1e9df" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#1a1311" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/Kelimutu-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Lota';src:url('../fonts/Kelimutu-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:150%;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+1A00-1A1B,U+1A1E-1A1F,U+FE00}")
# Palet cokelat ikat Lio dari halaman alih aksara Lota
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#f1e9df,#1a1311);--g1:light-dark(#d8bfae,#57382e);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#7b3a2a,#e7a48f);--aksen-ink:light-dark(#ffffff,#1c0d08);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#fbf8f5,#120d0b);--card:light-dark(#ffffff,#1b1412);--ink:light-dark(#2b1a14,#f3e9e4);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#76605a,#bca9a2);--line:light-dark(#ece1da,#34271f);--hover:light-dark(#f6eee9,#241a16);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#2b1a14,#f6eee9);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#efe6de,#0c0806);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#2b1a14').replace('#c98a66', '#b9735c').replace('#d9bba8', '#e0c4b6').replace('#f6ede6', '#f6eee9').replace('#55443a', '#5a4038')
# Glif Kelimutu pendek: baris kertas bisa lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">ᨀ</span><h1>Dokumen aksara Lota</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Seperti naskah lama: kata disambung tanpa spasi"')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan huruf"><button type="button" data-h="é" title="é (tanda e)" aria-label="Sisipkan é">é</button>'
       '</div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat"><b>e</b>, <b>é</b>, dan e pepet memakai tanda e. Konsonan tanpa vokal diberi tanda pemati. <b>mb nd ngg</b> punya huruf sendiri; huruf khusus Ende: <b>bh dh gh rh hh f</b>. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Ende Lio sare pawe"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam aksara Lota di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Konsonan tanpa vokal diberi <b>tanda pemati</b> otomatis: <i>Pancasila</i> → <span class="aks" data-aks="Pancasila"></span>.</li>
      <li><b>mb, nd, ngg</b> ditulis dengan satu huruf: <i>mbupu</i> → <span class="aks" data-aks="mbupu"></span>. Beri petik bila harus terpisah, misalnya <i>n'da</i>.</li>
      <li>Huruf khusus Ende: ketik <b>bh</b> (ɓ), <b>dh</b> (ɗ), <b>gh</b> (ɣ), <b>rh</b> (r kedua), <b>hh</b> (ɦ), dan <b>f</b>: <i>bhadha</i> → <span class="aks" data-aks="bhadha"></span>.</li>
      <li><b>e</b>, <b>é</b>, dan e pepet sama-sama memakai tanda e di depan huruf: <i>Ende</i> → <span class="aks" data-aks="Ende"></span>. Titik dan koma menjadi pallawa. Angka tetap 0–9.</li>
      <li>Bawaannya ditulis <b>berspasi</b> agar mudah dibaca. Pilih <b>Tanpa spasi</b> di atas kolom Tulis bila ingin kata disambung seperti naskah lama.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dengan kode Unicode Bugis (Lontara), karena Lota belum ada di Unicode. Di Word, pasang font <a href="../fonts/Kelimutu-Regular.ttf" download>Kelimutu</a> agar tampil sebagai Lota; dengan font lain, teksnya tampil sebagai aksara Lontara. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka biasa (1, 2, 3) karena Lota tidak punya angka.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraLota;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // tanpa memisahkan konsonan bertanda pemati dari suku kata di depannya
  const putus = t => t.replace(/(?<=[^\\s])(?=\\p{Lo}(?!\\u1A1B))/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Ende Lio sare pawe' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Basa Ende ditulis dengan aksara Lota.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Lota. Tulis dengan huruf Latin, aksaranya langsung muncul.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin (kode Lontara). Di Word, pakai font Kelimutu agar tampil sebagai Lota.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraLota;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks); el.lang = 'end-Bugi';")

rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi });")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Lota'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'beraksara Lota')
s = s.replace('Alih aksara Kawi', 'Alih aksara Lota').replace('aksara Kawi', 'aksara Lota').replace('Aksara Kawi', 'Aksara Lota')
s = s.replace('/kawi/', '/lota/').replace('aksara-kawi', 'aksara-lota').replace('dokumen-kawi', 'dokumen-lota')
s = s.replace('kaw-Kawi', 'end-Bugi').replace('kaw-Latn', 'end-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "end"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
import versi
versi.pasang()
