# 📊 AutoScout24 Vehicle Analysis Dashboard

## 📋 Dokumentasi Proyek

### 🎯 Latar Belakang

Proyek ini bertujuan untuk menganalisis dan memvisualisasikan data kendaraan bekas dari platform AutoScout24 Jerman. Dengan lebih dari 370,000 listing kendaraan, analisis ini memberikan wawasan mendalam tentang faktor-faktor yang mempengaruhi harga mobil bekas, tren pasar, dan karakteristik kendaraan yang paling diminati.

### 📂 Dataset

- **Nama Dataset**: AutoScout24 Autos Dataset
- **Jumlah Data Awal**: 371,528 records
- **Jumlah Data Setelah Cleaning**: 343,074 records
- **Jumlah Kolom**: 20 kolom
- **Coverage Data**: ~92.3% dari data original

### 🔧 Kolom Dataset

| Kolom | Tipe Data | Deskripsi |
|-------|-----------|------------|
| dateCrawled | object | Tanggal data di-crawl |
| name | object | Nama model kendaraan |
| seller | object | Jenis penjual (privat/dealer) |
| offerType | object | Tipe penawaran |
| price | int64 | Harga kendaraan (€) |
| abtest | object | Grup A/B testing |
| vehicleType | object | Tipe kendaraan |
| yearOfRegistration | int64 | Tahun registrasi |
| gearbox | object | Tipe transmisi |
| powerPS | int64 | Tenaga kuda (PS) |
| model | object | Model kendaraan |
| kilometer | int64 | Jarak tempuh (km) |
| monthOfRegistration | int64 | Bulan registrasi |
| fuelType | object | Jenis bahan bakar |
| brand | object | Merek kendaraan |
| notRepairedDamage | object | Kerusakan yang belum diperbaiki |
| dateCreated | object | Tanggal listing dibuat |
| nrOfPictures | int64 | Jumlah foto |
| postalCode | int64 | Kode pos |
| lastSeen | object | Tanggal terakhir dilihat |

### 🧹 Tahap Data Cleaning

1. **Handling Missing Values**
   - `vehicleType` → diisi "Unknown" (37,869 missing)
   - `gearbox` → diisi "Unknown" (20,209 missing)
   - `model` → diisi "Unknown" (20,484 missing)
   - `fuelType` → diisi "Unknown" (33,386 missing)
   - `notRepairedDamage` → diisi "Unknown" (72,060 missing)

2. **Removal of Duplicates**
   - Menghapus 4 record duplikat

3. **Data Type Conversion**
   - Konversi `dateCrawled`, `dateCreated`, `lastSeen` ke datetime
   - Ekstraksi fitur tahun dan bulan dari tanggal

4. **Outlier Removal**
   - Harga: menghapus harga ≤100 dan >500,000 €
   - Kilometer: membatasi maksimal 1,000,000 km
   - Tahun registrasi: filter 1950-2016

### 📊 Insight Utama

#### 1. Statistik Harga
- **Rata-rata harga**: €6,064
- **Median harga**: €3,200
- **Range harga**: €101 - €500,000
- **Standard deviasi**: €9,418 (variasi harga tinggi)

#### 2. Statistik Kilometer
- **Rata-rata**: 125,608 km
- **Median**: 150,000 km

#### 3. Top 10 Brand (by listing count)

| Peringkat | Brand | Jumlah Listing | Harga Rata-rata |
|-----------|-------|----------------|-----------------|
| 1 | volkswagen | 72,674 | €5,449 |
| 2 | bmw | 37,818 | €8,518 |
| 3 | opel | 36,341 | €3,011 |
| 4 | mercedes_benz | 33,408 | €8,591 |
| 5 | audi | 30,870 | €9,136 |
| 6 | ford | 23,459 | €3,743 |
| 7 | renault | 16,224 | €2,474 |
| 8 | peugeot | 10,348 | €3,297 |
| 9 | fiat | 8,779 | €2,929 |
| 10 | seat | 6,402 | €4,589 |

#### 4. Distribusi Tipe Kendaraan

| Tipe | Jumlah | Persentase | Harga Rata-rata |
|------|--------|------------|-----------------|
| limousine | 93,357 | 27.2% | €5,998 |
| kleinwagen | 77,197 | 22.5% | €2,830 |
| kombi | 65,763 | 19.2% | €5,854 |
| bus | 29,674 | 8.6% | €6,745 |
| cabrio | 22,466 | 6.5% | €10,723 |
| coupe | 18,343 | 5.3% | €11,933 |
| suv | 14,452 | 4.2% | €13,323 |

#### 5. Analisis Korelasi

| Variabel | Korelasi dengan Harga |
|----------|----------------------|
| yearOfRegistration | +0.301 |
| powerPS | +0.185 |
| kilometer | -0.382 |

**Interpretasi**:
- **Korelasi positif**: Semakin baru tahun registrasi, semakin tinggi harga
- **Korelasi positif lemah**: Tenaga lebih besar cenderung harga lebih tinggi
- **Korelasi negatif**: Semakin tinggi kilometer, semakin rendah harga

### 📈 Visualisasi Dashboard

Dashboard Streamlit mencakup visualisasi berikut:

1. **Key Metrics Cards**
   - Rata-rata harga
   - Median harga
   - Rata-rata tenaga
   - Rata-rata kilometer
   - Total listing

2. **Price Distribution Chart**
   - Histogram distribusi harga dengan garis mean dan median

3. **Price by Year Chart**
   - Tren harga berdasarkan tahun registrasi

4. **Top Brands by Price**
   - Bar chart horizontal 10 brand dengan harga tertinggi

5. **Vehicle Type Distribution**
   - Distribusi tipe kendaraan

6. **Fuel Type Analysis**
   - Rata-rata harga per jenis bahan bakar

7. **Gearbox Analysis**
   - Rata-rata harga per tipe transmisi

8. **Scatter Plots**
   - Kilometer vs Harga
   - Power vs Harga (dengan trend line)

9. **Correlation Matrix**
   - Heatmap korelasi antar variabel numerik

### 🎛️ Fitur Interaktif

Dashboard menyediakan filter interaktif:
- **Brand Filter**: Pilih merek spesifik
- **Price Range Slider**: Filter rentang harga
- **Year Range Slider**: Filter tahun registrasi
- **Vehicle Type Filter**: Filter tipe kendaraan

### 🚀 Cara Menjalankan Dashboard

#### Prasyarat
```bash
pip install streamlit pandas numpy matplotlib seaborn