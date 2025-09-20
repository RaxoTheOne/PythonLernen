todos = ["Sex", "Ficken", "Pussy"]

for _ in range(100):
    newitem = input("Was möchtest du hinzufügen? ")
    todos.append(newitem)
    print("Meine Liste hat diese Elenente:")

    for todo in todos:
        print(f"- {todo}")

print("Programm beendet")
