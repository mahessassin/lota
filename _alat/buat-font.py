# Membuat font "Kelimutu": huruf Lota (aksara Ende, Flores) pada kode Unicode Bugis/Lontara (U+1A00–U+1A1F).
# Lota belum ada di Unicode. Pandey (2016, L2/16-076 "Representing Lota Ende in Unicode") menjelaskan bahwa aksara ini
# perluasan Bugis: sebagian huruf sama, sebagian beda bentuk, ditambah beberapa huruf khusus bahasa Ende dan tanda pemati.
# Maka:
#   - huruf yang sama atau hanya beda bentuk memakai kode Bugis-nya; sa (U+1A14) digambar sebagai garis miring Ende
#     dan ha (U+1A16) sebagai lengkung seperti angka 6;
#   - huruf gugus sengau mba, nda, ngga memakai huruf gugus sengau Bugis: MPA (U+1A07), NRA (U+1A0B), NGKA (U+1A03);
#   - tanda pemati memakai U+1A1B (tanda pepet Bugis, tidak dipakai di Ende), sama seperti font Sangaji Kai dan Lawas;
#   - huruf khusus memakai huruf dasar + pemilih variasi (variation selector, tabel cmap format 14), sehingga di tempat
#     lain tetap terbaca sebagai huruf dasarnya:
#       ba+FE00 = bba (ɓ)   da+FE00 = dda (ɗ)   pa+FE00 = fa   ga+FE00 = gha (ɣ)   ra+FE00 = rra (r kedua)
#       ha+FE00 = hha (ɦ)
# Bentuk huruf mengikuti tabel van Suchtelen (1921: 223) yang dimuat dalam L2/16-076, digambar ulang dengan goresan
# bulat seperti tulisan kuas. Nama font dari Kelimutu, gunung berdanau tiga di Kabupaten Ende.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, psMat, math

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 42
H = 300              # tinggi badan huruf
SISI = 40

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'Kelimutu-Regular', 'Kelimutu', 'Kelimutu Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.1'
f.em = 1000
f.ascent, f.descent = 850, 250
f.os2_winascent, f.os2_windescent = 950, 350
f.hhea_ascent, f.hhea_descent = 950, -350
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 850, -250, 0
SKRIP = (('DFLT', ('dflt',)), ('bugi', ('dflt',)), ('java', ('dflt',)))


def C(x1, y1, x2, y2, x, y):
    return ('c', x1, y1, x2, y2, x, y)


def bulat(x, y, rx, ry=None):
    """Elips sebagai jalur tertutup (untuk digores)."""
    ry = ry or rx
    k = 0.5523
    return [(x, y + ry), C(x + k * rx, y + ry, x + rx, y + k * ry, x + rx, y), C(x + rx, y - k * ry, x + k * rx, y - ry, x, y - ry),
            C(x - k * rx, y - ry, x - rx, y - k * ry, x - rx, y), C(x - rx, y + k * ry, x - k * rx, y + ry, x, y + ry)]


def gambar(g, jalur, tebal=TEBAL, titik_=(), tutup=()):
    lapis = fontforge.layer()
    for k, gores in enumerate(jalur):
        c = fontforge.contour()
        c.moveTo(*gores[0])
        for t in gores[1:]:
            if t[0] == 'c': c.cubicTo((t[1], t[2]), (t[3], t[4]), (t[5], t[6]))
            else: c.lineTo(*t)
        if k in tutup: c.closed = True
        lapis += c
    if jalur:
        lapis = lapis.stroke('circular', tebal, 'round', 'round')
    for x, y, r in titik_:
        k = r * 0.5523
        c = fontforge.contour()
        c.moveTo(x, y + r)
        c.cubicTo((x + k, y + r), (x + r, y + k), (x + r, y)); c.cubicTo((x + r, y - k), (x + k, y - r), (x, y - r))
        c.cubicTo((x - k, y - r), (x - r, y - k), (x - r, y)); c.cubicTo((x - r, y + k), (x - k, y + r), (x, y + r))
        c.closed = True
        lapis += c
    g.layers['Fore'] = g.layers['Fore'] + lapis
    g.removeOverlap()


