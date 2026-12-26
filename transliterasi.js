/*!
 * Alih aksara Lota: mesin alih aksara Latin ⇄ Lota (aksara Ende, Flores)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/lota
 */
// Lota belum ada di Unicode. Menurut Pandey (2016, L2/16-076) aksara ini perluasan aksara Bugis, jadi situs ini
// menulisnya dengan kode Unicode Bugis/Lontara (U+1A00–U+1A1F) dan font Kelimutu menampilkannya dengan bentuk Lota.
// - Huruf gugus sengau mba, nda, ngga memakai huruf gugus sengau Bugis MPA, NRA, NGKA.
// - Tanda pemati memakai kode tanda pepet Bugis (U+1A1B).
// - Huruf khusus Ende memakai huruf dasar + pemilih variasi: bba (ɓ) = ba+FE00, dda (ɗ) = da+FE00, fa = pa+FE00,
//   gha (ɣ) = ga+FE00, rra = ra+FE00, hha (ɦ) = ha+FE00.
// Struktur: huruf dasar berbunyi a; tanda vokal i (atas), u (bawah), e (depan), o (belakang). e, é, dan e pepet
// memakai tanda yang sama. Tidak ada pasangan: konsonan tanpa vokal diberi tanda pemati. Vokal di awal suku kata
// memakai huruf a + tanda vokal. Titik, koma, dan sejenisnya menjadi pallawa ᨞; § = tanda akhir bagian.
(function (root) {
  const VS1 = '\uFE00';
  const KONS = {
    k: 'ᨀ', g: 'ᨁ', ng: 'ᨂ', ngg: 'ᨃ', p: 'ᨄ', b: 'ᨅ', m: 'ᨆ', mb: 'ᨇ', t: 'ᨈ', d: 'ᨉ', n: 'ᨊ', nd: 'ᨋ',
    c: 'ᨌ', j: 'ᨍ', ny: 'ᨎ', y: 'ᨐ', r: 'ᨑ', l: 'ᨒ', w: 'ᨓ', s: 'ᨔ', h: 'ᨖ',
    bh: 'ᨅ' + VS1, dh: 'ᨉ' + VS1, f: 'ᨄ' + VS1, gh: 'ᨁ' + VS1, rh: 'ᨑ' + VS1, hh: 'ᨖ' + VS1
  };
  // Huruf khusus bahasa Ende: [nama, bunyi]
  const KHUSUS = { bh: ['bba', 'ɓ, b letup ke dalam'], dh: ['dda', 'ɗ, d letup ke dalam'], f: ['fa', 'f, juga v'], gh: ['gha', 'ɣ, g berdesis (ghr)'], rh: ['rra', 'r kedua'], hh: ['hha', 'ɦ, h bersuara'] };
  const SENGAU = { mb: 'mba', nd: 'nda', ngg: 'ngga' };
  const A = 'ᨕ', VIRAMA = 'ᨛ', PALLAWA = '᨞', BAGIAN = '᨟';
  const VOKAL = { i: 'ᨗ', u: 'ᨘ', e: 'ᨙ', 'é': 'ᨙ', o: 'ᨚ', a: '' };
  const AKHIR = {};
  const NAMA_VOKAL = { i: 'tanda i (titik di atas)', u: 'tanda u (titik di bawah)', e: 'tanda e (di depan)', 'é': 'tanda e (di depan)', o: 'tanda o (di belakang)' };
  const NAMA_AKHIR = {};
  const NAMA_KONS = { ng: 'nga', ny: 'nya', ...SENGAU, ...Object.fromEntries(Object.entries(KHUSUS).map(([k, v]) => [k, v[0]])) };
  const namaKons = x => NAMA_KONS[x] || x + 'a';

  const TOKEN = /\^|ngg|ng|ny|mb|nd|bh|dh|gh|rh|hh|[aiueéo]|[bcdfghjklmnpqrstvwxyz]|[0-9]+|§|[.,;:!?]+|[\s\S]/g;
  const isV = x => x in VOKAL;
  const isK = x => x in KONS;

  function siapkan(teks) {
    return String(teks).normalize('NFC').toLowerCase()
      .replace(/(?<=^|[\s\p{L}'^])\.e/gu, 'é')
      .replace(/ɓ/g, 'bh').replace(/ɗ/g, 'dh').replace(/ɣ/g, 'gh').replace(/ɦ/g, 'hh').replace(/ŋ/g, 'ng').replace(/ɲ/g, 'ny')
      .replace(/[èêēëĕə]/g, 'e').replace(/[ôō]/g, 'o').replace(/[āàâ]/g, 'a').replace(/[īìî]/g, 'i').replace(/[ūùû]/g, 'u')
      .replace(/[’‘`ʔ]/g, "'")
      .replace(/x/g, 'ks').replace(/v/g, 'f').replace(/q/g, 'k').replace(/z/g, 'j');
  }
  const latinRapi = t => t.replace(/[\^§]/g, '');

  // Memecah teks menjadi suku kata aksara: [{a: aksara, l: bacaan Latin, k: keterangan}]
  function analisisInti(teks, { spasi = true } = {}) {
    let t = siapkan(teks).match(TOKEN) || [];
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === ' ' || x === '-'));
    const seg = [];
    let cur = null, mati = false, sesudahVokal = false;
    const baru = (a, l, k) => { cur = { a, l, k: [k] }; seg.push(cur); };
    const tambah = (a, l, k) => { cur.a += a; cur.l += l; if (k) cur.k.push(k); };
    const tutup = () => { if (mati) { tambah(VIRAMA, '', 'tanda pemati'); mati = false; } };
    const namaHuruf = x => x in KHUSUS ? `huruf khusus ${namaKons(x)} (${KHUSUS[x][1]})` : x in SENGAU ? `huruf sengau ${namaKons(x)}` : namaKons(x);

    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];
      if (x === '^') continue;

      if (isV(x)) {
        if (mati) {
          tambah(VOKAL[x], x, VOKAL[x] ? NAMA_VOKAL[x] : '');
          mati = false;
        } else {
          baru(A + VOKAL[x], x, x === 'a' ? 'huruf a' : `huruf a + ${NAMA_VOKAL[x]}`);
        }
        sesudahVokal = true;
        continue;
      }

      if (isK(x)) {
        if (sesudahVokal && cur && !isV(lanjut)) {                          // konsonan akhir suku kata
          tambah(KONS[x] + VIRAMA, x, `${namaHuruf(x)} mati + tanda pemati`);
          sesudahVokal = false;
          continue;
        }
        if (mati) tutup();
        baru(KONS[x], x, namaHuruf(x));
        mati = true; sesudahVokal = false;
        continue;
      }

      tutup();
      sesudahVokal = false;
      if (x === "'") continue;
      if (x === '§') seg.push({ a: BAGIAN, l: '§', k: ['tanda akhir bagian'] });
      else if (/^[.,;:!?]+$/.test(x)) seg.push({ a: PALLAWA, l: x, k: ['pallawa (tanda baca)'] });
      else seg.push({ a: x, l: x, k: /^[0-9]+$/.test(x) ? ['angka (Lota tidak punya angka sendiri)'] : [] });
      cur = null;
    }
    tutup();
    return seg.map(s => ({ a: s.a, l: s.l, k: s.k.filter(Boolean).join(' + ') }));
  }

  // Tulis sesuai ucapan (pilihan, bawaannya mati): dua vokal yang bertemu disambung bunyi peluncur seperti
  // ucapannya: i/é + vokal disisipi y (setiap → setiyap, siapa → siyapa), u/o + vokal disisipi w
  // (keluarga → keluwarga, doa → dowa). Pilihan diatur dengan aturUcapan(true) atau opsi { ucapan: true }.
  let ucapanAktif = false;
  const aturUcapan = v => (ucapanAktif = !!v);
  function sesuaiUcapan(teks) {
    return String(teks).normalize('NFC')
      .replace(/([iīIĪ])(?=[aeouéèêĕāōAEOUÉÈÊĔĀŌ])/gu, '$1y')
      .replace(/([éèÉÈ])(?=[aouāōAOU])/gu, '$1y')
      .replace(/([uūUŪ])(?=[aeioéèêĕāīōAEIOÉÈÊĔ])/gu, '$1w')
      .replace(/([oōOŌ])(?=[aeéèAEÉÈ])/gu, '$1w');
  }
  function analisis(teks, opsi = {}) {
    const ucapan = opsi && typeof opsi.ucapan === 'boolean' ? opsi.ucapan : ucapanAktif;
    return analisisInti(ucapan ? sesuaiUcapan(teks) : teks, opsi);
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara (kode Bugis) → Latin. Huruf Bugis lain dibaca dengan bunyi Bugisnya.
  const BALIK_K = Object.fromEntries(Object.entries(KONS).map(([l, a]) => [a, l]));
  const BALIK_V = { 'ᨗ': 'i', 'ᨘ': 'u', 'ᨙ': 'e', 'ᨚ': 'o' };
  function balik(teks) {
    let out = '', suku = null;
    const tutup = () => { if (suku) { out += suku.c + suku.v; suku = null; } };
    for (const c of String(teks).normalize('NFC').match(/[\s\S][\uFE00-\uFE0F]?/gu) || []) {
      const dasar = c.replace(/[\uFE00-\uFE0F]/g, '');
      if (c in BALIK_K || dasar in BALIK_K) {
        tutup();
        // Konsonan mati + huruf berikut yang bisa terbaca sebagai satu huruf (n+da → nda, ba+ha → bha): beri petik
        let l = BALIK_K[c] ?? BALIK_K[dasar];
        if (/(?:ng|[nmbdgrh])$/.test(out) && /^(?:ng|ny|mb|nd|bh|dh|gh|rh|hh)/.test(out.slice(-1) + l) || /ng$/.test(out) && l[0] === 'g') l = "'" + l;
        suku = { c: l, v: 'a' };
      }
      else if (dasar === A) { tutup(); suku = { c: '', v: 'a' }; }
      else if (dasar in BALIK_V && suku) suku.v = BALIK_V[dasar];
      else if (dasar === VIRAMA && suku) suku.v = '';
      else if (dasar === PALLAWA) { tutup(); out += '.'; }
      else if (dasar === BAGIAN) { tutup(); out += '§'; }
      else { tutup(); out += c; }
    }
    tutup();
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Lota',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/lota',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraLota = { aturUcapan, sesuaiUcapan, get ucapan() { return ucapanAktif; }, alihAksara, analisis, balik, siapkan, latinRapi, KONS, VOKAL, AKHIR, KHUSUS, SENGAU, A, VIRAMA, PALLAWA, BAGIAN, NAMA_VOKAL, NAMA_AKHIR, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraLota;
})(typeof window !== 'undefined' ? window : globalThis);
