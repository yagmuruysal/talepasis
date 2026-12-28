# Talep Asistanı

Müşteri mesajlarına mağaza kurallarına ve siparişe bakarak cevap veren,
iadeyi insan onayına sunan küçük bir yapay zeka projesi.

**Örnek:** "1001 numaralı siparişimi iade etmek istiyorum"
1. Agent iade aracını seçer.
2. Araç siparişe bakar: 8 gün önce teslim edilmiş, 14 günlük süre dolmamış.
3. Talep onay listesine yazılır, kararı insan verir.

## Nasıl çalışır?

Mesaj → `agent.py` → `araclar.py` → `arama.py` (kurallar) veya `onay.py` (iade) → cevap

- 14 günlük iade sınırı tarifte değil, kodda kontrol edilir.
- Agent iadeyi onaylayamaz, böyle bir aracı yoktur.
- İade cevapları hazır cümledir, modele yazdırılmaz.

## Sonuçlar

| Ölçüm | Sonuç |
|---|---|
| Konu bulma, kelime arama | 7 / 31 |
| Konu bulma, dil modeli | 31 / 31 |
| Kural arama, doğru madde ilk sırada | 5 / 5 |
| Agent, 10 soru x 3 tekrar | 30 / 30 |
| Agent, ortalama süre | 11,8 sn |
| Agent, 10 bin mesajın tahmini maliyeti | 3,48 $ |

Önceki bir sınavda otomatik puan 24 / 24 iken cevaplar okununca 2 uydurma
bulundu. Bu yüzden karne ekranında elle bulunan kusurlar ayrıca kaydediliyor.

## Sınırlar

- Tarifler bu sorulara bakılarak düzeltildi, hiç görülmemiş sorularla denenmedi.
- Mağaza, kurallar, siparişler ve mesajlar örnektir.
- Agent konuşmayı hatırlamaz ve müşterinin kimliğini doğrulamaz.
- Bazı cevaplar 20 saniyeden uzun sürüyor.
- Konu bulma henüz agent'a bağlı değil.

## Kurulum

1. `pip install -r requirements.txt`
2. `.env` dosyasına `GEMINI_API_KEY=anahtarınız` yazın

## Çalıştırma

| Komut | Ne yapar? |
|---|---|
| `python agent.py` | Agent'ı örnek mesajlarla dener |
| `python onay.py` | Bekleyen iadeleri onaylatır |
| `python agent_olcum.py` | Agent sınavını yapar |
| `python panel.py` | Karne ekranını açar |
| `python olcum.py` | Konu bulma sınavını yapar |
| `python arayuz.py` | Konu bulma ekranını açar |
| `uvicorn servis:app --reload` | Konu bulma API'sini başlatır |

Öğrenmek için, yapay zeka desteğiyle adım adım geliştirdim.