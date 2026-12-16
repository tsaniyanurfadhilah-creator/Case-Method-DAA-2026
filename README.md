# Case-Method-DAA-2026

Kode program jawaban ujian case method mata kuliah Desain dan Analisis Algoritma

## Isi repositori

| File | Isi |
|---|---|
| `soal1.py` | Interpolation search: kode awal dari soal, kode perbaikan, dan pengujiannya |
| `soal2.py` | Penugasan asisten dengan branch and bound (matriks tereduksi) dan program dinamis, dicek dengan brute force |
| `soal3.py` | Rute ambulan dengan UCS dan A*, serta perhitungan h* |
| `soal4.py` | Minimum Spanning Tree dengan runut-balik, dibandingkan dengan Kruskal dari proyek tim |
| `hasil_soal1.txt` sampai `hasil_soal4.txt` | Hasil eksekusi setiap program |

## Cara menjalankan

Semua program memakai Python 3 tanpa pustaka tambahan.

```bash
python3 soal1.py
python3 soal2.py
python3 soal3.py
```

Soal 4 memakai dataset dan fungsi Kruskal dari repositori proyek tim, sehingga repositori itu perlu di-clone dulu.

```bash
git clone https://github.com/felishailvina/data-center-connectivity.git
python3 soal4.py data-center-connectivity
```

## Ringkasan hasil

| Soal | Hasil |
|---|---|
| 1 | K = 12 ditemukan di indeks 0 pada P, dan K = 6 di indeks 3 pada Q (indeks mulai dari 0) |
| 2 | a ke Kelas 4, b ke Kelas 2, c ke Kelas 3, d ke Kelas 1, total 26 jam, 14 simpul dibangkitkan |
| 3 | Rute S-A-C-E-T, 18 menit. UCS mengekspansi 6 simpul dan A* 4 simpul |
| 4 | Total biaya 29,21 dengan sisi A-B, D-E, A-D, dan A-C. Runut-balik membangkitkan 13 simpul, Kruskal memeriksa 4 sisi |

## Catatan

- Data biaya pada Soal 4 adalah data simulasi dari proyek tim, bukan hasil pengukuran.
- Kode disusun dengan bantuan asisten AI (Claude). Log penggunaannya ada di lampiran PDF jawaban.
