# --- FUNGSI UNTUK MEMBERI REKOMENDASI AIR MINUM ---
def hitung_kebutuhan_air(berat):
    # Rumus umum: 30ml per kg berat badan
    total_air = berat * 30 / 1000 
    return total_air

# --- FUNGSI UTAMA PROGRAM ---
def asisten_kesehatan():
    print("===========================================")
    print("         PROGRAM ASISTEN KESEHATAN         ")
    print("===========================================")

    while True: # Program akan terus berjalan sampai user memilih keluar
        print("\nMenu Utama:")
        print("1. Cek BMI & Status Kesehatan")
        print("2. Tips Kesehatan Umum")
        print("3. Keluar Program")
        
        pilihan = input("\nPilih Menu (1/2/3): ")

        if pilihan == '1':
            # Input Data
            nama = input("\nMasukkan Nama: ")
            berat = float(input("Berat Badan (kg): "))
            tinggi_cm = float(input("Tinggi Badan (cm): "))
            
            # Algoritma Perhitungan
            tinggi_m = tinggi_cm / 100
            bmi = berat / (tinggi_m ** 2)
            air = hitung_kebutuhan_air(berat)
            
            # Penentuan Kategori & Saran (Algoritma Percabangan)
            if bmi < 18.5:
                status = "Kurus"
                tips = "Fokus pada makanan tinggi protein dan olahraga beban."
            elif 18.5 <= bmi < 24.9:
                status = "Ideal/Normal"
                tips = "Pertahankan pola makan dan rutin aktivitas fisik."
            elif 25 <= bmi < 29.9:
                status = "Kelebihan Berat Badan"
                tips = "Kurangi asupan gula dan perbanyak jalan kaki."
            else:
                status = "Obesitas"
                tips = "Konsultasi ke dokter dan buat rencana diet rendah kalori."

            # Output Laporan Lengkap
            print("\n" + "-"*35)
            print(f"HASIL ANALISIS UNTUK: {nama.upper()}")
            print("-"*35)
            print(f"Skor BMI        : {bmi:.2f}")
            print(f"Status Tubuh    : {status}")
            print(f"Kebutuhan Air   : minimal {air:.1f} liter/hari")
            print(f"Saran           : {tips}")
            print("-"*35)

        elif pilihan == '2':
            print("\n--- TIPS KESEHATAN HARIAN ---")
            print("* Tidur cukup 7-8 jam sehari.")
            print("* Hindari duduk terlalu lama, gerakkan tubuh tiap 30 menit.")
            print("* Kurangi minuman manis dan perbanyak air putih.")
            print("* Jangan lewatkan sarapan untuk energi otak.")

        elif pilihan == '3':
            print("\nTerima kasih telah menggunakan layanan kami. Sehat selalu!")
            break # Menghentikan pengulangan (Loop)
        
        else:
            print("\nPilihan tidak tersedia, silakan coba lagi.")

# Memanggil Fungsi untuk Menjalankan Program
if __name__ == "__main__":
    asisten_kesehatan()