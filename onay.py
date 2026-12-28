# onay.py = insan onayı masası: iade talepleri buraya düşer, kararı insan verir
import sqlite3

DOSYA = "talepler.db"
BEKLIYOR = "İNSAN ONAYI BEKLİYOR"


def baglan():
    b = sqlite3.connect(DOSYA)
    b.execute("""CREATE TABLE IF NOT EXISTS talepler (
        siparis_no TEXT PRIMARY KEY, urun TEXT, durum TEXT,
        tarih TEXT DEFAULT (datetime('now', 'localtime')))""")
    return b


# Agent bunu kullanır: talep ekler, karar veremez
def talep_ekle(siparis_no, urun):
    b = baglan()
    b.execute("INSERT OR IGNORE INTO talepler (siparis_no, urun, durum) VALUES (?, ?, ?)",
              (siparis_no, urun, BEKLIYOR))
    b.commit()
    durum = b.execute("SELECT durum FROM talepler WHERE siparis_no = ?", (siparis_no,)).fetchone()[0]
    b.close()
    return durum


def bekleyenler():
    b = baglan()
    satirlar = b.execute("SELECT siparis_no, urun, tarih FROM talepler WHERE durum = ?", (BEKLIYOR,)).fetchall()
    b.close()
    return satirlar


# Bunu sadece insan kullanır, agent'a araç olarak VERMİYORUZ
def karar_ver(siparis_no, karar):
    b = baglan()
    b.execute("UPDATE talepler SET durum = ? WHERE siparis_no = ? AND durum = ?", (karar, siparis_no, BEKLIYOR))
    b.commit()
    b.close()


if __name__ == "__main__":
    liste = bekleyenler()
    print("Bekleyen talep:", len(liste))
    for siparis_no, urun, tarih in liste:
        print("\nSipariş", siparis_no, "|", urun, "|", tarih)
        secim = input("Onaylamak için sipariş numarasını yaz (h = reddet, boş = sonra): ").strip().lower()
        if secim == siparis_no:
            karar_ver(siparis_no, "ONAYLANDI")
            print("Onaylandı")
        elif secim == "h":
            karar_ver(siparis_no, "REDDEDİLDİ")
            print("Reddedildi")
        else:
            print("Sonraya bırakıldı")