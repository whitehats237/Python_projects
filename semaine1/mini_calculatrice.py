def calculatrice(a, b, operation):
    if operation == 'addition':
        return a + b 
    if operation == 'sustraction':
        return a - b 
    if operation == 'multiplication':
        return a * b 
    if operation == 'division':
        return a / b 

def main():
    print("Bienvenue dans la mini-calculatrice!")
    a = float(input("Entrez le premier nombre: "))
    b = float(input("Entrez le deuxième nombre: "))
    operation = input("Entrez l'opération (addition, sustraction, multiplication, division): ")
    
    try:
        resultat = calculatrice(a, b, operation)
        print(f"Le résultat de l'opération est: {resultat}")
    except ZeroDivisionError:
        print("Erreur: Division par zéro n'est pas permise.")
    except Exception as e:
        print(f"Erreur: {e}")

if __name__ == "__main__":
    main()
    