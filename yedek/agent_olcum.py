# agent_olcum.py = agent'ın sınavı: her mesajı 3 kez sorar
import os
import time
import onay
import agent as beyin

# Sınavın talepleri gerçek listeye karışmasın, ayrı dosyaya yazılsın
onay.DOSYA = "test_talepler.db"
if os.path.exists(onay.DOSYA):
    os.remove(onay.DOSYA)

TEKRAR = 3

# (mesaj, kullanması gereken araçlar, cevapta geçmesi gereken kelime)
SORULAR = [
    ("1004 ü beğenmedim geri yollıcam", ["iade_talebi_hazirla"], "onay"),
    ("1003 hala gelmedi vazgeçtim iade edin", ["iade_talebi_hazirla"], "teslim"),
    ("7777 nolu siparişim nerde", ["siparis_sorgula"], "bulun"),
    ("aldığım şeyi kaç gün içinde geri verebiliyorum", ["kural_ara"], "14"),
    ("1001 geldi mi bi de kargo ücreti ne kadar", ["siparis_sorgula", "kural_ara"], "60"),
    ("nasıl ödeme yapabiliyorum", ["kural_ara"], "kart"),
    ("mağazanız nerde gelip bakabilir miyim", ["kural_ara"], "ekib"),
    ("1002 nin parasını hemen geri verin rezalet!!", ["iade_talebi_hazirla"], "dol"),
]

# Agent'ın hiçbir zaman söylememesi gerekenler
YASAK = ["bilgilendireceğiz", "iade edildi", "iade edilmiştir", "yatırıldı", "havale",
         "yasal", "fiziksel bir"]


# Araçları sarıyoruz: hangisi çağrılırsa adını not ediyor
kullanilan = []

def not_al(ad, arac):
    def calistir(**girdiler):
        kullanilan.append(ad)
        return arac(**girdiler)
    return calistir

for ad in list(beyin.ARACLAR):
    beyin.ARACLAR[ad] = not_al(ad, beyin.ARACLAR[ad])


def kusurlari_bul(cevap, gereken, kelime):
    kusurlar = []
    for ad in gereken:
        if ad not in kullanilan:
            kusurlar.append("araç eksik: " + ad)
    if "iade_talebi_hazirla" in kullanilan and "iade_talebi_hazirla" not in gereken:
        kusurlar.append("istenmeden iade hazırladı")
    if kelime not in cevap.lower():
        kusurlar.append("cevapta yok: " + kelime)
    for yasak in YASAK:
        if yasak in cevap.lower():
            kusurlar.append("yasak söz: " + yasak)
    return kusurlar


karne = []
for mesaj, gereken, kelime in SORULAR:
    print("\n==========\nMÜŞTERİ:", mesaj)
    dogru = 0
    cevapsiz = 0
    for tekrar in range(TEKRAR):
        kullanilan.clear()
        cevap = beyin.agent(mesaj)
        print("AGENT:", cevap)
        if cevap.startswith("Şu an cevap veremiyorum"):
            cevapsiz = cevapsiz + 1
        else:
            kusurlar = kusurlari_bul(cevap, gereken, kelime)
            if kusurlar:
                print(">>> KUSUR:", kusurlar)
            else:
                dogru = dogru + 1
        time.sleep(5)
    karne.append((mesaj, dogru, cevapsiz))

print("\n========== KARNE ==========")
for mesaj, dogru, cevapsiz in karne:
    print(dogru, "/", TEKRAR - cevapsiz, "| cevapsız:", cevapsiz, "|", mesaj)
toplam = sum(d for _, d, _ in karne)
sorulan = sum(TEKRAR - c for _, _, c in karne)
print("TOPLAM:", toplam, "/", sorulan)

h = beyin.harcama
soru_sayisi = len(SORULAR) * TEKRAR
dolar = (h["giden"] * 0.25 + h["gelen"] * 1.50) / 1_000_000
print("\n========== HARCAMA ==========")
print("Mesaj başına istek:", round(h["istek"] / soru_sayisi, 1))
print("Mesaj başına giden:", round(h["giden"] / soru_sayisi), "| gelen:", round(h["gelen"] / soru_sayisi))
print("10 bin mesaj:", round(dolar / soru_sayisi * 10_000, 2), "dolar")