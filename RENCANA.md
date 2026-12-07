# Rencana: web interaktif "alto sax fingering chart"

## 1. Sasaran
- Keyword utama: **alto sax fingering chart** (search intent: cari fingering satu nada dengan cepat, atau unduh/cetak chart).
- Bahasa konten: Inggris, mengikuti bahasa keyword.
- Homepage = alat. Chart tampil paling atas, penjelasan di bawahnya.

## 2. Temuan pesaing (dicek 5 Des 2026)
Diambil dari pencarian web berbasis AS, bukan SERP Google persis. Hanya sebagian halaman yang dibuka.
- Sudah umum: chart klik-nada, audio, concert pitch, alternate fingering, PDF.
- fingerchart.com dan thewholehorn.com sudah cukup lengkap, jadi fitur dasar saja tidak cukup untuk menang.

## 3. Fitur pembeda
Tidak terlihat di halaman yang saya buka. Cek ulang manual di Google sebelum mengklaim "satu-satunya".
1. **Finger Path**: pilih dua nada, tampil tombol yang dilepas dan ditekan, plus kombinasi alternate dengan perubahan paling sedikit.
2. **Melody Strip**: ketik melodi, jadi deretan diagram yang bisa dicetak dan dibagikan lewat link.

## 4. Struktur situs
| URL | Isi | Artikel |
|---|---|---|
| / | Chart interaktif, PDF, 2 fitur, tabel, FAQ | - |
| /play/ | Cara bermain | 5 |
| /parts/ | Bagian dan mekanisme | 4 |
| /gear/ | Memilih alat | 2 |
| /care/ | Perawatan | 5 |
| /history/ | Sejarah dan keluarga | 3 |
| /making/ | Pembuatan | 7 |

Internal link: home ke semua hub, hub ke home dan artikel, artikel ke hub (breadcrumb), artikel sesaudara, dan home.

## 5. SEO
- Sudah: title, meta description, canonical, Open Graph, JSON-LD (WebSite, WebPage/CollectionPage, BreadcrumbList), sitemap, robots.txt, H1 tunggal, tabel fingering berupa HTML.
- Artikel kosong otomatis `noindex`, tidak masuk sitemap, dan di hub tampil "coming soon". Setelah diisi, otomatis terindeks dan ditautkan.
- Judul dan deskripsi artikel ditulis ulang. `reference_url` hanya catatan internal. Tulis isi dengan kata sendiri, jangan menyalin atau menerjemahkan Yamaha.
- "Perfect SEO" tidak menjamin ranking. Backlink, umur domain, dan kualitas konten tetap menentukan.

## 6. Core Web Vitals
- Target lapangan: LCP <= 2,5 s, INP <= 200 ms, CLS <= 0,1.
- Cara: CSS dan JS inline, font sistem, diagram SVG inline, tanpa library atau pihak ketiga.
- Skor Lighthouse 100 **belum diukur**. Ukur di PageSpeed Insights setelah deploy.

## 7. Tahapan
| Tahap | Isi | Status |
|---|---|---|
| 1 | MVP: chart, fitur, PDF, hub, frontmatter | Dibuat. Error `replaceRE` dari build pertama sudah diperbaiki, build ulang belum dikonfirmasi |
| 2 | `hugo server`, perbaiki bila ada error, ganti domain | Berikutnya |
| 3 | Guru/pemain sax memeriksa semua fingering | Sebelum publik |
| 4 | Deploy, Search Console, ukur CWV | Setelah tahap 3 |
| 5 | Isi artikel: mulai dari embouchure, transposisi, reed, cara merakit | Bertahap |

## 8. Belum masuk MVP
Altissimo, front F, tenor/bari, trill, mode latihan.
