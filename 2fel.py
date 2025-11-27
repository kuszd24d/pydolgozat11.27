print("felhasználó név:")
username = input()
print("jelszó:")  
password = input()
if username == "admin" and password == "1234":
    print("Belépés engedélyezve")
else:
    if username != "admin":
        print("Hibás felhasználónév")
    if password != "1234":
        print("Hibás jelszó")
    if username != "admin" and password != "1234":
        print("Hibás adatok")
