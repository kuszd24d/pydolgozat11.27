osszeg = float(input("Kérem az összeget(Ft): "))
if osszeg < 10000:
    print("nincs kedvezmény")
elif osszeg >= 10000 and osszeg < 20000:
    print("5% kedvezmény")
    osszeg = osszeg * 0.95
    print("Fizetendő összeg:", osszeg, "Ft")
elif osszeg >= 20000:
    print("10% kedvezmény")
    osszeg = osszeg * 0.90
    print("Fizetendő összeg:", osszeg, "Ft")
