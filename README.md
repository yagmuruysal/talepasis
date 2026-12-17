# Talep Asistanı

Müşteri mesajını okuyup konusunu bulan küçük bir yapay zeka servisi.
Konular: kargo, fatura, arıza, bilgi.

## Sonuç

| Yöntem | Doğru |
|---|---|
| Kelime arama | 7 / 19 |
| Dil modeli (Gemini) | 19 / 19 |

Test mesajları az ve örnek olarak yazıldı. Gerçek müşteri verisiyle henüz ölçülmedi.

## Çalıştırma

1. `pip install -r requirements.txt`
2. `.env` dosyasına `GEMINI_API_KEY=anahtarınız` yazın
3. `uvicorn servis:app --reload`
4. http://127.0.0.1:8000/docs

## Dosyalar

- `asistan.py`: konuyu bulur
- `servis.py`: API
- `depo.py`: sonuçları SQLite'a kaydeder
- `olcum.py`: doğruluğu ölçer

Öğrenmek için, yapay zeka desteğiyle adım adım geliştirdim.