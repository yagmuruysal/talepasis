import gradio as gr
from asistan import istemci, TARIF, konu_bul_ai



sonuc = istemci.models.count_tokens(
    model="gemini-3.1-flash-lite",
    contents=TARIF
)

print("TARIF token sayısı:", sonuc.total_tokens)

demo = gr.Interface(
    fn=konu_bul_ai,
    inputs=gr.Textbox(label="Müşteri mesajını yaz"),
    outputs=gr.Textbox(label="AI tarafından belirlenen kategori"),
    title="AI Müşteri Mesajı Sınıflandırma",
    description="Mesajın konusunu yapay zekâ ile belirleyin."
)

demo.launch()