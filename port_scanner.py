import concurrent.futures
from datetime import datetime
import socket
import threading

# Ekrana yazdırma çakışmasını önleyen kilit
print_kilidi = threading.Lock()

# 1. Hedef ve Mod Seçimi
hedef = input("Taranacak IP veya alan adı (örn: scanme.nmap.org): ")

print("\nTarama Modu Seçin:")
print("1 - Hızlı Tarama (En popüler ilk 1024 port)")
print("2 - Özel Aralık (Başlangıç ve bitiş portunu sen gir)")
print("3 - Full Tarama (Tüm 65.535 port)")
secim = input("Seçiminiz (1/2/3): ")

if secim == "1":
    baslangic_port, bitis_port = 1, 1024
elif secim == "2":
    baslangic_port = int(input("Başlangıç portu: "))
    bitis_port = int(input("Bitiş portu: "))
elif secim == "3":
    baslangic_port, bitis_port = 1, 65535
else:
    print("Geçersiz seçim! Varsayılan olarak ilk 1024 port taranacak.")
    baslangic_port, bitis_port = 1, 1024

# Alan adını IP adresine çeviriyoruz
try:
    hedef_ip = socket.gethostbyname(hedef)
except socket.gaierror:
    print("\n[!] Hata: Alan adı çözümlenemedi. İnternetini veya adresi kontrol et.")
    exit()

# İlerleme hesabı için toplam port ve sayaç değişkenleri
toplam_port = (bitis_port - baslangic_port) + 1
taranan_sayisi = 0
acik_portlar = []

print("-" * 65)
print(f"Hedef IP   : {hedef_ip} ({hedef})")
print(f"Aralık     : {baslangic_port} - {bitis_port}")
print(f"Başlangıç  : {datetime.now().strftime('%H:%M:%S')}")
print("-" * 65)


# Açık porttan servis versiyonu (Banner) çeken basit fonksiyon
def banner_al(soket):
    try:
        # Servisten ilk gelen mesajı okur (Örn: SSH-2.0-OpenSSH...)
        veri = soket.recv(1024).decode("utf-8", errors="ignore").strip()
        # Çok uzun veya alt satıra kayan yazıları ilk satırıyla sınırlar
        return veri.splitlines()[0] if veri else ""
    except Exception:
        return ""


# Tek bir portu tarayan ana fonksiyon
def port_tara(port):
    global taranan_sayisi
    try:
        soket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        soket.settimeout(0.5)
        sonuc = soket.connect_ex((hedef_ip, port))

        if sonuc == 0:
            try:
                servis = socket.getservbyport(port)
            except Exception:
                servis = "Bilinmeyen Servis"

            # Port açıksa banner (versiyon) bilgisini almayı dene
            banner = banner_al(soket)
            banner_metni = f" | Versiyon: {banner}" if banner else ""

            cikti = f"[+] Port {port:<5} AÇIK  | Servis: {servis:<15}{banner_metni}"

            with print_kilidi:
                # İlerleme satırını temizleyip açık portu ekrana basar
                print(f"\r{' ' * 50}\r{cikti}")
                acik_portlar.append(cikti)

        soket.close()
    except Exception:
        pass

    # Her port bittiğinde ilerleme çubuğunu güncelle
    with print_kilidi:
        taranan_sayisi += 1
        yuzde = int((taranan_sayisi / toplam_port) * 100)
        cubuk = "█" * (yuzde // 5) + "-" * (20 - (yuzde // 5))
        # end="\r" sayesinde alt satıra geçmeden aynı satırda güncellenir
        print(
            f"\rİlerleme: [{cubuk}] %{yuzde} ({taranan_sayisi}/{toplam_port})",
            end="",
        )


# Tarama başlatıcı
with concurrent.futures.ThreadPoolExecutor(max_workers=200) as executor:
    executor.map(port_tara, range(baslangic_port, bitis_port + 1))

# Tarama bitince ilerleme çubuğunu temizleyip özeti göster
print(f"\r{' ' * 60}\r" + "-" * 65)
print(f"Tarama Tamamlandı! Bitiş: {datetime.now().strftime('%H:%M:%S')}")
print(f"Toplam {len(acik_portlar)} açık port bulundu.")
