absender = input("wer ist der Absender? ")


def generate_newsletter(absender):
    name = input("An wen geht diese Nachricht? ")
    print(f"Hallo {name}")
    print("")
    print("Mit dieser E-Mail möchte ich dir meine neue Adresse mitteilen.")
    print("")
    print("Carstennstraße 9a")
    print("12205 Berlin")
    print("Viele Grüße")
    print("")
    print(f"{absender}")


generate_newsletter(absender)
generate_newsletter(absender)
generate_newsletter(absender)
generate_newsletter(absender)
