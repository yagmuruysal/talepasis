import time
from asistan import konu_bul_ai


mesajlar = [
    ("Kargom nerede kaldı?", "kargo"),
       ("Paketim hâlâ gelmedi", "kargo"),
       ("Ekran dondu, hiçbir şey yapamıyorum", "ariza"),
       ("fatruam kargoyla beraber gelmedi","fatura"),
       ("karogyu siparşi vermedim","kargo"),
       ("kargom ve fatura farklı adreslere gitmesi gerekiyordu","kargo"),
       ("Siparişim üç gündür yolda görünüyor", "kargo"),
       ("Kartımdan iki kere para çekilmiş", "fatura"),
       ("Şifremi giriyorum ama beni içeri almıyor", "ariza"),
       ("Kargo ücreti ne kadar?", "kargo"),
       ("Faturayı şirket adına kestirebilir miyim?", "fatura"),
       ("Btuona basınca hata veriyor", "ariza"),
       ("Fiyat listenizi gönderir misiniz?", "bilgi"),
       ("Hafta sonu açık mısınız?", "bilgi"),
       ("Süper, güncellediniz yine açılmıyor, bravo size", "ariza"),
       ("nerde kaldı bu ya", "kargo"),
       ("faturda ismm ynlş yzlmş", "fatura"),
       ("Paket geldi ama içindeki cihaz açılmıyor", "ariza"),
       ("Sizde çalışmak istiyorum, nereye başvurabilirim?", "bilgi"),
]

dogru = 0
for mesaj, cevap in mesajlar:
    cikan = konu_bul_ai(mesaj)
    
    if cikan == cevap:
        dogru = dogru + 1
    else:
        print("YANLIŞ:", mesaj, "| beklenen:", cevap, "| çıkan:", cikan)
    time.sleep(5)

print("Doğru:", dogru, "/", len(mesajlar))



#"Müşteri mesajlarının konusunu bulan bir program yazdım. Önce kelime aramayla denedim, "
#"14'te 6 bildi. Aynı mesajları bir dil modeline sordum, 14'te 14 bildi. Mesajlar az ve örnek olarak yazıldı, gerçek verilerle tekrar ölçülmesi gerekir."


#"19 mesajda kelime arama 7, model 19 bildi."
#" Örnekleri biz yazdık, gerçek müşteri mesajıyla henüz denenmedi."