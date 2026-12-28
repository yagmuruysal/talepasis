
import time
from google import genai
from dotenv import load_dotenv


load_dotenv()
istemci = genai.Client()


#---------------------------TARİF


#TARIF = """Müşteri mesajını oku ve konusunu bul.
##kargo: paket ve teslimat işleri
#fatura: fatura ve ödeme işleri
#ariza: uygulama veya ürün düzgün çalışmıyor
#bilgi: diğer dört konuya girmeyen genel sorular
#iptal: sipariş iptali, ürün iadesi ve iade edilen ürünün para iadesi
#Sadece şu beş kelimeden birini yaz: kargo, fatura, ariza, bilgi, iptal.
#Küçük harf kullan, nokta veya açıklama ekleme."""



TARIF = """Müşteri mesajını oku ve bu mesajı hangi ekibin çözeceğini bul.
kargo: teslimat, gecikme, adres değişikliği, yanlış veya eksik ürün gönderimi
fatura: fatura işleri, karttan para çekilmesi, hatalı ödeme
ariza: ürün, site veya uygulama çalışmıyor, giriş yapılamıyor, sipariş verilemiyor
iptal: sipariş iptali, ürün iadesi ve iade edilen ürünün para iadesi
bilgi: fiyat, ücret, çalışma saati, iş başvurusu gibi genel sorular
Müşterinin parası çekildiyse ve sipariş iptali veya iade istemiyorsa fatura yaz.
Müşteri açıkça iptal veya iade istiyorsa iptal yaz.
Sadece şu beş kelimeden birini yaz: kargo, fatura, ariza, bilgi, iptal.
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
    cikti = cevap.output_text.strip().lower()
    girdi = mesaj.strip().lower()

    print("süre:", round(sure, 1), "sn | giden:", giden, "| gelen:", gelen,  "| soru:", girdi , "| çıktı:",cikti )
    return cevap.output_text.strip().lower()

