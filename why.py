#benjamin copier
true=False
import time
while true==False:

    import random

    def fighter(attack,type,health,fat):
        dh=random.randint(1,20)
        if fat>=0:

            if dh>=7:
                fat=-attack
                print(fat)
                return fat
        else:
            return False
        
    fat=20
    time.sleep(3)
    print(fat)
    fat=fighter(5,"grunt",40,20)
    print(fat)
    dh=random.randint(1,5)
    break