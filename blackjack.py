import random
import time 

jatkama = "y"

def kaardiTombamine():
    time.sleep(0.75)
    global kaardiArv, kaardiVaartus, kaardiSumma
    kaart = kaardiPakk[kaardiArv]
    kaardiArv += 1
    if kaart.split()[0] in ["poiss", "emand", "kuningas"]:
        kaardiVaartus.append(10)
    elif kaart.split()[0] in ["äss"]:
        kaardiVaartus.append(11)
    else: 
        kaardiVaartus.append(int(kaart.split()[0]))
    kaardiSumma = sum(kaardiVaartus)
    while kaardiSumma > 21 and kaardiVaartus.count(11) > 0:
        kaardiVaartus.remove(11)
        kaardiVaartus.append(1)
        kaardiSumma -= 10
    print(f"\033[34m{kaart}\033[0m")
    if kaardiArv > 2:
        time.sleep(0.75)
        print(f"\033[34mSul on kokku {kaardiSumma}\033[0m")

while jatkama == "y":
    mastid = ["ruutu", "ärtu", "risti", "poti"]
    numbrid = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]
    kaardiPakk = []
    kaardiArv = 0
    kaardiVaartus = []
    dKaardiVaartus = []
    kaardiSumma = 0
    dKaardiSumma = 0
    hitStand = ""
    diilerSkip = False

    for mast in mastid:
        for number in range(2, 11):
            if number == 10:
                kaardiPakk.append(f"poiss {mast}")
                kaardiPakk.append(f"emand {mast}")
                kaardiPakk.append(f"kuningas {mast}")
                kaardiPakk.append(f"10 {mast}")
            elif number == 11:
                kaardiPakk.append(f"äss {mast}")
            else:
                kaardiPakk.append(f"{number} {mast}")
    random.shuffle(kaardiPakk)
    

    time.sleep(0.75)
    print("---------------------------------------")
    time.sleep(0.75)
    dKaart = kaardiPakk[kaardiArv]
    kaardiArv += 1
    if dKaart.split()[0] in ["poiss", "emand", "kuningas"]:
        dKaardiVaartus.append(10)
    elif dKaart.split()[0] in ["äss"]:
        dKaardiVaartus.append(11)
    else: 
        dKaardiVaartus.append(int(dKaart.split()[0]))
    print("\033[33mDiiler:\033[0m")
    time.sleep(0.75)
    print(f"\033[33m{dKaart}\033[0m")
    time.sleep(0.75)
    print("\033[33m?\033[0m")
    time.sleep(0.75)
    print(f"\033[33mKokku {dKaardiVaartus[0]}\033[0m")
    time.sleep(0.75)

    print("---------------------------------------")
    time.sleep(0.75)
    print("\033[34mMängija:\033[0m")
    kaardiTombamine()
    kaardiTombamine()

    while kaardiSumma < 21:
        time.sleep(0.75)
        print("---------------------------------------")
        time.sleep(0.75)
        hitStand = input(str("võtad kaardi (v) või jääd (j): "))
        if hitStand == "v":
            time.sleep(0.75)
            print("---------------------------------------")
            kaardiTombamine()
        elif hitStand == "j":
            break
        else:
            print("Error")

    if kaardiSumma <= 21:
        time.sleep(0.75)
        print("---------------------------------------")
        time.sleep(0.75)
        print("\033[33mDiiler:\033[0m")
        time.sleep(0.75)
        print(f"\033[33m{dKaart}\033[0m")
        while dKaardiSumma < 17:
            dKaart = kaardiPakk[kaardiArv]
            kaardiArv += 1
            if dKaart.split()[0] in ["poiss", "emand", "kuningas"]:
                dKaardiVaartus.append(10)
            elif dKaart.split()[0] in ["äss"]:
                dKaardiVaartus.append(11)
            else: 
                dKaardiVaartus.append(int(dKaart.split()[0]))
            dKaardiSumma = sum(dKaardiVaartus)
            while dKaardiSumma > 21 and dKaardiVaartus.count(11) > 0:
                dKaardiVaartus.remove(11)
                dKaardiVaartus.append(1)
                dKaardiSumma -= 10
            time.sleep(0.75)
            print(f"\033[33m{dKaart}\033[0m")
        time.sleep(0.75)
        print(f"\033[33mKokku {dKaardiSumma}\033[0m")
    else:
        time.sleep(0.75)
        print("\033[31mSa kaotasid!\033[0m")
        diilerSkip = True

    if diilerSkip == False:
        time.sleep(0.75)
        print("---------------------------------------")
        time.sleep(0.75)
        print(f"\033[34mSul on kokku {kaardiSumma}\033[0m")
        time.sleep(0.75)
        print(f"\033[33mDiileril on kokku {dKaardiSumma}\033[0m")
        time.sleep(0.75)
        if kaardiSumma == dKaardiSumma:
            print("Viik")
        elif kaardiSumma > dKaardiSumma:
            print("\033[32mSa võitsid!\033[0m")
        elif dKaardiSumma > kaardiSumma and dKaardiSumma <= 21:
            print("\033[31mSa kaotasid!\033[0m")
        else:
            print("\033[32mSa võitsid!\033[0m")
    time.sleep(0.75)
    print("---------------------------------------")
    time.sleep(0.75)    
    jatkama = str(input("Kas sa soovid jätkata (y) või lõppetada (n): "))