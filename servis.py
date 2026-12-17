from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from asistan import konu_bul_ai
from depo import kaydet

app = FastAPI()

class Istek(BaseModel):
    mesaj: str = Field(min_length=3, max_length=2000)

@app.post("/analiz")
def analiz(istek: Istek):
    try:
        konu = konu_bul_ai(istek.mesaj)
    except Exception as hata:
        print("HATA:", hata)
        raise HTTPException(503, "Şu an cevap veremiyoruz, biraz sonra tekrar deneyin.")
    kaydet(istek.mesaj, konu)
    return {"konu": konu}