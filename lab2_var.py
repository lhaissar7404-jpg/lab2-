try:
    a = float(input("Premier nombre : "))
    b = float(input("Deuxième nombre : "))

    operation = input("Choisir une opération (+, -, *, /) : ")

    if operation == "+":
        resultat = a + b
    elif operation == "-":
        resultat = a - b
    elif operation == "*":
        resultat = a * b
    elif operation == "/":
        if b == 0:
            print("Erreur : division par zéro.")
        else:
            resultat = a / b
    else:
        print("Opérateur invalide.")

    if operation in ["+", "-", "*"] or (operation == "/" and b != 0):
        print(f"{a} {operation} {b} = {resultat}")

except ValueError:
    print("Erreur : veuillez entrer des nombres valides.")