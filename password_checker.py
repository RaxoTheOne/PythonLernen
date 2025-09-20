# Benutzer nach einem Passwort fragen
password = input("Bitte geben Sie ein Passwort ein: ")

# Länge prüfen
if len(password) >= 8:
    print("✅ Passwort ist mindestens 8 Zeichen lang.")
else:
    print("❌ Passwort ist nicht mindestens 8 Zeichen lang.")

# Zahl prüfen
hat_zahl1 = False
for zeichen in password:
    if zeichen.isdigit():
        hat_zahl1 = True
        break
if hat_zahl1:
    print("✅ Passwort enthält mindestens eine Zahl.")
else:
    print("❌ Passwort enthält keine Zahl.")
