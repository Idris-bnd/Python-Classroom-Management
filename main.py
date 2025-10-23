import json
import os

def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

eleves = ''
with open('class.json', 'r') as file:
    eleves = json.load(file)


def user_pick_an_action():
    clear_terminal()
    print("Que voulez-vous faire ?")
    print("1. Voir tous les elèves")
    print("2. Voir la moyenne d'un elève")
    print("3. Ajouter un elève")
    print("4. Quitter")

    choix = input("Entrez le numéro de votre choix (1-4) : ")
    return choix

def print_separator():
    print("-----------------")
    return

def get_students():
    clear_terminal()
    print_separator()
    for eleve in eleves:
        print(f"l'elève {eleve} a une moyenne de {eleves[eleve]['note']}, son appréciation trimestrielle est \"{eleves[eleve]['appreciation']}\"")
    print_separator()
    input("Appuyez sur entrée pour revenir au menu.")
    return

def see_a_student_average():
    clear_terminal()
    print_separator()
    noms_eleves = list(eleves.keys())

    for i, nom in enumerate(noms_eleves, start=1):
        print(f"{i}. {nom}")

    numero_eleve_choisi = int(input(f"Entrez le numéro correspondant à l'élève (1-{len(noms_eleves)}) : "))


    print_separator()

    if (numero_eleve_choisi > len(noms_eleves)):
        see_a_student_average()
        return

    eleve = noms_eleves[numero_eleve_choisi - 1]

    if eleve:
        print(f"L'elève {eleve} à une moyenne de {eleves[eleve]['note']}")
    else:
        see_a_student_average()
        return

    print_separator()
    input("Appuyez sur entrée pour revenir au menu.")
    return

def add_a_student():
    clear_terminal()
    print_separator()
    student_name = input("Quel est le nom de l'elève ?")
    student_average = input("Quel est la moyenne de l'elève ?")
    student_appreciation = input("Quel est son appréciation trimestrielle ?")

    eleves[student_name] = {
        "note": student_average,
        "appreciation": student_appreciation
    }
    
    with open('class.json', 'w+') as file:
        json.dump(eleves, file)

    input(f"{student_name} a bien été ajouté ! Appuyez sur entrée pour revenir au menu")
    print_separator()

def main():
    while True:
        choix = user_pick_an_action()

        if choix == "1":
            print("Vous avez choisi : Voir tous les elèves.")
            get_students()

        elif choix == "2":
            print("Vous avez choisi : Voir la moyenne d'un elève.")
            see_a_student_average()

        elif choix == "3":
            print("Vous avez choisi : Ajouter un elève.")
            add_a_student()
        
        elif choix == "4":
            clear_terminal()
            print("Vous avez choisi de quitter. Au revoir !")
            break

        else:
            print("Choix invalide, veuillez entrer un numéro entre 1 et 4.\n")

main()
