import asyncio
import json
import random
import websockets

DURUMLAR = [
    {"metin": "BEKLEME (IDLE)", "renk": "#6c757d"},
    {"metin": "GÖREV İŞLENİYOR", "renk": "#0d6efd"},
    {"metin": "YÜKSÜZ HAREKET", "renk": "#20c997"},
    {"metin": "YÜKLÜ HAREKET", "renk": "#198754"},
    {"metin": "PLC KOMUTU BEKLENİYOR", "renk": "#fd7e14"},
    {"metin": "DÖNÜŞ", "renk": "#6f42c1"},
    {"metin": "HATA", "renk": "#dc3545"},
    {"metin": "ACİL STOP", "renk": "#842029"}
]

HAREKETLI_DURUMLAR = [
    "GÖREV İŞLENİYOR",
    "YÜKSÜZ HAREKET",
    "YÜKLÜ HAREKET",
    "DÖNÜŞ"
]

NOKTALAR = ["A-01", "A-02", "B-01", "B-04", "C-03", "D-02"]

mevcut_gorev = {
    "alma": "A-01",
    "birakma": "B-04",
    "qr": "QR-1024"
}

async def baglanti_yonet(websocket):
    print("Arayüz bağlandı!")
    manuel_mod = False  # Başlangıçta robot otonom (otomatik) modda

    async def veri_gonder():
        while True:
            # Sadece manuel mod KAPALIYKEN 3 saniyede bir veri üret
            if not manuel_mod:
                secilen = random.choice(DURUMLAR)

                # QR kodu yalnızca robot hareket halindeyken veya görev işlerken güncellenir
                if secilen["metin"] in HAREKETLI_DURUMLAR:
                    mevcut_gorev["qr"] = f"QR-{random.randint(1000, 9999)}"

                # Alma ve bırakma noktaları sadece yeni görev işlenirken değişir
                if secilen["metin"] == "GÖREV İŞLENİYOR":
                    yeni_alma = random.choice(NOKTALAR)
                    kalan_noktalar = [n for n in NOKTALAR if n != yeni_alma]
                    mevcut_gorev["alma"] = yeni_alma
                    mevcut_gorev["birakma"] = random.choice(kalan_noktalar)

                veri = {
                    "durum": secilen["metin"],
                    "renk": secilen["renk"],
                    "alma": mevcut_gorev["alma"],
                    "birakma": mevcut_gorev["birakma"],
                    "qr": mevcut_gorev["qr"]
                }
                await websocket.send(json.dumps(veri, ensure_ascii=False))
                print("Otonom veri gönderildi:", veri["durum"], "|", veri["qr"])
            await asyncio.sleep(3)

    async def komut_dinle():
        nonlocal manuel_mod
        async for mesaj in websocket:
            print("Arayüzden gelen mesaj:", mesaj)

            if mesaj == "MANUEL_ACIK":
                manuel_mod = True
                print("-> Otonom döngü duraklatıldı, kontrol operatörde.")
                bekleme_verisi = {
                    "durum": "BEKLEME (IDLE)",
                    "renk": "#6c757d",
                    "alma": mevcut_gorev["alma"],
                    "birakma": mevcut_gorev["birakma"],
                    "qr": mevcut_gorev["qr"]
                }
                await websocket.send(json.dumps(bekleme_verisi, ensure_ascii=False))
                continue
            elif mesaj == "MANUEL_KAPALI":
                manuel_mod = False
                print("-> Otonom döngü tekrar başlatıldı.")
                continue

            # Manuel butonlara göre robotun yeni durumunu ve QR bilgisini belirle
            yeni_durum = None
            if mesaj == "DUR":
                yeni_durum = {"metin": "BEKLEME (IDLE)", "renk": "#6c757d"}
            elif mesaj in ["İleri", "Geri"]:
                yeni_durum = {"metin": "YÜKSÜZ HAREKET", "renk": "#20c997"}
                mevcut_gorev["qr"] = f"QR-{random.randint(1000, 9999)}"
            elif mesaj in ["Sol", "Sağ"]:
                yeni_durum = {"metin": "DÖNÜŞ", "renk": "#6f42c1"}
                mevcut_gorev["qr"] = f"QR-{random.randint(1000, 9999)}"

            if yeni_durum:
                veri = {
                    "durum": yeni_durum["metin"],
                    "renk": yeni_durum["renk"],
                    "alma": mevcut_gorev["alma"],
                    "birakma": mevcut_gorev["birakma"],
                    "qr": mevcut_gorev["qr"]
                }
                await websocket.send(json.dumps(veri, ensure_ascii=False))
                print("Manuel komut sonrası güncellenen durum:", veri["durum"], "|", veri["qr"])

    try:
        await asyncio.gather(veri_gonder(), komut_dinle())
    except websockets.exceptions.ConnectionClosed:
        print("Arayüz bağlantısı kapandı.")

async def main():
    print("Akıllı Robot WebSocket sunucusu başlatıldı: ws://localhost:8765")
    async with websockets.serve(baglanti_yonet, "localhost", 8765):
        await asyncio.Future()

asyncio.run(main())