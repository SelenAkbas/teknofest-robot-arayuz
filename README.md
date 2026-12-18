# TEKNOFEST Robot Arayüzü

Mergen Pars yazılım ödevi için hazırladığım robot takip ve kontrol arayüzü.

Ödevdeki 4 temel bölümü (durum göstergesi, görev bilgisi, mesaj geçmişi ve manuel kontrol) `index.html` dosyasında topladım. Bonus madde için de verileri arayüzün içinde uydurmak yerine `robot_sunucu.py` diye ayrı bir Python dosyası yazdım ve ikisini WebSocket ile bağladım.

## Neler yaptım?

En üstte robotun o anki durumunu gösteren bir şerit var. İstenen 8 durumun hepsi (BEKLEME (IDLE), GÖREV İŞLENİYOR, YÜKSÜZ HAREKET, YÜKLÜ HAREKET, PLC KOMUTU BEKLENİYOR, DÖNÜŞ, HATA, ACİL STOP) hem yazıyla hem farklı renklerle görünüyor. Otonom moddayken bu veriler `robot_sunucu.py` üzerinden 3 saniyede bir rastgele geliyor.

Sol tarafta görev bilgisi ve manuel kontrol paneli duruyor. Başta alma/bırakma noktalarıyla QR kodu da her 3 saniyede bir rastgele değişiyordu ama sonradan pek mantıklı gelmedi. Robot sabit dururken ya da hatadayken yeni QR okumaması lazım, aynı şekilde bir görev bitmeden hedef noktaların sürekli değişmemesi daha doğru. O yüzden alma ve bırakma noktalarını sadece `GÖREV İŞLENİYOR` durumuna geçince, QR kodunu da robot hareket halindeyken, dönerken veya görev işlerken güncelledim.

Manuel kontrol tarafındaki İleri, Geri, Sol, Sağ ve DUR butonları normalde pasif; yanlışlıkla basılmasın diye önce "Manuel Modu Aktif Et" kutusunu işaretlemek gerekiyor. Kutuyu işaretlediğim an otonom döngü duruyor ve robot önce `BEKLEME (IDLE)` durumuna geçiyor. Ortamda gerçek bir yük sensörü olmadığı için İleri ve Geri tuşlarını `YÜKSÜZ HAREKET`, Sol ve Sağ tuşlarını `DÖNÜŞ`, DUR tuşunu da tekrar `BEKLEME (IDLE)` durumuna bağladım. Hareket ve dönüş tuşlarında QR kodu da yenileniyor, DUR'da sabit kalıyor.

Sağ tarafa uzun bir mesaj geçmişi koydum, böylece sayfayı aşağı kaydırmadan her şey tek ekranda takip ediliyor. Gelen mesajlar saat bilgisiyle en üste ekleniyor; durum değişimleri, QR bilgisi, hata uyarıları ve basılan butonlar buraya düşüyor. Göz yormaması ve biraz daha sade durması için açık pembe bir arka plan kullandım, üstteki durum şeridiyle DUR butonunda ise uyarı renklerini canlı bıraktım.

## Neden bu teknolojileri seçtim?

Arayüzü masaüstü programı yerine HTML, CSS ve JavaScript ile web tabanlı yaptım çünkü ekstra bir program kurmadan doğrudan tarayıcıda açılıyor ve tasarımını düzenlemek çok pratik. Tek sayfalık bir kontrol ekranı olduğu için de başka bir şeye gerek kalmadan düz HTML, CSS ve JavaScript işimi gördü.

Veri gönderen programı Python ile yazdım; hem yazması rahat hem de robot tarafında sık kullanılıyor. Haberleşmede normal HTTP yerine WebSocket kullandım çünkü sürekli açık ve iki yönlü çalışan bir bağlantı sağlıyor. Böylece arayüzün sürekli "yeni veri var mı?" diye sormasına gerek kalmıyor; hata ya da acil stop geldiği an ekrana düşüyor, ben butona bastığımda da komut direkt sunucuya gidiyor. Verileri tek pakette düzenli yollamak için de JSON kullandım.

## Nasıl çalıştırılır?

Bilgisayarda `websockets` kütüphanesi kurulu değilse önce terminalde şu komutu çalıştırın:

```
pip install websockets
```

Sonra proje klasöründe CMD/terminal açıp sunucuyu başlatın:

```
python robot_sunucu.py
```

Ekranda `Akıllı Robot WebSocket sunucusu başlatıldı: ws://localhost:8765` yazısı çıkınca `index.html` dosyasına çift tıklayıp tarayıcıda açmanız yeterli. Sayfa açıldığı gibi sunucuya bağlanıyor.

## Ekran görüntüleri

Otonom hareket hali:

![Hareket](gorseller/hareket.png)

Hata / Acil Stop durumu:

![Hata](gorseller/hata.png)

Manuel kontrol açıkken:

![Manuel](gorseller/manuel.png)

## Ekran kaydı

- [Videoyu buradan izleyebilirsiniz (Google Drive)] https://drive.google.com/file/d/1WHjpTduadnx7hIyvT-5EtWo2ZGs7-JB-/view?usp=drive_link
- Repoda da yedek olarak [video.mp4](video.mp4) duruyor. Boyutu biraz büyük olduğu için GitHub önizleme göstermiyor ama açılan sayfada "View raw" diyerek indirilebiliyor.
