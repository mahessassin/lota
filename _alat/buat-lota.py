# Bangun ~/alih-aksara-lota/index.html dari halaman Jawa (mengikuti buat-sumbawa.py)
# Lota (aksara Ende, Flores) ditulis dengan kode Unicode Bugis/Lontara dan ditampilkan dengan font Kelimutu
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def sj(*teks, spasi=True):
    js = 'const B=require(%s);console.log(JSON.stringify(%s.map(t=>B.alihAksara(t,{spasi:%s}))))' % (
        json.dumps(MESIN), json.dumps(list(teks)), 'true' if spasi else 'false')
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(JUDUL, TERIMA, SEMBOYAN, HURUF_A, TANDA_A, KHUSUS_A, AKHIR_A, TANYA_A, GAMBAR_A, SENGAU_A) = sj(
    'Lota Ende', 'Terima kasih', 'Ende Lio', 'Huruf', 'Tanda vokal', 'Huruf khusus', 'Tanda pemati', 'Tanya jawab', 'Gambar', 'Sengau')
C_ENDE, C_LOTA, C_KELIMUTU, C_SAO, C_IA, C_PEMATI, C_BHADHA, C_MBUPU, C_NDAO, C_PANCASILA, C_FAJAR, C_GHA = sj(
    'Ende', 'lota', 'Kelimutu', "sa'o", 'ia', 'k', 'bhadha', 'mbupu', 'ndao', 'Pancasila', 'fajar', 'bagha')
KA = 'ᨀ'
LANG = 'end-Bugi'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Lota (aksara Ende, Flores) secara langsung, lengkap dengan tanda vokal, tanda pemati, huruf gugus sengau, huruf khusus bahasa Ende, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Lota · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Lota Online: Latin ke Aksara Ende (Lota Ende) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Lota: Latin ⇄ aksara Ende')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/lota')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/lota'")
s = s.replace('aksara-jawa.png', 'aksara-lota.png')
rep('content="#efe5d6" media', 'content="#f1e9df" media')
rep('content="#1e1712" media', 'content="#1a1311" media')
rep(f'content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', f'content="Alih aksara Lota: tulisan {JUDUL} pada ikatan daun lontar"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/Kelimutu-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Lota (Lota Ende, aksara Ende) dari Kabupaten Ende, Pulau Flores, Nusa Tenggara Timur, dan sebaliknya. Lota belum ada di Unicode, jadi ditulis dengan kode Unicode Bugis (Lontara) dan ditampilkan dengan font Kelimutu buatan sendiri. Ada tanda vokal i, u, e, o, tanda pemati, huruf gugus sengau mba, nda, ngga, huruf khusus bahasa Ende bba, dda, fa, gha, rra, pallawa, uraian tiap suku kata, editor gambar, serta kata-kata Ende. Tampilannya berwarna cokelat merah tenun ikat Lio, dengan ikatan daun lontar bertulis Lota di depan Gunung Kelimutu yang bergoyang mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Lota';src:url('fonts/Kelimutu-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:150%;unicode-range:U+25CC,U+1A00-1A1B,U+1A1E-1A1F,U+FE00}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Lota'")
s = s.replace('"Aksara Jawa"', '"Aksara Lota"')

# Palet cokelat merah tenun ikat Lio (pewarna mengkudu) dan daun lontar
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#f1e9df,#1a1311);--g1:light-dark(#d8bfae,#57382e);--g2:light-dark(#e2cfc1,#472d25);--g3:light-dark(#ebddd2,#38241e);--g4:light-dark(#f4ebe3,#2a1b16);\n'
       ' --aksen:light-dark(#7b3a2a,#e7a48f);\n'
       ' --lempeng-garis:light-dark(#3b2216,#f0dccb);--lempeng-isi:light-dark(#ecd9a8,#4d3b22);--kilau:light-dark(#ffffff,#f6e6cf);--bulan:light-dark(#faf4ee,#231916);--aksen-ink:light-dark(#ffffff,#1c0d08);\n'
       ' --kayu:light-dark(#7d4b2a,#8a5a35);--tali:light-dark(#7b3a2a,#e7a48f);--danau:light-dark(#9ccfc6,#2f5f5a);\n'
       ' --bg:light-dark(#fbf8f5,#120d0b);--card:light-dark(#ffffff,#1b1412);--ink:light-dark(#2b1a14,#f3e9e4);\n'
       ' --soft:light-dark(#76605a,#bca9a2);--line:light-dark(#ece1da,#34271f);--hover:light-dark(#f6eee9,#241a16);\n'
       ' --aks:light-dark(#2b1a14,#f6eee9);')
for a, b in [('#3a2717', '#2b1a14'), ('%233a2717', '%232b1a14'), ('#8b5a2b', '#7b3a2a'), ('#e0b787', '#e7a48f'),
             ('#6e4520', '#3b2216'), ('#f8f1e6', '#f9f3ee')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "lontar: ['#efe0b8', '#d6bd86']")
rep("sogan: ['#5a3518', '#26140a']", "ikat: ['#6e2f22', '#2a120c']")
s = s.replace("['#7b3a2a', 'soga']", "['#7b3a2a', 'cokelat ikat Lio']").replace("['#2b1a14', 'cokelat sogan']", "['#2b1a14', 'tinta gelap']")

# ---------------- Hero: ikatan daun lontar bertulis Lota di depan Gunung Kelimutu ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 70px}\n'
    '.lempeng-svg text{font-family:\'Aksara Lota\',sans-serif;fill:var(--lempeng-garis)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(96px,10vw,124px);height:calc(100% - clamp(220px,21vw,250px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:56px;right:-24px;height:190px;width:auto;max-width:none}')

