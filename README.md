# 🔍 Python Port Tarayıcı (Port Scanner)

Python'ın standart kütüphaneleri kullanılarak geliştirilmiş; **hızlı, sade ve herkesin kod yapısını      kolayca anlayabileceği** çok iş parçacıklı (multi-threaded) bir ağ port tarama aracıdır.

Harici hiçbir kütüphane (`pip install`) kurmaya gerek kalmadan doğrudan çalıştırılabilir.

---

## ✨ Özellikler

* **Yüksek Hız (Multi-threading):** `concurrent.futures` modülü ile aynı anda 200 portu paralel tarayarak saniyeler içinde sonuç verir.
* **3 Farklı Tarama Modu:**
  1. *Hızlı Tarama:* En sık kullanılan ilk 1024 portu tarar.
  2. *Özel Aralık:* Kullanıcının belirlediği başlangıç ve bitiş portları arasını tarar.
  3. *Full Tarama:* Sistemdeki tüm 65.535 portu tarar.
* **Banner Grabbing (Versiyon Tespiti):** Açık portlarda çalışan servislerin yazılım ve sürüm bilgilerini (örneğin `OpenSSH`, `Apache`) yakalar.
* **Canlı İlerleme Çubuğu:** Ekstra paket kullanmadan terminal üzerinde tarama yüzdesini anlık olarak gösterir.
* **Sıfır Bağımlılık:** Yalnızca Python'ın yerleşik (`socket`, `threading`, `concurrent.futures`, `datetime`) kütüphanelerini kullanır.

---

## 🚀 Kurulum ve Kullanım

Sisteminizde **Python 3.x** yüklü olması yeterlidir. Herhangi bir ek paket kurulumu gerekmez.

1. Projeyi bilgisayarınıza indirin:
   ```bash
   git clone https://github.com/kullanici-adin/python-port-tarayici.git
   cd python-port-tarayici
   ```

2. Uygulamayı çalıştırın:
   ```bash
   python port_scanner.py
   ```

---

## 💻 Örnek Çıktı

```text
Taranacak IP veya alan adı (örn: scanme.nmap.org): scanme.nmap.org

Tarama Modu Seçin:
1 - Hızlı Tarama (En popüler ilk 1024 port)
2 - Özel Aralık (Başlangıç ve bitiş portunu sen gir)
3 - Full Tarama (Tüm 65.535 port)
Seçiminiz (1/2/3): 1
-----------------------------------------------------------------
Hedef IP   : 45.33.32.156 (scanme.nmap.org)
Aralık     : 1 - 1024
Başlangıç  : 15:42:17
-----------------------------------------------------------------
[+] Port 22    AÇIK  | Servis: ssh            | Versiyon: SSH-2.0-OpenSSH_6.6.1p1
[+] Port 80    AÇIK  | Servis: http
-----------------------------------------------------------------
Tarama Tamamlandı! Bitiş: 15:42:21
Toplam 2 açık port bulundu.
```

---

## ⚠️ Yasal Uyarı (Disclaimer)

Bu araç yalnızca **eğitim amaçlı** ve **kendi ağ/sistemlerinizin güvenliğini test etmek** üzere geliştirilmiştir. İzinsiz olarak üçüncü şahıslara veya kurumlara ait sistemleri taramak yasal sorumluluk doğurur. Testleriniz için kendi yerel ağınızı (`127.0.0.1`) veya Nmap'in resmi test sunucusu olan `scanme.nmap.org` adresini kullanabilirsiniz.
