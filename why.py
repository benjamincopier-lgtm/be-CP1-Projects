#benjamin copier
true=False
while true==False:
    true=False
    import random
    fat=40
    cheese=40
    fat_attack=6
    crowbar=False
    room="begin"
    has_eyes=False
    def player( player_attack,fat_chance,health):
        fh=random.randint(1,20)
        if health>=0:
            if fh >= fat_chance:
                health-=player_attack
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
                stanley=input(stanley2)
                return stanley
    def stanley3(stanley4):
        while True:
                stanley=input(stanley4)
                return stanley
    stan=stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type closet, if you want to go to the door in front of you type forward, if you want to go to the oil room type oil, and if you want to fight the machine type fight: ") 
    print(stan)
    while True:
        stan=stan.lower().strip( )
        if stan=="oil" and has_eyes==True:
            print("you have already claimed the eyes, you do not need to return")
            if room=="new":
                stan=stanley1("the machine is dead, the room with oil is open, the closet is still open, and the door ahead of you is open. type oil for the oil room, closet for the closet, forward to go forward")
            else:
                stan=stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type closet, if you want to go to the door in front of you type forward, if you want to go to the oil room type oil, and if you want to fight the machine type fight: ")            
        elif stan=="oil" and crowbar==True:
            while True:
                    slap=stanley3("you enter the room, the floors are covered in oil, there is a humanoid robot with a major gash in its center with oil leaking out, it is connected to the oil pump. its eyes are loose, you can use your crowbar to pul them out: ")
                    if slap=="pry":
                        print("You pull the eyes from their sockets, you will need these later")
                        has_eyes=True
                    elif slap=="return":
                        print("you return to the other room")
                        if room=="new":
                            stan=stanley1("the machine is dead, the room with oil is open, the closet is still open, and the door ahead of you is open. type oil for the oil room, closet for the closet: ")
                            break
                        else:
                            stan=stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type closet, if you want to go to the door in front of you type forward, if you want to go to the oil room type oil, and if you want to fight the machine type fight: ")
                            break
        elif stan=="oil" and crowbar==False:
            while True:
                    slap=stanley3("you enter the room, the floors are covered in oil, there is a humanoid robot with a major gash in its center with oil leaking out, it is connected to the oil pump. its eyes are loose, you need a crowbar to pull them out. type \"pry\" to remove them, and type \"return\" to return to the other room: ")
                    if slap=="pry":
                        print("you cannot pry the eyes out, they require a crowbar to be removed")
                    elif slap=="return":
                        print("you return to the other room")
                        if room=="new":
                            stan=stanley1("the machine is dead, the room with oil is open, the closet is still open, and the door ahead of you is open. type oil for the oil room, closet for the closet")
                            break
                        else:
                            stan=stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type closet, if you want to go to the door in front of you type forward, if you want to go to the oil room type oil, and if you want to fight the machine type fight: ")
                            break   
        elif stan=="closet" and crowbar==True:
            print("you already have the crowbar, leave")
            if room=="new":
                stan=stanley1("the machine is dead, the room with oil is open, the closet is still open, and the door ahead of you is open. type oil for the oil room, closet for the closet, forward to go forward")
            else:
                stan=stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type closet, if you want to go to the door in front of you type forward, if you want to go to the oil room type oil, and if you want to fight the machine type fight: ")                  
        elif stan=="closet":
            while True:
                    flap=stanley3("you enter the room, it is a small closet, in the center is a crowbar, if you want to take the crowbar type take, and if you want to leave type return: ")
                    flap=flap.lower().strip( )
                    if flap=="take":
                        print("You take the crowbar.")
                        crowbar=True
                        fat_attack=30
                    elif flap=="return":
                        print("you return to the other room")
                        if room=="new":
                            stan=stanley1("the machine is dead, the room with oil is open, the closet is still open, and the door ahead of you is open. type oil for the oil room, closet for the closet")
                            break
                        else:
                            stan=stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type closet, if you want to go to the door in front of you type forward, if you want to go to the oil room type oil, and if you want to fight the machine type fight: ")
                            break
        elif stan=="fight":
            while True:
                cheese= player(fat_attack,9,cheese)
                fat = fighter(5,fat,7)
                print(f"player health {fat}")
                print(f"enemy health {cheese}")
                if cheese <= 0:
                    room="new"
                    stan=stanley1("the machine is dead, the room with oil is open, the closet is still open, and the door ahead of you is open. type oil for the oil room, closet for the closet, forward to go forward")   
                    break                             
                elif fat<=0:
                    print("YOU DIED")
                    fat=40
                    cheese=40
                    fat_attack=6
                    stan=stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type closet, if you want to go to the door in front of you type forward, if you want to go to the oil room type oil, and if you want to fight the machine type fight: ")
                    break
        elif stan=="forward":
            while True:
                if room=="new":
                    stan=
                else:
                    print("the machine advances. the door is taking a minute to open, the machine starts charging at you, you are squished.")
                    print("YOU DIED")
                    fat=40
                    cheese=40
                    fat_attack=6
                    has_eyes=False
                    crowbar=False
            #        stan=stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type closet, if you want to go to the door in front of you type forward, if you want to go to the oil room type oil, and if you want to fight the machine type fight: ")
             #       room="begin"
              #      break
        else:
            if room=="new":
                stan=stanley1("the machine is dead, the room with oil is open, the closet is still open, and the door ahead of you is open. type oil for the oil room, closet for the closet, forward for the door ahead")
            else:
                stan=stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type closet, if you want to go to the door in front of you type forward, if you want to go to the oil room type oil, and if you want to fight the machine type fight: ")