# Tulisan di empat lembar lontar, dari atas ke bawah
BARIS = sj('Ende Lio sare pawe', 'Keli Mutu', 'Mahesa Muhammad Elba', 'Allah subhanahu wa taala')
DAUN_Y = [222, 318, 414, 510]          # garis tengah tiap lembar
X0, X1, TINGGI = 64, 460, 74
def daun(y, k):
    miring = (-1.2, .8, -.6, 1.1)[k]
    atas, bawah = y - TINGGI / 2, y + TINGGI / 2
    tepi = (f'M{X0 + 30},{atas} L{X1 - 30},{atas} C{X1 + 4},{atas + 4} {X1 + 4},{bawah - 4} {X1 - 30},{bawah} '
            f'L{X0 + 30},{bawah} C{X0 - 4},{bawah - 4} {X0 - 4},{atas + 4} {X0 + 30},{atas} Z')
    return (f'<g transform="rotate({miring} 262 {y})">'
            f'<path d="{tepi}" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.2"/>'
            f'<path d="M{X0 + 26},{atas + 12} L{X1 - 26},{atas + 12} M{X0 + 26},{bawah - 12} L{X1 - 26},{bawah - 12}" stroke="var(--lempeng-garis)" stroke-width="1" opacity=".28"/>'
            f'<circle cx="112" cy="{y}" r="6" fill="var(--hero)" stroke="var(--lempeng-garis)" stroke-width="1.6"/>'
            f'<circle cx="412" cy="{y}" r="6" fill="var(--hero)" stroke="var(--lempeng-garis)" stroke-width="1.6"/>'
            f'<text x="262" y="{y + 9}" text-anchor="middle" font-size="{(30, 34, 27, 26)[k]}">{BARIS[k]}</text></g>')
