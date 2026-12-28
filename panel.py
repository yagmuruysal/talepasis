# panel.py = karne ekranı: agent_olcum.py'nin sakladığı sonuçları gösterir
# Modele gitmez, para harcamaz. Çalıştır: python3 panel.py
import html
import json
import gradio as gr
import onay

SONUC_DOSYASI = "sonuclar.json"


def oku():
    with open(SONUC_DOSYASI, encoding="utf-8") as dosya:
        return json.load(dosya)


def puan(sinav):
    cevaplar = sinav["cevaplar"]
    return sum(not c["kusurlar"] for c in cevaplar), len(cevaplar)


# 1) ÜSTTEKİ KUTULAR
def kutular(sinav):
    dogru, toplam = puan(sinav)
    kusur = sinav["okuyunca_kusur"]
    sureler = [c["sure"] for c in sinav["cevaplar"] if c["sure"] is not None]
    dolar = sinav["dolar_10bin"]
    bilgiler = [
        ("Karne (otomatik)", f"{dogru} / {toplam}"),
        ("Okuyunca bulunan kusur", "okunmadı" if kusur is None else kusur),
        ("Ortalama süre", f"{sum(sureler) / len(sureler):.1f} sn" if sureler else "ölçülmedi"),
        ("10 bin mesaj", f"{dolar} $" if dolar is not None else "ölçülmedi"),
        ("Onay bekleyen iade", len(onay.bekleyenler())),
    ]
    return "<div class='kutular'>" + "".join(
        f"<div class='kutu'><span>{ad}</span><b>{deger}</b></div>" for ad, deger in bilgiler) + "</div>"


# 2) SORU SORU KARNE
def sorular(sinav):
    gruplar = {}
    for c in sinav["cevaplar"]:
        gruplar.setdefault(c["mesaj"], []).append(not c["kusurlar"])
    satirlar = ""
    for mesaj, sonuclar in sorted(gruplar.items(), key=lambda g: sum(g[1]) / len(g[1])):
        yuzde = 100 * sum(sonuclar) / len(sonuclar)
        satirlar += (f"<div class='satir'><span>{html.escape(mesaj)}</span>"
                     f"<div class='yol'><div class='cubuk' style='width:{yuzde}%'></div></div>"
                     f"<b>{sum(sonuclar)} / {len(sonuclar)}</b></div>")
    return "<h3>Hangi soruda takılıyor?</h3>" + satirlar


# 3) SINAVLAR ARASI KARŞILAŞTIRMA
def gecmis_tablosu():
    tablo = []
    for sinav in oku():
        dogru, toplam = puan(sinav)
        kusur = sinav["okuyunca_kusur"]
        tablo.append([sinav["tarih"], f"{dogru} / {toplam}", "okunmadı" if kusur is None else str(kusur)])
    return tablo


# 4) CEVAPLARIN KENDİSİ
def cevap_tablosu(sinav, sadece_kusurlu):
    return [[c["mesaj"], c["cevap"], ", ".join(c["kusurlar"]) or "yok"]
            for c in sinav["cevaplar"] if c["kusurlar"] or not sadece_kusurlu]


def goster(no, sadece_kusurlu):
    sinav = oku()[no]
    return kutular(sinav), sorular(sinav), gecmis_tablosu(), cevap_tablosu(sinav, sadece_kusurlu)


def kusur_kaydet(no, sayi, sadece_kusurlu):
    hepsi = oku()
    hepsi[no]["okuyunca_kusur"] = int(sayi or 0)
    with open(SONUC_DOSYASI, "w", encoding="utf-8") as dosya:
        json.dump(hepsi, dosya, ensure_ascii=False, indent=1)
    return goster(no, sadece_kusurlu)


STIL = """
.kutular {display:flex; flex-wrap:wrap; gap:12px}
.kutu {flex:1; min-width:150px; padding:14px 16px; border:1px solid var(--border-color-primary); border-radius:8px}
.kutu span {display:block; font-size:13px; opacity:0.75}
.kutu b {font-size:24px; font-weight:600}
.satir {display:grid; grid-template-columns:minmax(0,2fr) minmax(0,3fr) 50px; gap:14px; align-items:center; padding:6px 0}
.yol {height:10px; background:var(--border-color-primary); border-radius:4px}
.cubuk {height:10px; background:#2a78d6; border-radius:4px}
"""

if __name__ == "__main__":
    sinavlar = [(s["tarih"], i) for i, s in enumerate(oku())]
    with gr.Blocks(title="Talep Asistanı Karnesi") as ekran:
        gr.Markdown("# Talep Asistanı Karnesi")
        with gr.Row():
            secim = gr.Dropdown(sinavlar, value=sinavlar[-1][1], label="Hangi sınav?")
            kusurlu = gr.Checkbox(label="Sadece kusurlu cevapları göster")
        ust = gr.HTML()
        orta = gr.HTML()
        gr.Markdown("### Sınavlar arası karşılaştırma")
        tablo1 = gr.Dataframe(headers=["Sınav", "Karne", "Okuyunca bulunan kusur"], interactive=False)
        gr.Markdown("### Cevaplar: puana güvenme, oku")
        tablo2 = gr.Dataframe(headers=["Müşteri", "Agent", "Otomatik bulunan kusur"], wrap=True, interactive=False,
                              column_widths=["25%", "50%", "25%"])
        with gr.Row():
            sayi = gr.Number(label="Okudum, kaç kusur buldum?", value=0, precision=0, minimum=0)
            dugme = gr.Button("Kaydet")
        cikti = [ust, orta, tablo1, tablo2]
        ekran.load(goster, [secim, kusurlu], cikti)
        secim.change(goster, [secim, kusurlu], cikti)
        kusurlu.change(goster, [secim, kusurlu], cikti)
        dugme.click(kusur_kaydet, [secim, sayi, kusurlu], cikti)
    ekran.launch(css=STIL, inbrowser=True)
