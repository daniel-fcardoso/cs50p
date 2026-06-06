name = input("whats your name: ")

match name:
    case "Harry"  | "Hermione" | "Ron":
        print("Grynfdor")
    case "Draco":
        print("Slyrherin")
    case _:
        print("Who")