lembar = ''.join(daun(y, k) for k, y in enumerate(DAUN_Y))
klip = ''.join(f'<rect x="{X0 - 4}" y="{y - TINGGI / 2}" width="{X1 - X0 + 8}" height="{TINGGI}" rx="30"/>' for y in DAUN_Y)
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".7"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <clipPath id="daun-klip">{klip}</clipPath>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="380" r="236" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".45">
      <!-- Gunung Kelimutu dengan danau kawahnya, di belakang lontar -->
      <path d="M-30,790 C40,720 110,628 180,612 C220,604 240,616 268,612 C306,606 330,596 364,604 C430,618 500,720 560,790 Z" fill="var(--g3)"/>
      <ellipse cx="206" cy="634" rx="34" ry="8" fill="var(--danau)" opacity=".9"/>
      <ellipse cx="282" cy="628" rx="28" ry="6.5" fill="var(--danau)" opacity=".65"/>
      <ellipse cx="350" cy="638" rx="24" ry="6" fill="var(--g1)"/>
    </g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,170 C40,156 90,182 160,170 S280,156 340,170"/>
      <path d="M300,640 C360,626 410,654 470,640 S560,628 600,638"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Lota: empat lembar daun lontar diikat tali di antara dua papan kayu, digantung pada pasak.
           Tulisannya: "Ende Lio sare pawe" (semboyan Ende), "Keli Mutu" (gunung berdanau tiga di Ende),
           nama pembuat "Mahesa Muhammad Elba", dan nama Allah Subhanahu wa Ta'ala. -->
      <g id="lempeng" role="presentation">
        <circle cx="262" cy="62" r="9" fill="var(--kayu)" stroke="var(--lempeng-garis)" stroke-width="2"/>
        <path d="M112,152 L262,66 L412,152" fill="none" stroke="var(--tali)" stroke-width="3" stroke-linejoin="round"/>
        <path d="M112,152 L112,600 M412,152 L412,600" stroke="var(--tali)" stroke-width="3"/>
        <rect x="56" y="148" width="412" height="30" rx="8" fill="var(--kayu)" stroke="var(--lempeng-garis)" stroke-width="2.2"/>
        <path d="M80,163 L444,163" stroke="var(--lempeng-garis)" stroke-width="1" opacity=".35"/>
        {lembar}
        <g clip-path="url(#daun-klip)"><rect x="50" y="170" width="424" height="390" fill="url(#kilau)" opacity=".9"/></g>
        <rect x="56" y="554" width="412" height="30" rx="8" fill="var(--kayu)" stroke="var(--lempeng-garis)" stroke-width="2.2"/>
        <path d="M80,569 L444,569" stroke="var(--lempeng-garis)" stroke-width="1" opacity=".35"/>
        <!-- Ujung tali dengan uang kepeng -->
        <path d="M112,584 C108,616 118,636 112,662 M412,584 C416,616 406,636 412,662" fill="none" stroke="var(--tali)" stroke-width="3" stroke-linecap="round"/>
        <circle cx="112" cy="672" r="12" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2"/><rect x="108" y="668" width="8" height="8" fill="var(--hero)" stroke="var(--lempeng-garis)" stroke-width="1.2"/>
        <circle cx="412" cy="672" r="12" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2"/><rect x="408" y="668" width="8" height="8" fill="var(--hero)" stroke="var(--lempeng-garis)" stroke-width="1.2"/>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: ikatan lontar berayun dan berkilau mengikuti tetikus, kabut, gunung, dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik lontar: kilau menyapu lembar daun")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 620;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Lota Ende';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../lontara/" title="Alih aksara Lontara">Aksara Lontara</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Lota</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#kata">Kata Ende</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SEMBOYAN}</span> Aksara Ende</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Lota</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#kata">Kata Ende</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../lontara/">Aksara Lontara</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Aksara Ende dari pesisir Flores. <i>Lota</i> berarti daun lontar. Ketik dalam huruf Latin, aksara Lota langsung muncul, lengkap dengan tanda vokal, tanda pemati, dan huruf khusus bahasa Ende. <a href="#belum-unicode">Belum ada di Unicode</a>, jadi situs ini memakai kode aksara Lontara, kerabatnya.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const B=require(%s);console.log(JSON.stringify(B.analisis("Lota Ende").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Lota Ende di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Selamat datang di Ende.
