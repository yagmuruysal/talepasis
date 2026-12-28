# araclar.py = agent'ın elleri: siparişe bakar, iade talebi hazırlar
from datetime import date
from onay import talep_ekle
from arama import maddeleri_oku, sayilara_cevir, en_yakinlar

BUGUN = date(2026, 12, 28)      # test hep aynı sonucu versin diye sabit
IADE_SURESI = 14                # kurallar.md, Madde 3

# Örnek siparişler (kurgudur)
SIPARISLER = {
    "1001": {"urun": "Kulaklık", "tutar": 900, "teslim": date(2026, 12, 20)},
    "1002": {"urun": "Klavye", "tutar": 650, "teslim": date(2026, 12, 13)},
    "1003": {"urun": "Mouse", "tutar": 400, "teslim": None},
    "1004": {"urun": "Çanta", "tutar": 1200, "teslim": date(2026, 12, 14)},
}

# İadede müşteriye söylenecek cümleler: model kendisi yazmaz
IADE_MESAJLARI = {
    "İNSAN ONAYI BEKLİYOR": "İade talebiniz alındı, ekibimizin onayını bekliyor.",
    "ONAYLANDI": "İade talebiniz onaylandı. İade parası, ürün depomuza ulaştıktan sonra 7 iş günü içinde yatırılır.",
    "REDDEDİLDİ": "İade talebiniz onaylanmadı. Ayrıntılar için ekibimizle iletişime geçebilirsiniz.",
}

# ARAÇ 1: sadece bakar, hiçbir şeyi değiştirmez
def siparis_sorgula(siparis_no):
    siparis = SIPARISLER.get(siparis_no)
    if siparis is None:
        return {"hata": "Sipariş bulunamadı"}
    if siparis["teslim"] is None:
        return {"urun": siparis["urun"], "durum": "henüz teslim edilmedi"}
    gun = (BUGUN - siparis["teslim"]).days
    return {"urun": siparis["urun"], "durum": "teslim edildi", "kac_gun_once": gun}


# ARAÇ 2: iadeyi YAPMAZ, sadece insan onayına hazırlar
def iade_talebi_hazirla(siparis_no):
    bilgi = siparis_sorgula(siparis_no)
    if "hata" in bilgi:
        return {"mesaj": "Bu numarayla bir sipariş bulunamadı. Sipariş numaranızı kontrol eder misiniz?"}
    if bilgi["durum"] != "teslim edildi":
        return {"mesaj": "Ürün henüz teslim edilmediği için iade talebi oluşturulamıyor. Ekibimizle iletişime geçebilirsiniz."}
    if bilgi["kac_gun_once"] > IADE_SURESI:
        return {"mesaj": "14 günlük iade süresi dolduğu için iade talebi oluşturulamıyor. Ekibimizle iletişime geçebilirsiniz."}
    durum = talep_ekle(siparis_no, bilgi["urun"])
    return {"mesaj": IADE_MESAJLARI[durum]}

# ARAÇ 3: kural defterinde arar (RAG), hiçbir şeyi değiştirmez
def kural_ara(soru):
    maddeler = maddeleri_oku()
    metinler = ["title: none | text: " + m for m in maddeler]
    metinler.append("task: search result | query: " + soru)
    sayilar = sayilara_cevir(metinler)
    sonuc = en_yakinlar(sayilar[-1], maddeler, sayilar[:-1])
    return {"maddeler": [madde for _, madde in sonuc]}


if __name__ == "__main__":
    for no in ["1001", "1002", "1003", "1004", "9999"]:
        print("\nSipariş", no)
        print("  sorgu:", siparis_sorgula(no))
        print("  iade :", iade_talebi_hazirla(no))
    print("\nKural:", kural_ara("kapıda ödeme var mı?"))