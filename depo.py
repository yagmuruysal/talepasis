import sqlite3

def kaydet(mesaj, konu):
    b = sqlite3.connect("mesajlar.db")
    b.execute("""CREATE TABLE IF NOT EXISTS mesajlar (
        mesaj TEXT, konu TEXT,
        tarih TEXT DEFAULT (datetime('now', 'localtime')))""")
    b.execute("INSERT INTO mesajlar (mesaj, konu) VALUES (?, ?)", (mesaj, konu))
    b.commit()
    b.close()

def listele():
    b = sqlite3.connect("mesajlar.db")
    for satir in b.execute("SELECT tarih, konu, mesaj FROM mesajlar"):
        print(satir)
    b.close()

def ozet():
    b = sqlite3.connect("mesajlar.db")
    for satir in b.execute("SELECT konu, COUNT(*) FROM mesajlar GROUP BY konu"):
        print(satir)
    b.close()