giden = 104      # kendi sayın
gelen = 2        # kendi sayın

bir_mesaj = (giden * 0.25 + gelen * 1.50) / 1_000_000
print("1 mesaj  :", f"{bir_mesaj:.6f}", "dolar")
print("10 bin   :", round(bir_mesaj * 10_000, 2), "dolar")