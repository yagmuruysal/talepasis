import time
from langchain.chat_models import init_chat_model
from asistan import TARIF          # aynı talimat

model = init_chat_model("google_genai:gemini-3.1-flash-lite", timeout=30)

def konu_bul_lc(mesaj):
    baslangic = time.time()
    cevap = model.invoke([("system", TARIF), ("human", mesaj)])
    sure = time.time() - baslangic
    k = cevap.usage_metadata
    print("süre:", round(sure, 1), "sn | giden:", k["input_tokens"], "| gelen:", k["output_tokens"])
    return cevap.text.strip().lower()