Ende Lio sare pawe.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Kata acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan Lota yang disalin dari situs ini (atau teks aksara Lontara). Huruf tanpa tanda vokal dibaca a.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Lota tidak memakai pasangan. Konsonan tanpa vokal diberi <b>tanda pemati</b> <span class="aks">{C_PEMATI}</span>: <b>Pancasila</b> → <span class="aks">{C_PANCASILA}</span>. '
       f'<b>mb nd ngg</b> punya huruf sendiri: <b>mbupu</b> → <span class="aks">{C_MBUPU}</span>. '
       f'Huruf khusus Ende: ketik <b>bh</b> (ɓ), <b>dh</b> (ɗ), <b>gh</b> (ɣ), <b>rh</b> (r kedua), dan <b>f</b>: <b>bhadha</b> → <span class="aks">{C_BHADHA}</span>. '
       f'<b>e</b>, <b>é</b>, dan e pepet memakai tanda e, di depan huruf. Titik dan koma menjadi pallawa <span class="aks">᨞</span>, § menjadi tanda akhir bagian <span class="aks">᨟</span>. Beri petik untuk memisahkan, misalnya <b>n\'da</b>. Angka tetap 0–9.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Lota</span> <span class="aks hanya-maju" aria-hidden="true">{C_LOTA}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis Lota di aplikasi lain?</b> Teks yang disalin memakai kode aksara Lontara. Di perangkat lain tampil sebagai aksara Lontara, atau sebagai Lota bila font Kelimutu dipasang. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/Kelimutu-Regular.ttf" download>Unduh font Kelimutu</a>')
rep('title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung pasangan"', 'title="Seperti naskah lama: kata disambung tanpa spasi"')
rep('title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi pangkon"', 'title="Kata dipisah spasi agar mudah dibaca"')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Lota',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, KONS, VOKAL, KHUSUS, SENGAU, A, VIRAMA, PALLAWA, BAGIAN, NAMA_VOKAL } = window.AksaraLota;")
s = s.replace("'aksj-'", "'akslt-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Lota')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Lota';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Lota' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'end-Bugi' : 'end';\n    latin.lang = a === 'maju' ? 'end' : 'end-Bugi';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Ende', 'Kelimutu', 'Moni', 'Wolowaru', 'Nangapanda', 'Ndona', 'Detusoko', 'Maurole', 'Wologai', 'Pulau Ende'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(ambil('spasi') !== 'tidak');")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const NAMA_K = { ng: 'nga', ny: 'nya', ...SENGAU, ...Object.fromEntries(Object.entries(KHUSUS).map(([k, v]) => [k, v[0]])) };
  const DASAR = ['k', 'g', 'ng', 'p', 'b', 'm', 't', 'd', 'n', 'c', 'j', 'ny', 'y', 'r', 'l', 'w', 's', 'h'];
  $('g-wyanjana').innerHTML = DASAR.map(l => tile(KONS[l], NAMA_K[l] || l + 'a', '')).join('') + tile(A, 'a', 'huruf vokal');
  $('g-sengau').innerHTML = ['mb', 'nd', 'ngg'].map(l => tile(KONS[l], NAMA_K[l], 'gugus sengau', NAMA_K[l])).join('');
  $('g-serapan').innerHTML = ['bh', 'dh', 'f', 'gh', 'rh'].map(l => tile(KONS[l], NAMA_K[l], 'ketik ' + l + ' · ' + KHUSUS[l][1].split(',')[0], l + 'a')).join('');
  $('g-sandhangan').innerHTML = ['i', 'u', 'e', 'o'].map(v => tile(KONS.k + VOKAL[v], 'k' + v, NAMA_VOKAL[v].replace(/^tanda \S+ ?/, '').replace(/[()]/g, ''))).join('');
  $('g-akhir').innerHTML = tile(KONS.k + VIRAMA, 'k', 'tanda pemati') + tile(PALLAWA, '.', 'pallawa') + tile(BAGIAN, '§', 'akhir bagian');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin dengan kode aksara Lontara. Pasang font Kelimutu agar tampil sebagai Lota, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Kata-kata Ende (pengganti paribasan) ----------------
