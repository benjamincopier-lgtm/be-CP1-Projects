#benjamin copier
true=False
import random
fat=40
cheese=40
fat_attack=6
crowbar=False
def player( player_attack,fat_chance,health):
    fh=random.randint(1,20)
    if health>=0:
        if fh >= fat_chance:
            health=-player_attack
            return health
        else:
            return health
    else:
        return health
def fighter(attack,fat,chance):
    dh=random.randint(1,20)
    if dh>=chance:
        fat-=attack
        return fat
    else:
        return fat
def stanley1(stanley2):
    while True:
        try:
            stanley=input(stanley2)
        except:
            print("not a number")
        else:
            return stanley
stan=stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type 1, if you want to go to the door in front of you type 2, if you want to go to the oil room type 3, and if you want to fight the machine type fight:") 
print(stan)
while True:

    stan.lower().strip( )
    if stan=="oil" and crowbar==True:
        while True:
            try:
                slap=input()
            except:
                print("not a number")
            else:
    elif stan=="oil" and crowbar==False
        while True:
            try:
                slap=input()
                if slap==pry:
                    print("you do not")
            except:
                print("not a number")
            else:
    if stan=="fight":
        while True:
            cheese= player(fat_attack,9,cheese)
            fat = fighter(5,fat,7)
            print(f"player health {fat}")
            print(f"enemy health {cheese}")
            if cheese <= 0:
                stan=stanley1("the machine is dead, the room with oil is open, the closet is still open, and the door ahead of you is open type oil for the oil room")   
                break                             
            elif fat<=0:
                print("YOU DIED")
                fat=40
                stan=stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type 1, if you want to go to the door in front of you type 2, if you want to go to the oil room type 3, and if you want to fight the machine type 4:")
                break