#benjamin copier
true=False
import time
import random
fat=40
fat_attack=6
fat_chance=9
def player( player_attack,fat_chance,health):
    fh=random.randint(1,20)
    if fh >= fat_chance:
        health=-player_attack
def fighter(attack,fat,chance):
    dh=random.randint(1,20)

    if dh>=chance:
        fat-=attack
        return fat
    else:
        return fat
while true==False:
    stan=input=( "you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type 1, if you want to go to the door in front of you type 2, if you want to go to the oil room type 3, and if you want to fight the machine type 4:")
    if stan==4:
        cheese= player(9,fat_attack,40)
        fat = fighter(5,fat,7)
        print(fat)

        print(fat)
    if fat<=0:
        break
    else:
        print("health")
