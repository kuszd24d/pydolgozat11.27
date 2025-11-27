import math

print("Kör vagy négyzet?")
valasztas=input().lower()

if valasztas == "kör":
    a=float(input("Add meg a kör sugarát: "))
    terulet = math.pi * a ** 2
    print(f"A kör területe: {terulet:.2f}")
elif valasztas=="négyzet":
    oldal=float(input("Add meg a négyzet oldalának hosszát: "))
    terulet=oldal ** 2
    print(f"A négyzet területe: {terulet:.2f}")
else:
    print("Érvénytelen választás!")