T = 30   # jari-jari titik
GELOMBANG = [(0, 80), (80, 220), (165, 80), (250, 220)]                 # zigzag rebah: pa, ga, ngga, la
M_ = [(0, 50), (75, 250), (150, 110), (225, 250), (300, 50)]           # bentuk M: wa, a
BELAH = [(0, 150), (80, 250), (160, 150), (80, 50), (0, 150)]          # belah ketupat
KONS = {
    # nama: (kode, variasi, jalur, titik, kontur tertutup)
    'ka':   (0x1A00, None, [[(0, 60), (210, 155)], [(25, 160), (235, 255)]], (), ()),
    'ga':   (0x1A01, None, [GELOMBANG], [(165, 205, T * .85)], ()),
    'nga':  (0x1A02, None, [[(0, 50), (110, 150), (220, 50)], [(110, 150), (110, 260)]], (), ()),
    'ngga': (0x1A03, None, [GELOMBANG], [(80, 108, T * .85)], ()),
    'pa':   (0x1A04, None, [GELOMBANG], (), ()),
    'ba':   (0x1A05, None, [[(0, 50), (110, 150), (220, 50)], [(110, 150), (100, 250), (200, 250), (205, 195)]], (), ()),
    'ma':   (0x1A06, None, [[(0, 250), (105, 50), (210, 250)]], (), ()),
    'mba':  (0x1A07, None, [[(120, 40), (120, 175)], [(0, 175), C(25, 260, 100, 260, 120, 175)], [(120, 175), C(140, 260, 215, 260, 240, 175)]], (), ()),
    'ta':   (0x1A08, None, [[(0, 50), (115, 250), (230, 50)]], (), ()),
    'da':   (0x1A09, None, [[(0, 250), (105, 50), (210, 250)]], [(105, 200, T)], ()),
    'na':   (0x1A0A, None, [[(0, 50), (115, 250), (230, 50)]], [(115, 100, T)], ()),
    'nda':  (0x1A0B, None, [[(0, 215), C(40, 140, 180, 140, 220, 215)], [(0, 125), C(40, 50, 180, 50, 220, 125)]], (), ()),
    'ca':   (0x1A0C, None, [[(0, 250), (60, 175), (120, 250), (180, 175), (240, 250)], [(0, 50), (60, 125), (120, 50), (180, 125), (240, 50)]], (), ()),
    'ja':   (0x1A0D, None, [[(0, 190), (130, 190), C(235, 195, 240, 60, 140, 65)]], (), ()),
    'nya':  (0x1A0E, None, [[(0, 185), (60, 260), (120, 185), (180, 260), (240, 185)], [(0, 115), (60, 40), (120, 115), (180, 40), (240, 115)]], (), ()),
    'ya':   (0x1A10, None, [[(0, 50), (200, 250)]], [(45, 200, T * .85), (155, 100, T * .85)], ()),
    'ra':   (0x1A11, None, [[(0, 50), (110, 150), (220, 50)], [(30, 155), (110, 245), (190, 155)]], (), ()),
    'la':   (0x1A12, None, [GELOMBANG + [(310, 150)]], (), ()),
    'wa':   (0x1A13, None, [M_], (), ()),
    'sa':   (0x1A14, None, [[(0, 50), (130, 250)]], (), ()),
    'a':    (0x1A15, None, [M_], [(218, 92, T * .85)], ()),
    'ha':   (0x1A16, None, [[(150, 255), C(60, 240, 0, 170, 15, 105), C(30, 30, 175, 30, 175, 105), C(175, 175, 70, 180, 35, 120)]], (), ()),
    # Huruf khusus bahasa Ende (huruf dasar + pemilih variasi)
    'bba':  (0x1A05, 0xFE00, [[(0, 175), C(15, 255, 105, 255, 115, 175), C(120, 90, 150, 45, 205, 45), C(260, 45, 290, 85, 290, 150)]], (), ()),
    'dda':  (0x1A09, 0xFE00, [[(55, 205), C(0, 195, 0, 105, 60, 105), C(110, 105, 130, 195, 190, 195), C(250, 195, 250, 105, 195, 95)]], (), ()),
    'fa':   (0x1A04, 0xFE00, [[(0, 190), C(30, 100, 110, 85, 165, 125)], bulat(215, 145, 50, 55)], (), (1,)),
    'gha':  (0x1A01, 0xFE00, [[(0, 150), (115, 150)], [(110, 250), (215, 250), (150, 165), C(255, 170, 255, 40, 125, 50)]], (), ()),
    'rra':  (0x1A11, 0xFE00, [[(0, 165), (60, 240), (130, 165), (200, 240), (250, 200)], [(0, 60), (60, 135), (130, 60), (200, 135), (250, 95)]], (), ()),
    'hha':  (0x1A16, 0xFE00, [BELAH], [(80, 150, T * .8)], (0,)),
}


