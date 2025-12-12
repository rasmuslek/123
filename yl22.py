import random
kpk = ["kivi", "paber", "käärid"]
play = "y"
while play == "y":
    userChoice = str(input("Vali kas kivi, paber või käärid: "))
    computerChoice = random.choice(kpk)
    print(f"Sina valisid {userChoice}, arvuti valis {computerChoice}.")
    if userChoice == computerChoice:
        print("See on viik.")
    elif userChoice == "kivi":
        if computerChoice == "käärid":
            print("Sa võitsid.")
        if computerChoice == "paber":
            print("Sa kaotasid.")
    elif userChoice == "paber":
        if computerChoice == "käärid":
            print("Sa kaotasid.")
        if computerChoice == "kivi":
            print("Sa võitsid.")
    elif userChoice == "käärid.":
        if computerChoice == "paber":
            print("Sa võitsid.")
        if computerChoice == "kivi":
            print("Sa kaotasid.")
    else:
        print("Error.")
    play = str(input("Kas sa soovid jätkata (y, n): "))