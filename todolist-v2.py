todos = []


for _ in range(100):
    print("Was willst du tun?")
    print("(1) ToDos anzeigen")
    print("(2) ToDos hinzufügen")

    option = input("Bitte wähle eine Option: ")

    if int(option) == 1:
        print("Meine Liste hat diese Elenente:")

        for todo in todos:
            print(f"- {todo}")

    if int(option) == 2:
        newitem = input("Was möchtest du hinzufügen? ")
        todos.append(newitem)

    print("")
    print("")

print("Programm beendet")
