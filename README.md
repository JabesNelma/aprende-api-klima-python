# 🌤️ Aplikasi Cuaca Gratis

Aplikasi desktop sederhana untuk melihat informasi cuaca terkini dari berbagai kota di seluruh dunia menggunakan Python dan Tkinter.

![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

## 📋 Deskripsi

Aplikasi Cuaca Gratis adalah program desktop berbasis GUI yang memungkinkan pengguna untuk mencari dan menampilkan informasi cuaca real-time dari kota mana pun di dunia. Aplikasi ini menggunakan API gratis dari Open-Meteo tanpa memerlukan API key atau registrasi.

### ✨ Fitur Utama

- 🌍 Pencarian kota di seluruh dunia
- 🌡️ Informasi suhu real-time dalam Celsius
- 💨 Kecepatan angin dalam m/s
- 💧 Tingkat kelembapan udara
- ☁️ Deskripsi kondisi cuaca dalam Bahasa Indonesia
- 🆓 100% gratis tanpa batasan API
- 🔒 Tidak memerlukan API key
- 🖥️ Interface yang user-friendly

## 🚀 Teknologi

- **Python 3.7+** - Bahasa pemrograman utama
- **Tkinter** - Framework GUI bawaan Python
- **Requests** - Library untuk HTTP requests
- **Open-Meteo API** - Sumber data cuaca gratis
- **Open-Meteo Geocoding API** - Konversi nama kota ke koordinat

## 📦 Instalasi

### Prasyarat

Pastikan Python 3.7 atau versi lebih baru sudah terinstall di sistem Anda.

```bash
python --version
```

### Langkah Instalasi

1. Clone repository ini:
```bash
git clone https://github.com/JabesNelma/aprende-api-klima-python.git
cd aprende-api-klima-python
```

2. Install dependencies yang diperlukan:
```bash
pip install requests
```

> **Catatan**: Tkinter biasanya sudah terinstall secara default dengan Python. Jika belum ada, install dengan:
> - Ubuntu/Debian: `sudo apt-get install python3-tk`
> - Fedora: `sudo dnf install python3-tkinter`
> - macOS: Sudah termasuk dalam instalasi Python
> - Windows: Sudah termasuk dalam instalasi Python

3. Jalankan aplikasi:
```bash
python weather_app_free.py
```

## 💻 Cara Penggunaan

1. Jalankan aplikasi dengan perintah `python weather_app_free.py`
2. Masukkan nama kota yang ingin Anda cari (contoh: Jakarta, London, Tokyo)
3. Klik tombol **🔍 Cari Cuaca** atau tekan Enter
4. Informasi cuaca akan ditampilkan meliputi:
   - Nama kota dan negara
   - Suhu saat ini (°C)
   - Kondisi cuaca
   - Kelembapan udara (%)
   - Kecepatan angin (m/s)

### Contoh Penggunaan

```
Input: Jakarta
Output:
  Jakarta, Indonesia
  28 °C
  Sebagian berawan
  Kelembapan: 75%
  Angin: 3.5 m/s
```

## 📸 Screenshot

```
┌─────────────────────────────────────┐
│  🌍 Masukkan Nama Kota              │
│  [_____________________________]    │
│         🔍 Cari Cuaca               │
├─────────────────────────────────────┤
│                                     │
│        Jakarta, Indonesia           │
│             28 °C                   │
│        Sebagian berawan             │
│        Kelembapan: 75%              │
│        Angin: 3.5 m/s               │
│                                     │
└─────────────────────────────────────┘
```

## 🔧 Struktur Kode

### Fungsi Utama

#### `get_coordinates(city_name)`
Mengkonversi nama kota menjadi koordinat latitude dan longitude menggunakan Open-Meteo Geocoding API.

**Parameter:**
- `city_name` (str): Nama kota yang akan dicari

**Return:**
- Tuple: `(lat, lon, nama, negara)` atau `(None, error_message)`

#### `get_weather(lat, lon)`
Mengambil data cuaca terkini berdasarkan koordinat geografis.

**Parameter:**
- `lat` (float): Latitude
- `lon` (float): Longitude

**Return:**
- Dict: Data cuaca atau `(None, error_message)`

#### `terjemahkan_cuaca(wmo_code)`
Menerjemahkan kode cuaca WMO (World Meteorological Organization) ke deskripsi dalam Bahasa Indonesia.

**Parameter:**
- `wmo_code` (int): Kode cuaca WMO

**Return:**
- str: Deskripsi cuaca dalam Bahasa Indonesia

## 🌐 API yang Digunakan

### Open-Meteo Weather API
- **URL**: https://api.open-meteo.com/v1/forecast
- **Dokumentasi**: https://open-meteo.com/en/docs
- **Lisensi**: CC BY 4.0
- **Batasan**: Tidak ada (gratis tanpa batas)

### Open-Meteo Geocoding API
- **URL**: https://geocoding-api.open-meteo.com/v1/search
- **Dokumentasi**: https://open-meteo.com/en/docs/geocoding-api
- **Lisensi**: CC BY 4.0
- **Batasan**: Tidak ada (gratis tanpa batas)

## 🐛 Troubleshooting

### Error: "Tidak ada koneksi internet"
- Pastikan komputer terhubung ke internet
- Cek firewall atau proxy yang mungkin memblokir koneksi

### Error: "Kota tidak ditemukan"
- Periksa ejaan nama kota
- Coba gunakan nama kota dalam bahasa Inggris
- Gunakan nama kota yang lebih spesifik (contoh: "Jakarta" bukan "JKT")

### Error: "Waktu habis. Server lambat"
- Koneksi internet mungkin lambat
- Coba lagi beberapa saat kemudian
- Server Open-Meteo mungkin sedang sibuk

## 🤝 Kontribusi

Kontribusi selalu diterima! Jika Anda ingin berkontribusi:

1. Fork repository ini
2. Buat branch fitur baru (`git checkout -b fitur-baru`)
3. Commit perubahan Anda (`git commit -m 'Menambahkan fitur baru'`)
4. Push ke branch (`git push origin fitur-baru`)
5. Buat Pull Request

## 📝 Roadmap

- [ ] Menambahkan forecast cuaca 7 hari ke depan
- [ ] Menyimpan riwayat pencarian
- [ ] Menambahkan grafik suhu
- [ ] Support multi-bahasa
- [ ] Dark mode
- [ ] Export data ke CSV/JSON
- [ ] Notifikasi cuaca ekstrem

## 📄 Lisensi

Proyek ini dilisensikan di bawah MIT License - lihat file [LICENSE](LICENSE) untuk detail lebih lanjut.

## 👨‍💻 Pengembang

Dikembangkan dengan ❤️ oleh [Jabes Nelma](https://github.com/JabesNelma)

## 🙏 Acknowledgments

- [Open-Meteo](https://open-meteo.com/) untuk API cuaca gratis
- Komunitas Python Indonesia
- Semua kontributor yang telah membantu proyek ini

## 📞 Kontak

- 📧 Email: jabesnelma056@gmail.com
- 🐙 GitHub: [@JabesNelma](https://github.com/JabesNelma)

---

**Copyright © 2026 Jabes Nelma - Aplikasi Cuaca Gratis**

*Dibuat untuk keperluan edukasi dan pembelajaran Python GUI programming*
