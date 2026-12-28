# Talep Asistanı

Müşteri mesajını okuyup hangi ekibin çözeceğini bulan ve mağaza kurallarına
bakarak cevap yazan küçük bir yapay zeka projesi.

**Örnek:** "İade ettim, param ne zaman yatar?"
1. Konu: `iptal`
2. İlgili kural: Madde 4 (iade parası 7 iş günü içinde yatırılır)
3. Müşteriye kaynağıyla birlikte cevap

## Nasıl çalışır?

Mesaj → konusunu bul (`asistan.py`)

Soru → ilgili kuralı bul (`arama.py`) → kurala bakıp cevap yaz (`cevapla.py`)

İki bölüm şu an ayrı çalışıyor, henüz birbirine bağlanmadı.

Konular: kargo, fatura, ariza, iptal, bilgi

## Sonuçlar

### Konu bulma (31 mesaj)

| Yöntem | Doğru |
|---|---|
| Kelime arama | 7 / 31 |
| Dil modeli, ilk tarif | 30 / 31 |
| Dil modeli, yeni tarif | 31 / 31 |

### Kural arama (cevabı belgede olan 5 soru)

Doğru kural 5 sorunun 5'inde de ilk sırada geldi.

### Bu sonuçların sınırları

- Yeni tarif bu 31 mesajdaki hatalara bakılarak yazıldı. Modelin hiç görmediği
  mesajlarla henüz denenmedi.
- İki tarif arasındaki fark tek mesaj, bu yüzden kesin bir iyileşme sayılmaz.
- Mesajlar örnek olarak yazıldı, gerçek müşteri verisi değil.
- Kelime arama yönteminde "iptal" konusu yok, o mesajları bilemiyor.
- `kurallar.md` içindeki mağaza kuralları kurgudur.

## Kurulum

1. `pip install -r requirements.txt`
2. `.env` dosyasına `GEMINI_API_KEY=anahtarınız` yazın

## Çalıştırma

| Komut | Ne yapar? |
|---|---|
| `python arayuz.py` | Konu bulma ekranını açar |
| `uvicorn servis:app --reload` | API'yi başlatır: http://127.0.0.1:8000/docs |
| `python olcum.py` | Konu bulmayı 31 mesajla ölçer |
| `python arama.py` | Kural aramayı dener |
| `python cevapla.py` | Kurallara bakarak cevap yazar |

## Dosyalar

| Dosya | Görevi |
|---|---|
| `asistan.py` | Mesajın konusunu bulur |
| `arama.py` | Soruya en yakın kuralları bulur |
| `cevapla.py` | Bulunan kurallara bakıp cevap yazar |
| `kurallar.md` | Örnek mağaza kuralları |
| `servis.py` | API |
| `arayuz.py` | Gradio ekranı |
| `depo.py` | API'ye gelen mesajları SQLite'a kaydeder |
| `olcum.py` | Konu bulmanın doğruluğunu ölçer |
| `maliyet.py` | Mesaj başına maliyeti hesaplar |

## Sıradaki adımlar

- [ ] Hiç görülmemiş 20 mesajla test
- [ ] Yazılan cevapların kurallara uygunluğunu ölçme
- [ ] Sipariş sorgulayan, para iadesinde insan onayı isteyen agent
- [ ] Sonuçları gösteren dashboard

Öğrenmek için, yapay zeka desteğiyle adım adım geliştirdim.