SEMBOYAN_DATA = [
    {'l': 'Ende Lio sare pawe', 'a': 'Semboyan Kabupaten Ende. Sare pawe kira-kira berarti baik dan indah.',
     's': 'Semboyan Ende'},
    {'l': 'Keli Mutu', 'a': 'Gunung di Kabupaten Ende dengan tiga danau kawah yang warnanya berubah-ubah. Keli berarti gunung dan mutu berarti mendidih.',
     's': 'Gunung Kelimutu'},
    {'l': "Sa'o ria", 'a': 'Rumah adat besar orang Lio, beratap ilalang tinggi dan curam, misalnya di kampung adat Wologai.',
     's': 'Rumah adat'},
    {'l': 'Gawi', 'a': 'Tarian adat Ende-Lio. Penarinya bergandengan tangan membentuk lingkaran dan menghentakkan kaki bersama.',
     's': 'Tarian'},
    {'l': 'Lawo', 'a': 'Sarung tenun ikat perempuan Ende-Lio. Sarung laki-lakinya disebut ragi.',
     's': 'Tenun ikat'},
    {'l': 'kapa, sura, basa', 'a': 'Kata serapan bahasa Ende yang dicatat van Suchtelen (1921): kapa (kapal), sura (surat), basa (bahasa).',
     's': 'Kata serapan'},
]
for k in SEMBOYAN_DATA:
    k['x'] = sj(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="end">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(SEMBOYAN_DATA))
SEMBOYAN_HTML = f'''<section class="kt" id="kata"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{SEMBOYAN}</span> Ende Lio</p>
    <h2>Kata-kata Ende</h2>
    <p class="isi">Semboyan, gunung, rumah adat, tarian, tenun, dan kata serapan bahasa Ende, ditulis dalam aksara Lota. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', SEMBOYAN_HTML)

SEMBOYAN_CSS = '''
/* Kata-kata Ende */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.8;color:var(--aks);margin:0;overflow-wrap:anywhere}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', SEMBOYAN_CSS + '\n/* Arah & uraian */')

