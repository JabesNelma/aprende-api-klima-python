import tkinter as tk
from tkinter import messagebox
import requests

# ======================== FUNGSI AMBIL KOORDINAT KOTA ========================
def get_coordinates(city_name):
    """
    Mengubah nama kota menjadi latitude & longitude pakai Open-Meteo Geocoding API.
    GRATIS, TANPA API KEY.
    """
    geocode_url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
        "name": city_name,
        "count": 1,
        "language": "id",
        "format": "json"
    }
    
    try:
        resp = requests.get(geocode_url, params=params, timeout=5)
        resp.raise_for_status()
        data = resp.json()
        
        if "results" not in data or len(data["results"]) == 0:
            return None, f"Kota '{city_name}' tidak ditemukan."
        
        result = data["results"][0]
        lat = result["latitude"]
        lon = result["longitude"]
        nama = result.get("name", city_name)
        negara = result.get("country", "")
        
        return (lat, lon, nama, negara), None
        
    except requests.exceptions.ConnectionError:
        return None, "Tidak ada koneksi internet."
    except requests.exceptions.Timeout:
        return None, "Waktu habis. Server lambat."
    except Exception as e:
        return None, f"Error geocoding: {str(e)}"

# ======================== FUNGSI AMBIL DATA CUACA ========================
def get_weather(lat, lon):
    """
    Ambil data cuaca terkini dari Open-Meteo.
    GRATIS, TANPA API KEY, TANPA BATASAN.
    """
    weather_url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true",
        "temperature_unit": "celsius",
        "windspeed_unit": "ms",
        "timezone": "auto",
        "hourly": "relative_humidity_2m"  # untuk kelembapan
    }
    
    try:
        resp = requests.get(weather_url, params=params, timeout=5)
        resp.raise_for_status()
        data = resp.json()
        
        # Ekstrak dari current_weather
        current = data.get("current_weather", {})
        suhu = current.get("temperature", "N/A")
        angin = current.get("windspeed", "N/A")
        kondisi_kode = current.get("weathercode", 0)
        
        # Ambil kelembapan dari hourly (ambil nilai terbaru)
        kelembapan = "N/A"
        if "hourly" in data and "relative_humidity_2m" in data["hourly"]:
            humid_data = data["hourly"]["relative_humidity_2m"]
            if humid_data:
                kelembapan = humid_data[0]
        
        # Terjemahkan kode cuaca ke deskripsi (Open-Meteo WMO Code)
        deskripsi = terjemahkan_cuaca(kondisi_kode)
        
        return {
            'suhu': suhu,
            'deskripsi': deskripsi,
            'kelembapan': kelembapan,
            'angin': angin,
            'kode': kondisi_kode
        }, None
        
    except requests.exceptions.ConnectionError:
        return None, "Tidak ada koneksi internet."
    except requests.exceptions.Timeout:
        return None, "Waktu habis. Server lambat."
    except Exception as e:
        return None, f"Error cuaca: {str(e)}"

# ======================== FUNGSI TERJEMAH KODE CUACA ========================
def terjemahkan_cuaca(wmo_code):
    """
    Open-Meteo pakai kode WMO (World Meteorological Organization).
    Sumber: https://open-meteo.com/en/docs
    """
    kode_map = {
        0: "Cerah",
        1: "Umumnya cerah",
        2: "Sebagian berawan",
        3: "Berawan",
        45: "Kabut",
        48: "Kabut embun beku",
        51: "Gerimis ringan",
        53: "Gerimis sedang",
        55: "Gerimis deras",
        61: "Hujan ringan",
        63: "Hujan sedang",
        65: "Hujan deras",
        71: "Salju ringan",
        73: "Salju sedang",
        75: "Salju deras",
        77: "Butiran salju",
        80: "Hujan lokal ringan",
        81: "Hujan lokal sedang",
        82: "Hujan lokal deras",
        85: "Hujan salju ringan",
        86: "Hujan salju deras",
        95: "Badai petir",
        96: "Badai petir dgn hujan es ringan",
        99: "Badai petir dgn hujan es deras"
    }
    return kode_map.get(wmo_code, "Tidak diketahui")

# ======================== GUI DENGAN TKINTER ========================
def cari_cuaca():
    kota = entry_kota.get().strip()
    if not kota:
        messagebox.showwarning("Input Kosong", "Masukkan nama kota.")
        return
    
    # Step 1: Ambil koordinat
    status_label.config(text=f"Mencari {kota}...", fg="blue")
    window.update()
    
    koordinat, error_geo = get_coordinates(kota)
    if error_geo:
        messagebox.showerror("Error", error_geo)
        status_label.config(text="", fg="black")
        return
    
    lat, lon, nama_resmi, negara = koordinat
    status_label.config(text=f"Koordinat ditemukan. Mengambil data cuaca...", fg="blue")
    window.update()
    
    # Step 2: Ambil cuaca
    data_cuaca, error_cuaca = get_weather(lat, lon)
    if error_cuaca:
        messagebox.showerror("Error", error_cuaca)
        status_label.config(text="", fg="black")
        return
    
    # Step 3: Tampilkan hasil
    label_nama_kota.config(text=f"{nama_resmi}, {negara}")
    label_suhu.config(text=f"{data_cuaca['suhu']} °C")
    label_deskripsi.config(text=data_cuaca['deskripsi'])
    label_kelembapan.config(text=f"Kelembapan: {data_cuaca['kelembapan']}%")
    label_angin.config(text=f"Angin: {data_cuaca['angin']} m/s")
    status_label.config(text=f"Data terbaru", fg="green")

# ======================== SETUP GUI ========================
window = tk.Tk()
window.title("Aplikasi Cuaca Gratis - Open-Meteo")
window.geometry("450x400")
window.resizable(False, False)

# Frame Input
frame_input = tk.Frame(window)
frame_input.pack(pady=20)

label_judul = tk.Label(frame_input, text="🌍 Masukkan Nama Kota", font=("Arial", 12, "bold"))
label_judul.pack()

entry_kota = tk.Entry(frame_input, width=35, font=("Arial", 10))
entry_kota.pack(pady=5)
entry_kota.bind("<Return>", lambda event: cari_cuaca())

btn_cari = tk.Button(frame_input, text="🔍 Cari Cuaca", command=cari_cuaca, 
                    bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
btn_cari.pack(pady=5)

# Status bar (feedback proses)
status_label = tk.Label(window, text="", font=("Arial", 9))
status_label.pack(pady=5)

# Frame Hasil
frame_hasil = tk.Frame(window, relief="ridge", bd=2)
frame_hasil.pack(pady=10, padx=20, fill="both", expand=True)

label_nama_kota = tk.Label(frame_hasil, text="", font=("Arial", 16, "bold"))
label_nama_kota.pack(pady=(10, 5))

label_suhu = tk.Label(frame_hasil, text="", font=("Arial", 28))
label_suhu.pack()

label_deskripsi = tk.Label(frame_hasil, text="", font=("Arial", 14))
label_deskripsi.pack(pady=5)

label_kelembapan = tk.Label(frame_hasil, text="", font=("Arial", 11))
label_kelembapan.pack()

label_angin = tk.Label(frame_hasil, text="", font=("Arial", 11))
label_angin.pack(pady=(0, 10))

# Footer credit
credit_label = tk.Label(window, text="Data: Open-Meteo (gratis, tanpa API key)", 
                       font=("Arial", 8), fg="gray")
credit_label.pack(side="bottom", pady=5)

window.mainloop()