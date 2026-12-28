
#cevapla.py = müşteriyle konuşan çalışan
#RAG SİSTEMİ
#Soru → arama.py (maddeyi bul) → cevapla.py (cevabı yaz) → Müşteri

import time
from arama import istemci, maddeleri_oku, sayilara_cevir, en_yakinlar

CEVAP_TARIFI = """Sen bir mağazanın müşteri destek asistanısın.
Sadece sana verilen maddelere dayanarak cevap ver, kendi bilgini ekleme.
Müşterinin verdiği gün ve tutarları maddedeki sınırla karşılaştır.
Cevap maddelerde yoksa sadece şunu yaz: Bu bilgi bende yok, ekibimize sormanız gerekiyor.
En fazla 2 kısa cümle yaz.
En son satıra kaynağı yaz. Örnek: Kaynak: Madde 1
Cevap maddelerde yoksa son satıra şunu yaz: Kaynak: yok"""


def cevap_yaz(soru, bulunan_maddeler):
    girdi = "MADDELER:\n" + "\n".join(bulunan_maddeler) + "\n\nMÜŞTERİ SORUSU:\n" + soru
    for deneme in range(3):
        try:
            cevap = istemci.interactions.create(
                model="gemini-3.1-flash-lite",
                system_instruction=CEVAP_TARIFI,
                input=girdi,
                timeout=30,
            )
            return cevap.output_text.strip()
        except Exception as hata:
            print("Tekrar deneniyor |", type(hata).__name__)
            time.sleep(10)
    return "CEVAPSIZ"


if __name__ == "__main__":
    sorular = [
        ("ürünü alalı 15 gün oldu hiç kullanmadım geri iade edebilir miyim?", "Madde 3"),
        ("kargo ücretine kadar?", "Madde 2"),
        ("kapıda ödeme mevcut mu?", "Madde 7"),
        ("hediye paketi yapıyor musunuz?", "yok"),
        ("10 ürün söyledim 9 tanesi geldi ne yapmalıyım?", "Madde 5"),
        ("iade ettim param ne zaman yatıcak?", "Madde 4"),
        ("taksit yapıyor musunuz?", "yok"),
    ]

    maddeler = maddeleri_oku()
    madde_sayilari = sayilara_cevir(["title: none | text: " + m for m in maddeler])
    soru_sayilari = sayilara_cevir(["task: search result | query: " + s for s, _ in sorular])

    dogru_kaynak = 0
    for (soru, beklenen), sayilar in zip(sorular, soru_sayilari):
        sonuc = en_yakinlar(sayilar, maddeler, madde_sayilari)
        cevap = cevap_yaz(soru, [madde for _, madde in sonuc])
        print("\nSORU:", soru)
        print(cevap)
        kaynak = cevap.split("Kaynak:")[-1].strip().rstrip(".")
        if beklenen in kaynak:
            dogru_kaynak = dogru_kaynak + 1
        else:
            print(">>> KAYNAK FARKLI | beklenen:", beklenen, "| çıkan:", kaynak)
        time.sleep(5)

    print("\nDoğru kaynak:", dogru_kaynak, "/", len(sorular))