SEMBOYAN_JS = '''<script>
{
  // Kata-kata Ende: tulis ke alat atau jadikan gambar
  const { alihAksara } = window.AksaraLota;
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => { f.querySelector('.aks').textContent = alihAksara(DATA[f.dataset.i], { spasi }); });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kata acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in SEMBOYAN_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', SEMBOYAN_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan tanda Lota</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Bentuk huruf dari font LotaEnde karya Ridwan Maulana (Writing Tradition Project). Kodenya kode Unicode Bugis (Lontara), karena Lota belum ada di Unicode.</p>
  </div>
  <h3>Huruf <span class="aks" aria-hidden="true">{HURUF_A}</span><small>18 huruf dasar yang berbunyi a, ditambah huruf a untuk vokal di awal suku kata</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Huruf gugus sengau <span class="aks" aria-hidden="true">{SENGAU_A}</span><small>mba, nda, dan ngga ditulis dengan satu huruf</small></h3>
  <div class="grid" id="g-sengau"></div>
  <h3>Huruf khusus bahasa Ende <span class="aks" aria-hidden="true">{KHUSUS_A}</span><small>bunyi yang tidak ada dalam aksara Bugis</small></h3>
  <div class="grid" id="g-serapan"></div>
  <h3>Tanda vokal <span class="aks" aria-hidden="true">{TANDA_A}</span><small>i di atas, u di bawah, e di depan, o di belakang</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Tanda pemati dan tanda baca <span class="aks" aria-hidden="true">{AKHIR_A}</span><small>pemati vokal, pallawa, dan akhir bagian</small></h3>
  <div class="grid" id="g-akhir"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: A. Pandey, <a href="https://www.unicode.org/L2/L2016/16076-ende.pdf">Representing Lota Ende in Unicode</a> (L2/16-076, 2016); '
               'B. C. C. M. M. van Suchtelen, <i>Endeh (Flores)</i> (1921); '
               'M. M. Banda, <i>Lota Characters in Ende, Flores</i> (2014).')
FAQ = [
    ('Apa itu aksara Lota?',
     'Lota, atau Lota Ende, adalah aksara tradisional untuk menulis bahasa Ende di Kabupaten Ende, Pulau Flores, Nusa Tenggara Timur. Lota berarti daun lontar, tempat aksara ini dulu digoreskan. Lota berasal dari aksara Bugis (Lontara) yang dibawa lewat hubungan dagang dengan Sulawesi Selatan dan Bima, lalu ditambah huruf untuk bunyi khas bahasa Ende. Menurut van Suchtelen (1921), aksara ini dikenal penduduk pesisir kota Ende, Pulau Ende, Barai, Nuamba, dan Nangapanda. Sekarang pembacanya tinggal sedikit, sehingga Lota termasuk aksara yang terancam punah.',
     'Lota, atau Lota Ende, adalah aksara tradisional untuk menulis bahasa Ende di Kabupaten Ende, Pulau Flores, Nusa Tenggara Timur. <i>Lota</i> berarti daun lontar, tempat aksara ini dulu digoreskan. Lota berasal dari aksara Bugis (<a href="../lontara/">Lontara</a>) yang dibawa lewat hubungan dagang dengan Sulawesi Selatan dan <a href="../bima/">Bima</a>, lalu ditambah huruf untuk bunyi khas bahasa Ende. Menurut van Suchtelen (1921), aksara ini dikenal penduduk pesisir kota Ende, Pulau Ende, Barai, Nuamba, dan Nangapanda. Sekarang pembacanya tinggal sedikit, sehingga Lota termasuk aksara yang terancam punah.'),
    ('Kenapa Lota belum ada di Unicode?',
     'Unicode adalah standar huruf komputer. Pandey (2016, L2/16-076) menjelaskan bahwa Lota adalah perluasan aksara Bugis dan mengusulkan huruf khususnya dimasukkan ke blok Buginese Extensions, tetapi usulan resminya belum disetujui. Karena itu situs ini menulis Lota dengan kode Unicode Bugis (Lontara). Huruf yang sama atau hanya beda bentuk memakai kode Bugis-nya, mba, nda, dan ngga memakai huruf gugus sengau Bugis, tanda pemati memakai kode tanda pepet Bugis yang tidak dipakai bahasa Ende, dan huruf khusus memakai huruf dasar ditambah pemilih variasi (variation selector), sehingga di tempat lain tetap terbaca sebagai huruf dasarnya. Font Kelimutu buatan situs ini menampilkan semuanya dengan bentuk Lota. Teks yang disalin ke tempat lain tampil sebagai aksara Lontara.',
     'Unicode adalah standar huruf komputer. Pandey (2016, L2/16-076) menjelaskan bahwa Lota adalah perluasan aksara Bugis dan mengusulkan huruf khususnya dimasukkan ke blok <i>Buginese Extensions</i>, tetapi usulan resminya belum disetujui. Karena itu situs ini menulis Lota dengan <b>kode Unicode Bugis (Lontara)</b>. Huruf yang sama atau hanya beda bentuk memakai kode Bugis-nya, <b>mba, nda, ngga</b> memakai huruf gugus sengau Bugis, <b>tanda pemati</b> memakai kode tanda pepet Bugis yang tidak dipakai bahasa Ende, dan <b>huruf khusus</b> memakai huruf dasar ditambah pemilih variasi (<i>variation selector</i>), sehingga di tempat lain tetap terbaca sebagai huruf dasarnya, misalnya bba sebagai ba. Font <b>Kelimutu</b> buatan situs ini menampilkan semuanya dengan bentuk Lota. Teks yang disalin ke tempat lain tampil sebagai aksara Lontara. Untuk dibagikan dengan bentuk Lota, jadikan gambar dengan <a href="#gambar">editor gambar</a>, atau <a href="fonts/Kelimutu-Regular.ttf" download>unduh font Kelimutu</a>.<br><small>' + SUMBER_HTML + '</small>'),
    ('Bagaimana cara mengubah tulisan Latin ke Lota?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Lota langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya mu pada Kelimutu = ma + tanda u. Untuk arah sebaliknya, pilih Aksara → Latin.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Lota langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya <i>mu</i> pada <i>Kelimutu</i> {A_(C_KELIMUTU)} = ma + tanda u. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Bagaimana tanda vokal dan tanda pemati ditulis?',
     'Setiap huruf Lota berbunyi a. Tanda i berupa titik di atas huruf, tanda u titik di bawah, tanda e berupa kait kecil di depan huruf, dan tanda o berupa siku di belakang huruf; e, é, dan e pepet memakai tanda yang sama. Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal, misalnya ia dan sa\'o. Bahasa Ende hampir selalu bersuku kata terbuka, jadi tanda pemati, berupa topi kecil di atas huruf, terutama dipakai untuk kata serapan, misalnya Pancasila.',
     f'Setiap huruf Lota berbunyi a. Tanda <b>i</b> berupa titik di atas huruf, tanda <b>u</b> titik di bawah, tanda <b>e</b> berupa kait kecil di depan huruf, dan tanda <b>o</b> berupa siku di belakang huruf; e, é, dan e pepet memakai tanda yang sama. Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal: <i>ia</i> {A_(C_IA)}, <i>sa\'o</i> {A_(C_SAO)}. Bahasa Ende hampir selalu bersuku kata terbuka, jadi <b>tanda pemati</b>, berupa topi kecil di atas huruf, terutama dipakai untuk kata serapan: <i>Pancasila</i> {A_(C_PANCASILA)}.'),
    ('Apa saja huruf khusus bahasa Ende?',
     'Bahasa Ende punya bunyi yang tidak ada dalam aksara Bugis. Lota menulisnya dengan huruf sendiri: bba (ɓ, b letup ke dalam), dda (ɗ, d letup ke dalam), fa, gha (ɣ, ditulis ghr oleh van Suchtelen), dan rra (r kedua). Di alat ini, ketik bh, dh, f, gh, dan rh, misalnya bhadha. Gugus sengau mba, nda, dan ngga juga ditulis dengan satu huruf, misalnya mbupu dan Ndao; beri petik bila n dan d harus terpisah, misalnya n\'da.',
     f'Bahasa Ende punya bunyi yang tidak ada dalam aksara Bugis. Lota menulisnya dengan huruf sendiri: <b>bba</b> (ɓ, b letup ke dalam), <b>dda</b> (ɗ, d letup ke dalam), <b>fa</b>, <b>gha</b> (ɣ, ditulis <i>ghr</i> oleh van Suchtelen), dan <b>rra</b> (r kedua). Di alat ini, ketik <b>bh, dh, f, gh, rh</b>: <i>bhadha</i> {A_(C_BHADHA)}. Gugus sengau <b>mba, nda, ngga</b> juga ditulis dengan satu huruf: <i>mbupu</i> {A_(C_MBUPU)}, <i>Ndao</i> {A_(C_NDAO)}; beri petik bila n dan d harus terpisah, misalnya <i>n\'da</i>. Lihat semuanya di <a href="#huruf">daftar huruf</a>.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Font Kelimutu adalah turunan font LotaEnde karya Ridwan Maulana (Writing Tradition Project), dipindah ke kode Unicode Bugis (Lontara) dan diberi jangkar tanda vokal oleh Mahesa Muhammad Elba. Bentuk huruf bisa berbeda antarnaskah dan antarpenulis; van Suchtelen (1921: 223) dan Banda (2014) mencatat beberapa bentuk lain. Jadi bentuk di sini adalah salah satu versi. Nama font diambil dari Gunung Kelimutu di Kabupaten Ende. Font ini berlisensi SIL Open Font License 1.1.',
     'Font <b>Kelimutu</b> adalah turunan font <b>LotaEnde</b> karya Ridwan Maulana (<a href="https://bit.ly/Font_MenulisTradisi" rel="noopener">Writing Tradition Project</a>), dipindah ke kode Unicode Bugis (Lontara) dan diberi jangkar tanda vokal oleh Mahesa Muhammad Elba. Bentuk huruf bisa berbeda antarnaskah dan antarpenulis; van Suchtelen (1921: 223) dan Banda (2014) mencatat beberapa bentuk lain. Jadi bentuk di sini adalah salah satu versi. Nama font diambil dari Gunung Kelimutu di Kabupaten Ende. Font ini berlisensi SIL Open Font License 1.1.'),
    ('Apakah Lota punya angka dan tanda baca?',
     'Lota tidak punya angka sendiri, jadi angka di alat ini tetap 0–9. Titik, koma, dan tanda baca sejenis ditulis dengan pallawa, dan § menjadi tanda akhir bagian.',
     f'Lota tidak punya angka sendiri, jadi angka di alat ini tetap 0–9. Titik, koma, dan tanda baca sejenis ditulis dengan <b>pallawa</b> {A_("᨞")}, dan § menjadi <b>tanda akhir bagian</b> {A_("᨟")}.'),
    ('Apakah alih aksara Lota ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Lota ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, Lontara, Burung, Jawi, Minangkabau, Pallawa, Incung, Bima, Kanayatn, Bilang-bilang, Satera Jontal, dan Sunda Kuno, serta font Sunda Pasangan, Tambo Alam, Yupa, Sangaji Kai, Adil Talino, dan Pakuan.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../minang/">Minangkabau</a>, <a href="../pallawa/">Pallawa</a>, <a href="../incung/">Incung</a>, <a href="../bima/">Bima</a>, <a href="../kanayatn/">Kanayatn</a>, <a href="../bilang/">Bilang-bilang</a>, <a href="../sumbawa/">Satera Jontal</a>, dan <a href="../sunda-kuno/">Sunda Kuno</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Lota</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/lota/'; node['image'] = 'https://aksara.terus.in/lota/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/lota/#aplikasi'; node['name'] = 'Alih Aksara Lota'
        node['url'] = 'https://aksara.terus.in/lota/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/lota/og.png'
        node['featureList'] = ['Alih aksara Latin ke Lota (aksara Ende)', 'Alih aksara Lota ke Latin', 'Tanda vokal dan tanda pemati',
                               'Huruf gugus sengau mba, nda, ngga', 'Huruf khusus bahasa Ende bba, dda, fa, gha, rra', 'Uraian tiap suku kata', 'Editor gambar Lota', 'Kata-kata Ende', 'Font Kelimutu']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/lota/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Lota di halaman ini ditampilkan dengan font <a href="fonts/Kelimutu-Regular.ttf" download>Kelimutu</a> (turunan font LotaEnde karya Ridwan Maulana, SIL Open Font License 1.1) dengan kode Unicode Bugis (Lontara).\n    Ingin menulis aksara lain? Buka alih aksara <a href="../lontara/">Lontara</a>, <a href="../bima/">Bima</a>, <a href="../sumbawa/">Satera Jontal</a>, <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../minang/">Minangkabau</a>, <a href="../pallawa/">Pallawa</a>, <a href="../incung/">Incung</a>, <a href="../kanayatn/">Kanayatn</a>, <a href="../bilang/">Bilang-bilang</a>, <a href="../sunda-kuno/">Sunda Kuno</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Kelimutu, turunan font LotaEnde © 2023 Ridwan Maulana (Writing Tradition Project), modifikasi © 2026 Mahesa Muhammad Elba, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Lota%2C%20aksara%20Ende')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Flota%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraLota')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Di WhatsApp atau Instagram, teks yang disalin tampil sebagai aksara Lontara atau kotak-kotak. Agar tetap berbentuk Lota,')
rep('Agar tetap berbentuk Lota, Jadikan gambar saja:', 'Agar tetap berbentuk Lota, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraLota.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Ende', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Keli Mutu',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Ende Lio\\nsare pawe', jenis: 'dua', ukuran: 96, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = 'ᨀᨁᨂᨃᨄᨅᨆᨇᨈᨉᨊᨋᨌᨍᨎᨐᨑᨒᨓᨔᨕᨖ';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Lota di aksara.terus.in/lota';")
rep("document.fonts.load('400 100px \"Aksara Lota\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Lota\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Lota\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Lota\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Lota').replace('alih aksara Jawa ini', 'alih aksara Lota ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/lota')
s = s.replace('aksara Jawa', 'aksara Lota').replace('Aksara Jawa', 'Aksara Lota')
s = s.replace('aksara Lota <a href="../jawa/">', 'aksara <a href="../jawa/">')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor: konsonan bertanda pemati menempel ke suku kata sebelumnya
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /\\u1A1B/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian semboyan */')
sisa = re.findall('[ꦀ-꧎꧐-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'lota', '#2b1a14')
rep('.lead{', '.lead a{color:var(--aksen)}\n.lead{')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

# Tautan ke halaman Belajar
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<a href="#tanya">Tanya jawab</a><a class="ganti-basa"', '<a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa"')
rep('Klik huruf untuk menambahkannya ke kotak Latin.</p>', 'Klik huruf untuk menambahkannya ke kotak Latin.</p>' + '\n    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">4 pelajaran aksara Lota</a>, lengkap dengan latihan.</p>')
s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
