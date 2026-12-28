
#kurallar.md ulaşıp teyit eder. kurallar.md ulaşan dosya arama.py dosyasıdır.  
# arama.py = kural defterini karıştıran çalışan

from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
istemci = genai.Client()


# 1) PARÇALA: her madde bir parça
#CHUNKİNG

def maddeleri_oku():
    with open("kurallar.md", encoding="utf-8") as dosya:
        return [satir.strip() for satir in dosya if satir.startswith("Madde")]


# 2) SAYILARA ÇEVİR: her metin, anlamını temsil eden bir sayı listesi olur
#EMBEDDİNG

def sayilara_cevir(metinler):
    cevap = istemci.models.embed_content(
        model="gemini-embedding-2",
        contents=[types.Content(parts=[types.Part(text=m)]) for m in metinler],
        config=types.EmbedContentConfig(output_dimensionality=768),
    )
    return [e.values for e in cevap.embeddings]


# 3) KARŞILAŞTIR: puan ne kadar yüksekse anlamlar o kadar yakın
def benzerlik(a, b):
    carpim = sum(x * y for x, y in zip(a, b))
    boy_a = sum(x * x for x in a) ** 0.5
    boy_b = sum(y * y for y in b) ** 0.5
    return carpim / (boy_a * boy_b)


# 4) ARA: soruya en yakın 3 maddeyi getir
def en_yakinlar(soru_sayilari, maddeler, madde_sayilari, kac=3):
    puanlar = []
    for madde, sayilar in zip(maddeler, madde_sayilari):
        puanlar.append((benzerlik(soru_sayilari, sayilar), madde))
    puanlar.sort(reverse=True)
    return puanlar[:kac]


if __name__ == "__main__":
    sorular = [
        ("ürünü alalı 15 gün oldu hiç kullanmadım geri iade edebilir miyim?", "Madde 3"),
        ("kargo ücretine kadar?", "Madde 2"),
        ("kapıda ödeme mevcut mu?", "Madde 7"),
        ("hediye paketi yapıyor musunuz?", None),
        ("10 ürün söyledim 9 tanesi geldi ne yapmalıyım?", "Madde 5"),
        ("iade ettim param ne zaman yatıcak?", "Madde 4"),
        ("taksit yapıyor musunuz?", None),
    ]

    maddeler = maddeleri_oku()
    madde_sayilari = sayilara_cevir(["title: none | text: " + m for m in maddeler])
    soru_sayilari = sayilara_cevir(["task: search result | query: " + s for s, _ in sorular])

    bulunan = 0
    cevabi_olan = 0
    for (soru, beklenen), sayilar in zip(sorular, soru_sayilari):
        print("\nSORU:", soru, "| beklenen:", beklenen or "belgede yok")
        sonuc = en_yakinlar(sayilar, maddeler, madde_sayilari)
        for puan, madde in sonuc:
            print("  ", round(puan, 2), madde)
        if beklenen:
            cevabi_olan = cevabi_olan + 1
            if any(madde.startswith(beklenen + ":") for _, madde in sonuc):
                bulunan = bulunan + 1

    print("\nDoğru madde ilk 3'te:", bulunan, "/", cevabi_olan)