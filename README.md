# TEKNOFEST Mergen Pars – Robot İzleme ve Kontrol Arayüzü

Bu proje, TEKNOFEST Mergen Pars takımı ön çalışma / teknik değerlendirme görevi kapsamında geliştirilen web tabanlı robot izleme ve manuel kontrol panelidir.

İstemci arayüzü (`index.html`) ile Python tabanlı simülasyon sunucusu (`robot_sunucu.py`) arasında **WebSocket (`ws://localhost:8765`)** protokolü kullanılarak gerçek zamanlı ve çift yönlü (full-duplex) **JSON** veri alışverişi sağlanmaktadır.

## Özellikler

- **8 Farklı Robot Durumu:** `BEKLEME (IDLE)`, `GÖREV İŞLENİYOR`, `YÜKSÜZ HAREKET`, `YÜKLÜ HAREKET`, `PLC KOMUTU BEKLENİYOR`, `DÖNÜŞ`, `HATA` ve `ACİL STOP` durumları yüksek kontrastlı renklerle anlık olarak gösterilir.
- **Akıllı Görev ve QR Mantığı:**
  - Alma ve bırakma noktaları yalnızca yeni görev alındığında (`GÖREV İŞLENİYOR`) güncellenir.
  - QR kodu yalnızca robot hareket halindeyken veya görev işlerken (`GÖREV İŞLENİYOR`, `YÜKSÜZ HAREKET`, `YÜKLÜ HAREKET`, `DÖNÜŞ`) güncellenir; sabit veya hata durumlarında son okunan değer korunur.
- **Zaman Damgalı Mesaj Geçmişi:** En yeni kayıt her zaman en üstte görünecek şekilde sıralanır; durum değişiklikleri, QR bilgisi ve hata uyarıları anlık loglanır.
- **Emniyet Kilitli Manuel Kontrol:** Yön butonları yalnızca **Manuel Modu Aktif Et** onay kutusu işaretlendiğinde açılır. Manuel moda geçildiği an otonom döngü duraklatılır ve robot güvenli şekilde `BEKLEME (IDLE)` durumuna alınır.
  - `İleri` / `Geri` → `YÜKSÜZ HAREKET` (QR güncellenir)
  - `Sol` / `Sağ` → `DÖNÜŞ` (QR güncellenir)
  - `DUR` → `BEKLEME (IDLE)` (QR sabit kalır)
- **Arayüz Tasarımı:** Açık pastel pembe tema (`#fdf2f5`), iki sütunlu düzen ve kritik durumlarda dikkat çeken yüksek kontrastlı uyarı renkleri kullanılmıştır.

## Kullanılan Teknolojiler

- **Ön Yüz (İstemci):** HTML5, CSS3, Vanilla JavaScript (WebSocket API)
- **Arka Yüz (Simülatör):** Python 3, `asyncio`, `websockets`, `json`

## Dosya Yapısı

```text
teknofest-robot-arayuz/
├── index.html
├── robot_sunucu.py
├── video.mp4
├── gorseller/
│   ├── hareket.png
│   ├── hata.png
│   └── manuel.png
└── README.md
```

## Kurulum ve Çalıştırma

1. Gerekli Python kütüphanesini yükleyin:
   ```cmd
   pip install websockets
   ```
2. Proje klasöründe terminal (CMD) açın ve simülasyon sunucusunu başlatın:
   ```cmd
   python robot_sunucu.py
   ```
   Terminalde `Akıllı Robot WebSocket sunucusu başlatıldı: ws://localhost:8765` çıktısını gördüğünüzde sunucu hazırdır.
3. Sunucu çalışırken `index.html` dosyasına çift tıklayarak tarayıcıda açın. Arayüz otomatik olarak `ws://localhost:8765` adresine bağlanacaktır.

## Ekran Görüntüleri

### Otonom Hareket Modu
![Otonom Hareket Modu](gorseller/hareket.png)

### Hata / Acil Stop Durumu
![Hata / Acil Stop Durumu](gorseller/hata.png)

### Manuel Kontrol Modu
![Manuel Kontrol Modu](gorseller/manuel.png)

## Demo Videosu

Arayüzün ve CMD terminalinin eş zamanlı çalıştığı ekran kaydını doğrudan tarayıcıdan izleyebilirsiniz:

- [Demo Videosunu İzle (Google Drive)] https://drive.google.com/file/d/1WHjpTduadnx7hIyvT-5EtWo2ZGs7-JB-/view?usp=drive_link
- Alternatif (indirme): [video.mp4](video.mp4) *(GitHub önizleme göstermezse açılan sayfada **View raw** bağlantısına tıklayarak indirebilirsiniz.)*

---
*Geliştirici: Selen Akbaş*
