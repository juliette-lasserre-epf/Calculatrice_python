from operation import add, sous, mult, div

def calculatrice():
    print ("----Ma Calculatrice----")
    while True:
        print("\n1. Addition")
        print("2. Soustraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Quitter")
        choix = input("\nChoisissez une opération (1-5): ")

        if choix == '5':
            print ("Au revoir!")
            break
        if choix not in ['1', '2', '3', '4']:
            print("Choix invalide. Veuillez réessayer.")
            continue
        try:
            a = float(input("Entrez le premier nombre: "))
            b = float(input("Entrez le deuxième nombre: "))
        except ValueError:
            print("Erreur: Veuillez entrer des nombres valides.")
            continue

        if choix == '1':
            print("Résultat:", add(a, b))
        elif choix == '2':
            print("Résultat:", sous(a, b))
        elif choix == '3':
            print("Résultat:", mult(a, b))
        elif choix == '4':
            try: 
                result = div(a, b)
                print("Résultat:", result)
            except ValueError as e:
                print("Erreur:", e)

if __name__ == "__main__":
    calculatrice()