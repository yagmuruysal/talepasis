import time
from asistan import konu_bul_ai


mesajlar = [
    ("Kargom nerede kaldı?", "kargo"),
       ("Paketim hâlâ gelmedi", "kargo"),
       ("Ekran dondu, hiçbir şey yapamıyorum", "ariza"),
       ("fatruam kargoyla beraber gelmedi","fatura"),
       ("karogyu siparşi veremedim", "ariza"),
       ("kargom ve fatura farklı adreslere gitmesi gerekiyordu","kargo"),
       ("Siparişim üç gündür yolda görünüyor", "kargo"),
       ("Kartımdan iki kere para çekilmiş", "fatura"),
       ("Şifremi giriyorum ama beni içeri almıyor", "ariza"),
       ("Kargo ücreti ne kadar?", "bilgi"),
       ("Faturayı şirket adına kestirebilir miyim?", "fatura"),
       ("Btuona basınca hata veriyor", "ariza"),
       ("Fiyat listenizi gönderir misiniz?", "bilgi"),
       ("Hafta sonu açık mısınız?", "bilgi"),
       ("Süper, güncellediniz yine açılmıyor, bravo size", "ariza"),
       ("nerde kaldı bu ya", "kargo"),
       ("faturda ismm ynlş yzlmş", "fatura"),
       ("Paket geldi ama içindeki cihaz açılmıyor", "ariza"),
       ("Sizde çalışmak istiyorum, nereye başvurabilirim?", "bilgi"),
       ("Siparişimi iptal etmek istiyorum, vazgeçtim", "iptal"),
       ("Ürünü iade ettim ama param hâlâ hesabıma yatmadı", "iptal"),
       ("Sipariş vermedim ama kartımdan para çekilmiş", "fatura"),
    ("3 gündür kargo yolda, yarına gelmeyecekse iptal edin", "iptal"),
    ("Kulaklık bozuk geldi, iade etmek istiyorum", "iptal"),
    ("Paket geldi ama fatura içinden çıkmadı, ürün de çalışmıyor", "ariza"),
    ("İade ettim, param ne zaman yatar?", "iptal"),
    ("Kargo takip sayfası açılmıyor","ariza"),
    ("Ödeme yaparken hata verdi ama para çekildi","fatura"),
    ("Adresimi değiştirebilir miyim?","kargo"),
    ("Yanlış ürün göndermişsiniz","kargo"),
    ("Kapıda ödeme var mı?","bilgi"),
]
dogru = 0
cevapsiz = 0

for mesaj, cevap in mesajlar:
    cikan = None

    for deneme in range(3):          # en fazla 3 kez dene
        try:
            cikan = konu_bul_ai(mesaj)
            break                    # cevap geldi, denemeyi bırak
        except Exception as hata:
            print("Tekrar deneniyor:", mesaj, "|", type(hata).__name__)
            time.sleep(10)

    if cikan is None:
        cevapsiz = cevapsiz + 1
        print("CEVAPSIZ:", mesaj)
    elif cikan == cevap:
        dogru = dogru + 1
    else:
        print("YANLIŞ:", mesaj, "| beklenen:", cevap, "| çıkan:", cikan)

    time.sleep(5)

print("Doğru:", dogru, "/", len(mesajlar) - cevapsiz, "| Cevapsız:", cevapsiz)


#"Müşteri mesajlarının konusunu bulan bir program yazdım. Önce kelime aramayla denedim, "
#"14'te 6 bildi. Aynı mesajları bir dil modeline sordum, 14'te 14 bildi. Mesajlar az ve örnek olarak yazıldı, gerçek verilerle tekrar ölçülmesi gerekir."


#"19 mesajda kelime arama 7, model 19 bildi."
#" Örnekleri biz yazdık, gerçek müşteri mesajıyla henüz denenmedi."