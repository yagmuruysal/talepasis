from google import genai
from dotenv import load_dotenv

load_dotenv()
istemci = genai.Client()

cevap = istemci.interactions.create(
    model="gemini-3.5-flash",
    system_instruction="""Müşteri mesajını oku ve konusunu bul.
kargo: paket, teslimat veya gönderiyle ilgili sorunlar
fatura: fatura, ödeme, karttan para çekilmesi
ariza: uygulama veya ürün çalışmıyor, hata veriyor, giriş yapılamıyor
bilgi: fiyat, çalışma saati gibi genel sorular
Sadece şu dört kelimeden birini yaz: kargo, fatura, ariza, bilgi.
Küçük harf kullan, nokta veya açıklama ekleme.""",
    input="Paketim hâlâ gelmedi",
    timeout=30,
)

print(cevap.output_text)