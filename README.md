# Analisis Pengaruh Kecepatan Angin terhadap Tekanan Dinamis dan Gaya Aerodinamika pada Payung

## Deskripsi Proyek

Proyek ini merupakan dokumentasi penelitian mekanika fluida yang membahas pengaruh kecepatan angin terhadap tekanan dinamis dan gaya aerodinamika pada payung berbentuk kubah standar.

Penelitian dilakukan menggunakan pendekatan pemodelan matematis dan simulasi numerik dengan Python serta visualisasi grafik menggunakan Gnuplot.

## Tujuan Penelitian

1. Menganalisis hubungan kecepatan angin dengan tekanan dinamis.
2. Menghitung gaya hambat (drag force) dan gaya angkat (lift force).
3. Menganalisis resultan gaya aerodinamika yang bekerja pada payung.
4. Memvisualisasikan hasil simulasi dalam bentuk grafik.

## Metodologi

Penelitian menggunakan pendekatan parametrik dengan variasi kecepatan angin sebesar 2–20 m/s.

Parameter dasar:
- Diameter payung: 1,00 m
- Massa jenis udara: 1,225 kg/m³
- Koefisien drag: 1,0 (asumsi sementara)
- Koefisien lift: 0,5 (asumsi sementara)

### Persamaan yang Digunakan

![Persamaan Matematika](persamaan.png)

## Teknologi

- Python — perhitungan dan pengolahan data.
- Gnuplot — visualisasi grafik.
- LaTeX IEEE — penyusunan paper ilmiah.
- GitHub — dokumentasi dan pengelolaan proyek.

## Hasil Simulasi

Grafik hasil simulasi akan ditampilkan pada bagian ini.

### Tekanan Dinamis
![Grafik Tekanan Dinamis](plot/dynamic_pressure.png)

### Gaya Aerodinamika
![Grafik Gaya Aerodinamika](plot/aerodynamic_forces.png)

## Struktur Proyek

```text
analisis-aerodinamika-payung/
├── paper/
├── src/
├── data/
├── plots/
├── gnuplot/
└── docs/
```

## Batasan Penelitian

- Penelitian menggunakan model matematis parametrik.
- Tidak menggunakan simulasi CFD.
- Tidak dilakukan pengujian fisik di terowongan angin.
- Koefisien aerodinamika merupakan nilai asumsi sementara.
- Variabel yang divariasikan adalah kecepatan angin.

## Referensi

Referensi ilmiah dicantumkan dalam naskah paper pada folder [📄 Baca atau Unduh Paper (PDF)](paper/Analisis_Aerodinamika_Payung.pdf).

---

**Project Status:** Simulation Completed — Paper Documentation in Progress.