def huruf(nama, kode, vs, jalur, titik_, tutup):
    g = f.createChar(kode if vs is None else -1, 'lt-' + nama)
    if vs is not None:
        g.altuni = ((kode, vs, 0),)
    gambar(g, jalur, titik_=titik_, tutup=tutup)
    x0, y0, x1, y1 = g.boundingBox()
    g.transform(psMat.translate(SISI - x0, 0))
    g.width = int(x1 - x0 + 2 * SISI)
    cx = g.width / 2
    g.addAnchorPoint('atas', 'base', cx, max(y1, H) + 50)
    g.addAnchorPoint('bawah', 'base', cx, min(y0, 0) - 50)
    g.glyphclass = 'baseglyph'
    return g


f.addLookup('jangkar-atas', 'gpos_mark2base', (), (('mark', SKRIP),))
f.addLookupSubtable('jangkar-atas', 'jangkar-atas-1')
f.addAnchorClass('jangkar-atas-1', 'atas')
f.addLookup('jangkar-bawah', 'gpos_mark2base', (), (('mark', SKRIP),), 'jangkar-atas')
f.addLookupSubtable('jangkar-bawah', 'jangkar-bawah-1')
f.addAnchorClass('jangkar-bawah-1', 'bawah')

for nama, (kode, vs, jalur, titik_, tutup) in KONS.items():
    huruf(nama, kode, vs, jalur, titik_, tutup)


# ---------------- Tanda ----------------
def tanda(kode, nama, jangkar, jalur, titik_=(), tebal=TEBAL * 0.8):
    g = f.createChar(kode, nama)
    gambar(g, jalur, tebal=tebal, titik_=titik_)
    g.width = 0
    g.glyphclass = 'mark'
    g.addAnchorPoint(jangkar, 'mark', 0, 0)
    return g

def berjarak(kode, nama, jalur, titik_=(), tebal=TEBAL, sisi=24):
    g = f.createChar(kode, nama)
    gambar(g, jalur, tebal=tebal, titik_=titik_)
    x0, y0, x1, y1 = g.boundingBox()
    g.transform(psMat.translate(sisi - x0, 0))
    g.width = int(x1 - x0 + 2 * sisi)
    g.glyphclass = 'baseglyph'
    g.addAnchorPoint('atas', 'base', g.width / 2, H + 50)
    g.addAnchorPoint('bawah', 'base', g.width / 2, -50)
    return g

tanda(0x1A17, 'vokal-i', 'atas', [], titik_=[(0, 34, 30)])                              # i: titik di atas
tanda(0x1A18, 'vokal-u', 'bawah', [], titik_=[(0, -34, 30)])                            # u: titik di bawah
berjarak(0x1A19, 'vokal-e', [[(0, 110), (40, 215), (85, 165)]], tebal=TEBAL * .85)     # e: caret berekor di depan huruf
berjarak(0x1A1A, 'vokal-o', [[(0, 225), (65, 225), (65, 95)]], tebal=TEBAL * .85)      # o: siku di belakang huruf
tanda(0x1A1B, 'pemati', 'atas', [[(-42, 12), (0, 62), (42, 12)]], tebal=TEBAL * 0.6)    # pemati vokal: topi (^) di atas
berjarak(0x1A1E, 'pallawa', [], titik_=[(0, 70, T), (60, 70, T), (30, 140, T)], sisi=40)   # pallawa: tiga titik
berjarak(0x1A1F, 'akhir-bagian', [BELAH, [(80, 290), (80, 10)]], tebal=TEBAL * 0.7, sisi=40)

# Lingkaran putus-putus untuk menampilkan tanda sendirian
g = f.createChar(0x25CC, 'uni25CC')
gambar(g, [], titik_=[(200 + 110 * math.cos(t * 0.5236), 150 + 110 * math.sin(t * 0.5236), 15) for t in range(12)])
g.width = 400; g.glyphclass = 'baseglyph'
g.addAnchorPoint('atas', 'base', 200, H + 50); g.addAnchorPoint('bawah', 'base', 200, -50)

for kode, lebar in [(0x20, 280), (0xA0, 280), (0x200B, 0), (0x200C, 0), (0x200D, 0), (0xFE00, 0)]:
    g = f.createChar(kode); g.width = lebar

# Perbesar semua huruf 1,4 kali agar sebanding dengan tinggi huruf Latin
f.selection.all(); f.transform(psMat.scale(1.4))
for kode in (0x20, 0xA0):
    f.createChar(kode).width = 280
f.selection.all(); f.round(); f.canonicalContours(); f.canonicalStart()
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
for ext in ('woff2', 'ttf'):
    f.generate(os.path.join(AKAR, 'fonts', 'Kelimutu-Regular.' + ext))
print('font selesai', len([g for g in f.glyphs()]))
