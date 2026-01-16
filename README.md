#  NetGuard - Sistem İzleme ve SIEM Paneli

**NetGuard**, Python ve Flask kullanılarak geliştirilmiş, İstemci-Sunucu (Client-Server) mimarisine sahip hafif siklet bir sistem izleme ve alarm aracıdır. Hedef bilgisayarların CPU ve RAM kullanımlarını canlı olarak izler, kritik seviyelerde alarm üretir ve verileri raporlar.

##  Özellikler

*   **Canlı İzleme:** Ajan yazılımı sayesinde CPU ve RAM kullanımı saniyelik olarak takip edilir.
*   **Web Dashboard:** Chart.js ile güçlendirilmiş modern arayüzde veriler grafiksel olarak sunulur.
*   **Otomatik Alarm Sistemi:** CPU kullanımı belirlenen eşiği (Varsayılan: %30) geçtiğinde otomatik "Critical" alarm oluşturulur.
*   **Veri Saklama & Temizlik:** SQLite veritabanı kullanılır. Sistem performansını korumak için sadece son 500 kayıt tutulur, eskiler otomatik silinir.
*   **Raporlama:** Toplanan veriler tek tıkla **Excel/CSV** formatında indirilebilir.

##  Proje Yapısı

```text
NetGuard/
├── ajan.py              # Veri toplayan ve sunucuya gönderen istemci scripti
├── sunucu.py            # Web sunucusu, veritabanı yönetimi ve API
├── veriler.db           # Otomatik oluşturulan SQLite veritabanı
├── README.md            # Proje dokümantasyonu
└── templates/
    └── dashboard.html   # Web arayüzü (HTML/JS)
```

##  Kurulum

Projeyi çalıştırmadan önce gerekli Python kütüphanelerini yüklemeniz gerekir:

```bash
pip install flask psutil requests
```

##  Nasıl Çalıştırılır?

Sistemi çalıştırmak için iki ayrı terminal (komut satırı) penceresi kullanmanız gerekir.

### 1. Adım: Sunucuyu Başlatın
Önce verileri karşılayacak ve arayüzü sunacak olan sunucuyu başlatın:

```bash
python sunucu.py
```
*Sunucu şu adreste çalışmaya başlayacaktır:* `http://127.0.0.1:5000`

### 2. Adım: Ajanı Başlatın
Yeni bir terminal açın ve veri toplaması için ajanı çalıştırın:

```bash
python ajan.py
```
*Ajan, sunucuya her 2 saniyede bir veri göndermeye başlayacaktır.*

### 3. Adım: Paneli İzleyin
Tarayıcınızdan **http://127.0.0.1:5000** adresine gidin.

##  Konfigürasyon

Proje ayarlarını kod içerisinden değiştirebilirsiniz:

*   **Alarm Eşiği:** `sunucu.py` dosyasında `if cpu > 30:` satırındaki `30` değerini değiştirerek alarm hassasiyetini ayarlayabilirsiniz.
*   **Veri Sıklığı:** `ajan.py` dosyasında `time.sleep(2)` satırını değiştirerek veri gönderme sıklığını ayarlayabilirsiniz.

##  API Uç Noktaları (Endpoints)

Geliştiriciler için sunucu aşağıdaki API'leri sunar:

*   `POST /rapor-et`: Ajanın veri gönderdiği nokta. (JSON: `{cpu: float, ram: float}`)
*   `GET /veriler`: Son 50 ölçüm verisini JSON olarak döner.
*   `GET /alarmlar`: Son 10 kritik alarmı JSON olarak döner.
*   `GET /indir/csv`: Tüm veritabanı geçmişini `.csv` dosyası olarak indirir.

---


