
import time
from google import genai
from dotenv import load_dotenv
from depo import kaydet

load_dotenv()
istemci = genai.Client()

TARIF = """Müşteri mesajını oku ve konusunu bul.
kargo: paket ve teslimat işleri
fatura: fatura ve ödeme işleri
ariza: uygulama veya ürün düzgün çalışmıyor
bilgi: genel sorular
Sadece şu dört kelimeden birini yaz: kargo, fatura, ariza, bilgi.
Küçük harf kullan, nokta veya açıklama ekleme."""







def konu_bul (mesaj):
    mesaj=mesaj .lower()

    if "kargo" in mesaj :
        return ("kargo")

    if "fatura" in mesaj:
        return ("fatura")

    if "çalışmıyor" in mesaj:
        return ("ariza")

    
    return ("bilgi")


def konu_bul_ai(mesaj):
    cevap = istemci.interactions.create(
        model="gemini-3.1-flash-lite",
        system_instruction=TARIF,
        input=mesaj,
        timeout=15,
    )
    return cevap.output_text.strip().lower()
   

def konu_bul_ai(mesaj):
    baslangic = time.time()
    cevap = istemci.interactions.create(
        model="gemini-3.1-flash-lite",
        system_instruction=TARIF,
        input=mesaj,
        timeout=30,
    )
    sure = time.time() - baslangic
    k = cevap.usage
    giden = k.total_input_tokens or 0
    gelen = (k.total_output_tokens or 0) + (k.total_thought_tokens or 0)
    print("süre:", round(sure, 1), "sn | giden:", giden, "| gelen:", gelen)
    return cevap.output_text.strip().lower()