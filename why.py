#benjamin copier
true=False
while true==False:
    has_key=False
    true=False
    import random
    fat=40
    fat2=fat
    cheese=40
    fat_attack=6
    crowbar=False
    room="begin"
    cheese2=cheese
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
    def stanley5(stanley6):
        while True:
                stanley=input(stanley6)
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
            if room=="new":
                cheese=40
                while True:
                        if room=="new":
                            stan=stanley5("you enter the new room, at the far end of the hall you can see a door with these three things, an eyescanner, a keyhole, and a keypad, in the room with you are two robots the same height as you. there are three doors in the room beside the first one that you saw, each with a sign above it. 1 \"armory\", 2 \"trivia room\", and 3 tours, and keycode dispensery. to fight type fight, to go to the armory, type armor, to go to the trivia room, type trivia, to go to the tours and keycode dispensery, type keycode, and to go to the door at the end of the hall, type door.")
                        if room=="new hall":
                            stan=stanley5("the machines are dead, the other rooms are still open,  1 \"armory\", 2 \"trivia room\", and 3 tours, and keycode dispensery. to go to the armory, type armor, to go to the trivia room, type trivia, to go to the tours and keycode dispensery, type keycode, and to go to the door at the end of the hall, type door.")
                        if stan=="fight":
                            cheese=40
                            while True:
                                if cheese > 0:
                                    cheese = player(fat_attack, 9, cheese)
                                else:
                                    cheese2 = player(fat_attack, 9, cheese2)
                                if cheese > 0:
                                    fat = fighter(8, fat, 9)
                                if cheese2 > 0:
                                    fat = fighter(8, fat, 9)
                                print(f"player health {fat}")
                                print(f"enemy 1 health {cheese}")
                                print(f"enemy 2 health {cheese2}")
                                if cheese <= 0 and cheese2 <= 0:
                                    room="new hall"
                                    stan=stanley5("the machines are dead, the other rooms are still open,  1 \"armory\", 2 \"trivia room\", and 3 tours, and keycode dispensery. to go to the armory, type armor, to go to the trivia room, type trivia, to go to the tours and keycode dispensery, type keycode, and to go to the door at the end of the hall, type door.")   
                                    break                             
                                elif fat<=0:
                                    print("YOU DIED")
                                    room="begin"
                                    fat=40
                                    cheese=40
                                    fat_attack=6
                                    stan=stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type closet, if you want to go to the door in front of you type forward, if you want to go to the oil room type oil, and if you want to fight the machine type fight: ")
                                    break
                        elif stan == "trivia":
                                    if has_key == True:
                                        print("you already survived the trivia room and claimed the key. you do not need to go back in there.")
                                    else:
                                        chance_of_success = random.randint(1, 100)
                                        if chance_of_success == 99:
                                            success = True
                                            truth = "all ten robots suddenly rattle, lose their bolts, and fall apart into piles of metal"
                                        else:
                                            success = False
                                            truth = "it lands one slot away from success as sparks shoot out of the console"

                                        print("you enter the trivia room and the door locks behind you. in the back, the robots stand with rifles pointed at you. dont fail, you will die. inside a thick GLASS JAR sits a key, connected to a keypad with LETTERS and a sign saying 'STATE your case'. also in the room with you, there is a rusty maintenance SLOT MACHINE with one pull available, and a sign says 'pull to disarm'. you pull on the machine's handle and " + truth)
                                        chance_of_success = str(chance_of_success)

                                        if success == True:
                                            print("congratulations, you are the lucky 100th guest, claim the key for free")
                                            has_key = True
                                        else:
                                            inputed_choice = stanley5("what do you input into the keypad: ")
                                            inputed_choice_2 = inputed_choice.strip().lower()
                                            if inputed_choice_2 == "nevada":
                                                print("the computer beeps. all ten robots rattle and fall apart into piles of metal, the jar shatters, maybe you should have broken it from the start, dumbo, and you grab the key.")
                                                has_key = True
                                            elif inputed_choice_2 in ["break", "break the glass", "smash", "break jar", "break glass"]:
                                                if crowbar == True:
                                                    print("you swing your crowbar and smash the glass jar. the ten robots rattle and fall apart as you grab the key.")
                                                    has_key = True
                                                else:
                                                    print("you try to break the thick glass jar with your bare hands, but it wont budge without a crowbar. think of the LASt place you went to.")
                                                    inputed_choice = stanley5("what do you input into the keypad: ")
                                                    inputed_choice_2 = inputed_choice.strip().lower()
                                                    if inputed_choice_2 == "nevada":
                                                        print("the computer beeps. all ten robots rattle and fall apart into piles of metal, the jar shatters, maybe you should     have broken it from the start, dumbo, and you grab the key.")
                                                        has_key = True
                                                    elif inputed_choice_2 == chance_of_success:
                                                        print("cheater, the machine still gives you the key, but you know what you did.")
                                                        has_key = True
                                                    else:
                                                        print("all ten machines open fire instantly. you should have thought harder.")
                                                        print("YOU DIED")
                                                        room = "begin"
                                                        fat = 40
                                                        cheese = 40
                                                        cheese2 = 40
                                                        fat_attack = 6
                                                        crowbar = False
                                                        has_eyes = False
                                                        has_key = False
                                                        stan = stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. in front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type closet, if you want to go to the door in front of you type forward, if you want to go to the oil room type oil, and if you want to fight the machine type fight: ")
                                                        
                                            elif inputed_choice_2 == chance_of_success:
                                                print("cheater, the machine still gives you the key, but you know what you did.")
                                                has_key = True
                                            else:
                                                print("think of the LASt place you went to.")
                                                inputed_choice = stanley5("what do you input into the keypad: ")
                                                inputed_choice_2 = inputed_choice.strip().lower()
                                                if inputed_choice_2 == "nevada":
                                                    print("the computer beeps. all ten robots rattle and fall apart into piles of metal, the jar shatters, maybe you should have broken it from the start, dumbo, and you grab the key.")
                                                    has_key = True
                                                elif inputed_choice_2 in ["break", "break the glass", "smash", "break jar", "break glass"] and crowbar == True:
                                                    print("you swing your crowbar and smash the glass jar. the ten robots rattle and fall apart as you grab the key.")
                                                    has_key = True
                                                elif inputed_choice_2 == chance_of_success:
                                                    print("cheater, the machine still gives you the key, but you know what you did.")
                                                    has_key = True
                                                else:
                                                    print("i personally would NEVer skip an AD")
                                                    inputed_choice = stanley5("what do you input into the keypad: ")
                                                    inputed_choice_2 = inputed_choice.strip().lower()
                                                    if inputed_choice_2 == "nevada":
                                                        print("the computer beeps. all ten robots rattle and fall apart into piles of metal, the jar shatters, maybe you should have broken it from the start, dumbo, and you grab the key.")
                                                        has_key = True
                                                    elif inputed_choice_2 in ["break", "break the glass", "smash", "break jar", "break glass"] and crowbar == True:
                                                        print("you swing your crowbar and smash the glass jar. the ten robots rattle and fall apart as you grab the key.")
                                                        has_key = True
                                                    elif inputed_choice_2 == chance_of_success:
                                                        print("cheater, the machine still gives you the key, but you know what you did.")
                                                        has_key = True
                                                    else:
                                                        print("hell is between the churches and the golden shore of america")
                                                        inputed_choice = stanley5("what do you input into the keypad: ")
                                                        inputed_choice_2 = inputed_choice.strip().lower()
                                                        if inputed_choice_2 == "nevada":
                                                            print("the computer beeps. all ten robots rattle and fall apart into piles of metal, the jar shatters, maybe you should have broken it from the start, dumbo, and you grab the key.")
                                                            has_key = True
                                                        elif inputed_choice_2 in ["break", "break the glass", "smash", "break jar", "break glass"] and crowbar == True:
                                                            print("you swing your crowbar and smash the glass jar. the ten robots rattle and fall apart as you grab the key.")
                                                            has_key = True
                                                        elif inputed_choice_2 == chance_of_success:
                                                            print("cheater, the machine still gives you the key, but you know what you did.")
                                                            has_key = True
                                                        else:
                                                            print("all ten machines open fire instantly. you should have thought harder.")
                                                            print("YOU DIED")
                                                            room = "begin"
                                                            fat = 40
                                                            cheese = 40
                                                            cheese2 = 40
                                                            fat_attack = 6
                                                            crowbar = False
                                                            has_eyes = False
                                                            has_key = False
                                                            stan = stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. in front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type closet, if you want to go to the door in front of you type forward, if you want to go to the oil room type oil, and if you want to fight the machine type fight: ")
                        if room=="begin":
                            break

            else:
                print("the machine advances. the door is taking a minute to open, the machine starts charging at you, you are squished.")
                print("YOU DIED")
                fat=40
                cheese=40
                fat_attack=6
                has_eyes=False
                crowbar=False
                stan=stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type closet, if you want to go to the door in front of you type forward, if you want to go to the oil room type oil, and if you want to fight the machine type fight: ")
                room="begin"
        else:
            if room=="new":
                stan=stanley1("the machine is dead, the room with oil is open, the closet is still open, and the door ahead of you is open. type oil for the oil room, closet for the closet, forward for the door ahead")
            else:
                stan=stanley1("you wake in a room by yourself, there is oil pouring out of a door to your left, a room ahead of you with nothing strange about it, behind you there is a wooden door, unlike all other metal doors. In front of you there is a box covered in barbed wire and it is moving towards you, what do you want to do, if you want to go to the wooden door type closet, if you want to go to the door in front of you type forward, if you want to go to the oil room type oil, and if you want to fight the machine type fight: ")
                