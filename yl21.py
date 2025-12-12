import random
guessingNumber = random.randint(1, 50)
userNumber = 0
while not userNumber == guessingNumber:
    userNumber = int(input("Sisesta number vahemikus 1-50: "))
    if userNumber > guessingNumber:
        print("Sinu pakutud arv on õiges arvust suurem")
    elif userNumber < guessingNumber:
        print("Sinu pakutud arv on õigest arvust väiksem")
print("Leitsid õige arvu!")