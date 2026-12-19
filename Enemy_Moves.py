import random
import time
import sys
from Text_Writing_Style import TypeWriter as TW
import builtins
import copy
Text_Speed = 0.02
fade = False
tw = TW(delay=Text_Speed, jitter=True)
typewriter = True
def print(*args, sep=" ", end="\n"):
    text = sep.join(str(arg) for arg in args)

    if fade:
        characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%&*?"
        trail = 8

        sys.stdout.write("\033[?25l")
        sys.stdout.flush()

        try:
            lines = text.split("\n")

            for line_index, line in enumerate(lines):
                final_text = ""

                for char in line:
                    final_text += char

                    split = max(0, len(final_text) - trail)
                    output = final_text[:split]

                    for original in final_text[split:]:
                        if original == " ":
                            output += " "
                        else:
                            output += random.choice(characters)

                    sys.stdout.write("\r\033[2K" + output)
                    sys.stdout.flush()

                    time.sleep(0.015)

                sys.stdout.write("\r\033[2K" + final_text)

                if line_index < len(lines) - 1:
                    sys.stdout.write("\n")

            sys.stdout.write(end)
            sys.stdout.flush()

        finally:
            sys.stdout.write("\033[?25h")
            sys.stdout.flush()

    elif typewriter:
        tw.write(text, newline=False)
        sys.stdout.write(end)

    else:
        builtins.print(*args, sep=sep, end=end)
class Enemy_Move:
    class Melee_Moves:
        class Body:
            def Hardened_Scales(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                Turn_Time = kwargs.get("Turn_Time",None)
                target = kwargs.get("target",None)
                Power = random.randint(target["Defense"]//100,target["Defense"]//20)
                Power = round(Power)
                target["Defense"] += Power
                print(f"{Power} Defense has been gained")
                Turn_Time -= 0.5
                return target,Turn_Time
            def Hardened_Hide(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                Turn_Time = kwargs.get("Turn_Time",None)
                target = kwargs.get("target",None)
                Power = random.randint(target["Defense"]//100,target["Defense"]//20)
                Power = round(Power)
                target["Defense"] += Power
                print(f"{Power} Defense has been gained")
                Turn_Time -= 0.5
                return target,Turn_Time
            def Wing_Guard(target,typewriters,Text_Speed,fade,Turn_Time):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                Power_Amount = ()
                target["Buff"]["Value"] = random.randint(target["Defense"]//20,target["Defense"]//10)
                target["Buff"]["Type"] = "Defense"
                target["Buff"]["Duration"] = 1
                target["Attack"] += target["Buff"]["Value"]
                print(f"\n{target['Type']} has their body protected by its broad wings\n")
                print(f" {Power_Amount} Defense is gained for 1 turns\n")
                Turn_Time -= 0.5

                return target,Turn_Time
            def Hardened_Skin(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                Turn_Time = kwargs.get("Turn_Time",None)
                target = kwargs.get("target",None)
                Power = random.randint(target["Defense"]//100,target["Defense"]//20)
                Power = round(Power)
                target["Defense"] += Power
                print(f"{Power} Defense has been gained")
                Turn_Time -= 0.5
                return target,Turn_Time
            def Aerial_Impact(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 75 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (65 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (65 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 75 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Aerial Impact"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time
        
            def Collosal_Impact(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 75 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 75 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Collosal Impact"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time

            def Brutal_Slam(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 75 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 75 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Brutal Slam"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time

            def Mass_Slam(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 75 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 75 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Mass Slam"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time

            def Grasping_Limbs(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 75 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 75 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Grasping Limbs"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time

            def Bone_Barrage(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 75 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 75 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Bone Barrage"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time

            def Crushing_Embrace(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 75 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 75 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Crushing Embrace"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time

            def Thrash(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 75 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 75 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Thrash"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time

            def Whirlwind_Thrash(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 75 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (70 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 75 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Whirlwind Thrash"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time

        class Head:
            def Headbutt(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs ):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                if Turn_Time >= 1:
                    if 50 < target["Stamina"]:
                        Percentage = random.random()
                        Enemy_Critical_Chance = target["Critical Chance"] / 100
                        if target["Category"] == "Beast":
                            Enemy_Critical_Chance *= 1.25
                            Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                        if Percentage <= Enemy_Critical_Chance:
                            Damage = int(( 25 * target["Attack"]/  Player_copy["Defense"]) )
                            Damage *= (1 + (Player_copy["Critical Damage"]/100))
                            print("\n\nCritical Hit!\n")
                        else:
                            Damage = int( 25 * target["Attack"]/ ( Player_copy["Defense"]))
                        Combat_cost = 50 * ( 1 - target["Magic Density"] /  500 )
                        target["Stamina"] -= Combat_cost
                        Evasion_Chance = random.randint(1,100)
                        choice = "Headbutt"
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                                chance = random.randint(1,5)
                                if chance == 1:
                                    Player_Skip = True
                                    print("You are stunned!\n")

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f"does {Damage} damage")
                        else:
                            print("They avoided the attack!")

                    else:
                        print("Not enough Stamina\n")
                    Turn_Time -= 1
                else:
                    print("Not enough time")
                return Player_copy,target,Turn_Time,Player_Skip
            
            def Consumption(Player_copy,typewriters,Text_Speed,fade,**kwargs ):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)


                if Turn_Time >= 0.5:
                    if 10 < target["Stamina"]:
                        Combat_cost = 10 * ( 1 - target["Magic Density"] /  500 )
                        target["Stamina"] -= Combat_cost
                        Evasion_Chance = random.randint(1,100)
                        choice = "Consumption"
                        if Evasion_Chance > (min(100,(Player_copy["Evasion"] * 1.5))):
                            print("\nYou have been eaten\n")
                            Player_copy["Health"] = 0
                        else:
                            print("They avoided the attack!")

                    else:
                        print("Not enough Stamina\n")
                    Turn_Time -= 0.5
                else:
                    print("Not enough time")
                return Player_copy,target,Turn_Time

            def Glacial_Gnash(Player_copy,typewriters,Text_Speed,fade,**kwargs ):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)

                if Turn_Time >= 0.5:
                    if 10 < target["Stamina"]:
                        Percentage = random.random()
                        Enemy_copy_Critical_Chance = target["Critical Chance"] / 100
                        if target["Category"] == "Beast":
                            Enemy_Critical_Chance *= 1.25
                            Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                        if Percentage <= Enemy_copy_Critical_Chance:
                            Damage = int(( 75 * target["Attack"]/  Player_copy["Defense"]) )
                            Damage *= (1 + (target["Critical Damage"]/100))
                            print("\n\nCritical Hit!\n")
                        else:
                                Damage = int(( 75 * target["Attack"]/  Player_copy["Defense"]) )
                        Combat_cost = 10 * ( 1 - target["Magic Density"] /  500 )
                        target["Stamina"] -= Combat_cost
                        Evasion_Chance = random.randint(1,100)
                        choice = "Glacial Gnash"
                        Breaker = True
                        if Evasion_Chance > (min(75,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            if (Player_copy["Max Health"] * random.uniform(0.05,0.15)) <= Damage:
                                freeze_chance = random.randint(1,5)
                                if freeze_chance == 1:
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 2
                                        print("They have been Frozen")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 2
                                        print("They have been Frozen")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 2
                                        print("They have been Frozen")
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(f"They do {Damage} damage")
                        else:
                            print("They avoided the attack!")

                    else:
                        print("Not enough Stamina\n")
                    Turn_Time -= 0.5
                else:
                    print("Not enough time")
                return Player_copy,target,Turn_Time

            def Poisonous_Fangs(Player_copy,typewriters,Text_Speed,fade,**kwargs ):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)

                if Turn_Time >= 0.5:
                    if 10 < target["Stamina"]:
                        Percentage = random.random()
                        Enemy_copy_Critical_Chance = target["Critical Chance"] / 100
                        if target["Category"] == "Beast":
                            Enemy_Critical_Chance *= 1.25
                            Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                        if Percentage <= Enemy_copy_Critical_Chance:
                            Damage = int(( 75 * target["Attack"]/  Player_copy["Defense"]) )
                            Damage *= (1 + (target["Critical Damage"]/100))
                            print("\n\nCritical Hit!\n")
                        else:
                                Damage = int(( 75 * target["Attack"]/  Player_copy["Defense"]) )
                        Combat_cost = 10 * ( 1 - target["Magic Density"] /  500 )
                        target["Stamina"] -= Combat_cost
                        Evasion_Chance = random.randint(1,100)
                        choice = "Poisonous Fangs"
                        Breaker = True
                        if Evasion_Chance > (min(75,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            if (Player_copy["Max Health"] * 0.05) <= Damage:
                                bleed_chance = random.random()
                                
                                if bleed_chance < 0.15 and (Damage >= (Player_copy["Max Health"] * 0.05) and Damage <= (Player_copy["Max Health"] * 0.1) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.35 and (Damage >= (Player_copy["Max Health"] * 0.1) and Damage <= (Player_copy["Max Health"] * 0.15) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.6 and (Damage >= (Player_copy["Max Health"] * 0.15) and Damage <= (Player_copy["Max Health"] * 0.2) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.85 and (Damage >= (Player_copy["Max Health"] * 0.2) and Damage <= (Player_copy["Max Health"] * 0.3) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance <= 1 and Damage >= (Player_copy["Max Health"] * 0.3):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")

                            if (Player_copy["Max Health"] * random.uniform(0.05,0.1)) <= Damage:
                                poison_chance = random.randint(1,5)
                                if poison_chance == 1:
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Poison"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 2
                                        print("You have been Poisoned")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Poison"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 2
                                        print("You have been Poisoned")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Poison"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 2
                                        print("You have been Poisoned")
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(f"They do {Damage} damage")
                        else:
                            print("They avoided the attack!")

                    else:
                        print("Not enough Stamina\n")
                    Turn_Time -= 0.5
                else:
                    print("Not enough time")
                return Player_copy,target,Turn_Time


            def Antler_Gore(Player_copy,typewriters,Text_Speed,fade,**kwargs ):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)

                if Turn_Time >= 0.5:
                    if 10 < target["Stamina"]:
                        Percentage = random.random()
                        Enemy_copy_Critical_Chance = target["Critical Chance"] / 100
                        if target["Category"] == "Beast":
                            Enemy_Critical_Chance *= 1.25
                            Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                        if Percentage <= Enemy_copy_Critical_Chance:
                            Damage = int(( 50 * target["Attack"]/  Player_copy["Defense"]) )
                            Damage *= (1 + (target["Critical Damage"]/100))
                            print("\n\nCritical Hit!\n")
                        else:
                                Damage = int(( 50 * target["Attack"]/  Player_copy["Defense"]) )
                        Combat_cost = 10 * ( 1 - target["Magic Density"] /  500 )
                        target["Stamina"] -= Combat_cost
                        Evasion_Chance = random.randint(1,100)
                        choice = "Antler Gore"
                        Breaker = True
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            if (Player_copy["Max Health"] * 0.05) <= Damage:
                                bleed_chance = random.random()
                                
                                if bleed_chance < 0.15 and (Damage >= (Player_copy["Max Health"] * 0.05) and Damage <= (Player_copy["Max Health"] * 0.1) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.35 and (Damage >= (Player_copy["Max Health"] * 0.1) and Damage <= (Player_copy["Max Health"] * 0.15) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.6 and (Damage >= (Player_copy["Max Health"] * 0.15) and Damage <= (Player_copy["Max Health"] * 0.2) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.85 and (Damage >= (Player_copy["Max Health"] * 0.2) and Damage <= (Player_copy["Max Health"] * 0.3) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance <= 1 and Damage >= (Player_copy["Max Health"] * 0.3):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(f"They do {Damage} damage")
                        else:
                            print("They avoided the attack!")

                    else:
                        print("Not enough Stamina\n")
                    Turn_Time -= 0.5
                else:
                    print("Not enough time")
                return Player_copy,target,Turn_Time

            def Antlered_Cataclysm(Player_copy,typewriters,Text_Speed,fade,**kwargs ):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)

                if Turn_Time >= 0.5:
                    if 10 < target["Stamina"]:
                        Percentage = random.random()
                        Enemy_copy_Critical_Chance = target["Critical Chance"] / 100
                        if target["Category"] == "Beast":
                            Enemy_Critical_Chance *= 1.25
                            Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                        if Percentage <= Enemy_copy_Critical_Chance:
                            Damage = int(( 50 * target["Attack"]/  Player_copy["Defense"]) )
                            Damage *= (1 + (target["Critical Damage"]/100))
                            print("\n\nCritical Hit!\n")
                        else:
                                Damage = int(( 50 * target["Attack"]/  Player_copy["Defense"]) )
                        Combat_cost = 10 * ( 1 - target["Magic Density"] /  500 )
                        target["Stamina"] -= Combat_cost
                        Evasion_Chance = random.randint(1,100)
                        choice = "Antlered Cataclysm"
                        Breaker = True
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            if (Player_copy["Max Health"] * 0.05) <= Damage:
                                bleed_chance = random.random()
                                
                                if bleed_chance < 0.15 and (Damage >= (Player_copy["Max Health"] * 0.05) and Damage <= (Player_copy["Max Health"] * 0.1) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.35 and (Damage >= (Player_copy["Max Health"] * 0.1) and Damage <= (Player_copy["Max Health"] * 0.15) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.6 and (Damage >= (Player_copy["Max Health"] * 0.15) and Damage <= (Player_copy["Max Health"] * 0.2) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.85 and (Damage >= (Player_copy["Max Health"] * 0.2) and Damage <= (Player_copy["Max Health"] * 0.3) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance <= 1 and Damage >= (Player_copy["Max Health"] * 0.3):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(f"They do {Damage} damage")
                        else:
                            print("They avoided the attack!")

                    else:
                        print("Not enough Stamina\n")
                    Turn_Time -= 0.5
                else:
                    print("Not enough time")
                return Player_copy,target,Turn_Time


            def Devouring_Bite(Player_copy,typewriters,Text_Speed,fade,**kwargs ):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)

                if Turn_Time >= 0.5:
                    if 10 < target["Stamina"]:
                        Percentage = random.random()
                        Enemy_copy_Critical_Chance = target["Critical Chance"] / 100
                        if target["Category"] == "Beast":
                            Enemy_Critical_Chance *= 1.25
                            Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                        if Percentage <= Enemy_copy_Critical_Chance:
                            Damage = int(( 50 * target["Attack"]/  Player_copy["Defense"]) )
                            Damage *= (1 + (target["Critical Damage"]/100))
                            print("\n\nCritical Hit!\n")
                        else:
                                Damage = int(( 50 * target["Attack"]/  Player_copy["Defense"]) )
                        Combat_cost = 10 * ( 1 - target["Magic Density"] /  500 )
                        target["Stamina"] -= Combat_cost
                        Evasion_Chance = random.randint(1,100)
                        choice = "Devouring Bite"
                        Breaker = True
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            if (Player_copy["Max Health"] * 0.05) <= Damage:
                                bleed_chance = random.random()
                                
                                if bleed_chance < 0.15 and (Damage >= (Player_copy["Max Health"] * 0.05) and Damage <= (Player_copy["Max Health"] * 0.1) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.35 and (Damage >= (Player_copy["Max Health"] * 0.1) and Damage <= (Player_copy["Max Health"] * 0.15) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.6 and (Damage >= (Player_copy["Max Health"] * 0.15) and Damage <= (Player_copy["Max Health"] * 0.2) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.85 and (Damage >= (Player_copy["Max Health"] * 0.2) and Damage <= (Player_copy["Max Health"] * 0.3) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance <= 1 and Damage >= (Player_copy["Max Health"] * 0.3):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(f"They do {Damage} damage")
                        else:
                            print("They avoided the attack!")

                    else:
                        print("Not enough Stamina\n")
                    Turn_Time -= 0.5
                else:
                    print("Not enough time")
                return Player_copy,target,Turn_Time

            def Crunch(Player_copy,typewriters,Text_Speed,fade,**kwargs ):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)

                if Turn_Time >= 0.5:
                    if 10 < target["Stamina"]:
                        Percentage = random.random()
                        Enemy_copy_Critical_Chance = target["Critical Chance"] / 100
                        if target["Category"] == "Beast":
                            Enemy_Critical_Chance *= 1.25
                            Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                        if Percentage <= Enemy_copy_Critical_Chance:
                            Damage = int(( 50 * target["Attack"]/  Player_copy["Defense"]) )
                            Damage *= (1 + (target["Critical Damage"]/100))
                            print("\n\nCritical Hit!\n")
                        else:
                                Damage = int(( 50 * target["Attack"]/  Player_copy["Defense"]) )
                        Combat_cost = 10 * ( 1 - target["Magic Density"] /  500 )
                        target["Stamina"] -= Combat_cost
                        Evasion_Chance = random.randint(1,100)
                        choice = "Crunch"
                        Breaker = True
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            if (Player_copy["Max Health"] * 0.05) <= Damage:
                                bleed_chance = random.random()
                                
                                if bleed_chance < 0.15 and (Damage >= (Player_copy["Max Health"] * 0.05) and Damage <= (Player_copy["Max Health"] * 0.1) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.35 and (Damage >= (Player_copy["Max Health"] * 0.1) and Damage <= (Player_copy["Max Health"] * 0.15) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.6 and (Damage >= (Player_copy["Max Health"] * 0.15) and Damage <= (Player_copy["Max Health"] * 0.2) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.85 and (Damage >= (Player_copy["Max Health"] * 0.2) and Damage <= (Player_copy["Max Health"] * 0.3) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance <= 1 and Damage >= (Player_copy["Max Health"] * 0.3):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(f"They do {Damage} damage")
                        else:
                            print("They avoided the attack!")

                    else:
                        print("Not enough Stamina\n")
                    Turn_Time -= 0.5
                else:
                    print("Not enough time")
                return Player_copy,target,Turn_Time

            def Bite(Player_copy,typewriters,Text_Speed,fade,**kwargs ):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)

                if Turn_Time >= 0.5:
                    if 10 < target["Stamina"]:
                        Percentage = random.random()
                        Enemy_copy_Critical_Chance = target["Critical Chance"] / 100
                        if target["Category"] == "Beast":
                            Enemy_Critical_Chance *= 1.25
                            Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                        if Percentage <= Enemy_copy_Critical_Chance:
                            Damage = int(( 50 * target["Attack"]/  Player_copy["Defense"]) )
                            Damage *= (1 + (target["Critical Damage"]/100))
                            print("\n\nCritical Hit!\n")
                        else:
                                Damage = int(( 50 * target["Attack"]/  Player_copy["Defense"]) )
                        Combat_cost = 10 * ( 1 - target["Magic Density"] /  500 )
                        target["Stamina"] -= Combat_cost
                        Evasion_Chance = random.randint(1,100)
                        choice = "Bite"
                        Breaker = True
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            if (Player_copy["Max Health"] * 0.05) <= Damage:
                                bleed_chance = random.random()
                                
                                if bleed_chance < 0.15 and (Damage >= (Player_copy["Max Health"] * 0.05) and Damage <= (Player_copy["Max Health"] * 0.1) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.35 and (Damage >= (Player_copy["Max Health"] * 0.1) and Damage <= (Player_copy["Max Health"] * 0.15) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.6 and (Damage >= (Player_copy["Max Health"] * 0.15) and Damage <= (Player_copy["Max Health"] * 0.2) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance < 0.85 and (Damage >= (Player_copy["Max Health"] * 0.2) and Damage <= (Player_copy["Max Health"] * 0.3) ):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")
                                if bleed_chance <= 1 and Damage >= (Player_copy["Max Health"] * 0.3):
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("You are bleeding")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("You are bleeding")

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(f"They do {Damage} damage")
                        else:
                            print("They avoided the attack!")

                    else:
                        print("Not enough Stamina\n")
                    Turn_Time -= 0.5
                else:
                    print("Not enough time")
                return Player_copy,target,Turn_Time

        class Legs:
            def Stomp(Player_copy,Enemy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target", None)
                POI = kwargs.get("POI",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                if Turn_Time >= 1:
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 30   * target["Attack"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 30    * target["Attack"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))

                    choice = "Stomp"
                    if 50 < target["Stamina"]:
                        target["Stamina"] -= 50
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            choice = "Stomp"
                            if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                                chance = random.randint(1,5)
                                if chance == 1:
                                    Player_Skip = True 
                                    print("You are inflicted with stagger!\n")
                                    Player_copy["Speed"] -= (Player_copy["Speed"] * random.uniform(0.1,0.2))
                                    Player_copy["Evasion"] -= (Player_copy["Evasion"] * random.uniform(0.1,0.2))
                        

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(f"They do {Damage} damage")
                            
                        else:
                            print("You avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 1
                else:
                    print("\nNot enough Time\n")
                return Player_copy,target,Turn_Time,Player_Skip
            def Pound(Player_copy,Enemy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target", None)
                POI = kwargs.get("POI",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                if Turn_Time >= 1:
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 40   * target["Attack"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 40    * target["Attack"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))

                    choice = "Pound"
                    if 50 < target["Stamina"]:
                        target["Stamina"] -= 50
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            choice = "Pound"
                            if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                                chance = random.randint(1,5)
                                if chance == 1:
                                    Player_Skip = True 
                                    print("You are inflicted with stagger!\n")
                                    Player_copy["Speed"] -= (Player_copy["Speed"] * random.uniform(0.1,0.2))
                                    Player_copy["Evasion"] -= (Player_copy["Evasion"] * random.uniform(0.1,0.2))
                        

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(f"They do {Damage} damage")
                            
                        else:
                            print("You avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 1
                else:
                    print("\nNot enough Time\n")
                return Player_copy,target,Turn_Time,Player_Skip
            def Front_Kick(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 25 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (15 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (15 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 25 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Front Kick"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time
            
            def Axe_Kick(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                
                if 50 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (25 * target["Attack"])/  Player_copy["Defense"])
                        Damage *= (1 + (Player_copy["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                        Damage = int( (25 * target["Attack"]) /  Player_copy["Defense"])
                    Combat_cost = 50 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Axe Kick"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f" does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip


            def Spinning_Back_Kick(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 50 < Player_copy["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (25 * target["Attack"]/  Player_copy["Defense"]) )
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (25 * Player_copy["Attack"]/  target["Defense"]) )
                    Combat_cost = 50 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Spinning Back Kick"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f"does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip

            def Groundbreaker(Player_copy,Enemy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target", None)
                    POI = kwargs.get("POI",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    if Turn_Time >= 1:
                        Enemy_Critical_Chance = target["Critical Chance"] / 100
                        if target["Category"] == "Beast":
                            Enemy_Critical_Chance *= 1.25
                            Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                        Percentage = random.random()
                        if Percentage <= Enemy_Critical_Chance:
                            Damage = int( 25   * target["Attack"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                            Damage *= (1 + (target["Critical Damage"]/100))
                        else:
                            Damage = int( 25    * target["Attack"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))

                        choice = "Groundbreaker"
                        if 50 < target["Stamina"]:
                            target["Stamina"] -= 50
                            Evasion_Chance = random.randint(1,100)
                            if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                                choice = "Groundbreaker"
                                if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                                    chance = random.randint(1,5)
                                    if chance == 1:
                                        Player_Skip = True 
                                        print("You are inflicted with stagger!\n")
                                        Player_copy["Speed"] -= (Player_copy["Speed"] * random.uniform(0.1,0.2))
                                        Player_copy["Evasion"] -= (Player_copy["Evasion"] * random.uniform(0.1,0.2))
                            

                                Player_copy["Health"] -= Damage
                                print(f"{choice} is used")
                                print(f"They do {Damage} damage")
                                
                            else:
                                print("You avoided the attack!")
                        else:
                            print("It failed because there is not enough mana\n")
                        Turn_Time -= 1
                    else:
                        print("\nNot enough Time\n")
                    return Player_copy,target,Turn_Time,Player_Skip

            def Fleshquake(Player_copy,Enemy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target", None)
                    POI = kwargs.get("POI",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    if Turn_Time >= 1:
                        Enemy_Critical_Chance = target["Critical Chance"] / 100
                        if target["Category"] == "Beast":
                            Enemy_Critical_Chance *= 1.25
                            Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                        Percentage = random.random()
                        if Percentage <= Enemy_Critical_Chance:
                            Damage = int( 25   * target["Attack"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                            Damage *= (1 + (target["Critical Damage"]/100))
                        else:
                            Damage = int( 25    * target["Attack"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))

                        choice = "Flashquake"
                        if 50 < target["Stamina"]:
                            target["Stamina"] -= 50
                            Evasion_Chance = random.randint(1,100)
                            if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                                choice = "Fleshquake"
                                if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                                    chance = random.randint(1,5)
                                    if chance == 1:
                                        Player_Skip = True 
                                        print("You are inflicted with stagger!\n")
                                        Player_copy["Speed"] -= (Player_copy["Speed"] * random.uniform(0.1,0.2))
                                        Player_copy["Evasion"] -= (Player_copy["Evasion"] * random.uniform(0.1,0.2))
                            

                                Player_copy["Health"] -= Damage
                                print(f"{choice} is used")
                                print(f"They do {Damage} damage")
                                
                            else:
                                print("You avoided the attack!")
                        else:
                            print("It failed because there is not enough mana\n")
                        Turn_Time -= 1
                    else:
                        print("\nNot enough Time\n")
                    return Player_copy,target,Turn_Time,Player_Skip


            def Tail_Sweep(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                
                if 100 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (55 * target["Attack"])/  Player_copy["Defense"])
                        Damage *= (1 + (Player_copy["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                        Damage = int( (55 * target["Attack"]) /  Player_copy["Defense"])
                    Combat_cost = 50 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Tail Sweep"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f" does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip

            def Tail_Slam(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                
                if 50 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (75 * target["Attack"])/  Player_copy["Defense"])
                        Damage *= (1 + (Player_copy["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                        Damage = int( (75 * target["Attack"]) /  Player_copy["Defense"])
                    Combat_cost = 50 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Tail Slam"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f" does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip

        class Arms:
            def Crashing_Fist(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 100 < Player_copy["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (100 * target["Attack"]/  Player_copy["Defense"]) )
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (100 * Player_copy["Attack"]/  target["Defense"]) )
                    Combat_cost = 100 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Crashing Fist"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * 3))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f"does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip

            def Apex_Strike(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 100 < Player_copy["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (100 * target["Attack"]/  Player_copy["Defense"]) )
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (100 * Player_copy["Attack"]/  target["Defense"]) )
                    Combat_cost = 100 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Apex Strike"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * 3))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f"does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip

            def Mountain_Breaker(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 100 < Player_copy["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (100 * target["Attack"]/  Player_copy["Defense"]) )
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (100 * Player_copy["Attack"]/  target["Defense"]) )
                    Combat_cost = 100 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Mountain Breaker"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * 3))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f"does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip

            def Savage_Mauling(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 100 < Player_copy["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (100 * target["Attack"]/  Player_copy["Defense"]) )
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (100 * Player_copy["Attack"]/  target["Defense"]) )
                    Combat_cost = 100 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Savage Mauling"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * 3))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f"does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip

            def Soul_Rend(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 100 < Player_copy["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (50 * target["Attack"]/  Player_copy["Defense"]) )
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (50 * Player_copy["Attack"]/  target["Defense"]) )
                    Combat_cost = 100 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Soul Lend"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * 3))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f"does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip

            def Rending_Claws(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 100 < Player_copy["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (50 * target["Attack"]/  Player_copy["Defense"]) )
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (50 * Player_copy["Attack"]/  target["Defense"]) )
                    Combat_cost = 100 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Rending Claws"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * 3))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f"does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip
            
            def Crude_Swing(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 100 < Player_copy["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (100 * target["Attack"]/  Player_copy["Defense"]) )
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (100 * Player_copy["Attack"]/  target["Defense"]) )
                    Combat_cost = 100 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Crude Swing"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * 3))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f"does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip

            def Wild_Claw_Slashes(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 100 < Player_copy["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (100 * target["Attack"]/  Player_copy["Defense"]) )
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (100 * Player_copy["Attack"]/  target["Defense"]) )
                    Combat_cost = 100 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Wild Claw Slashes"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * 3))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f"does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip

            def Boulder_Toss(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 100 < Player_copy["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (100 * target["Attack"]/  Player_copy["Defense"]) )
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (100 * Player_copy["Attack"]/  target["Defense"]) )
                    Combat_cost = 100 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Boulder Toss"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * 3))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f"does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip

            def Bone_Snapper(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 100 < Player_copy["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (100 * target["Attack"]/  Player_copy["Defense"]) )
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (100 * Player_copy["Attack"]/  target["Defense"]) )
                    Combat_cost = 100 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Bone Snapper"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * 3))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f"does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip

            def Aimed_Shot(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 25 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (25 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                        Damage = int( (25 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 25 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Aimed Shot"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/20))))):
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time
            
            def Straight_Punch(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 25 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (10 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (10 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 25 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Straight Punch"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time

            def Tackle(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 25 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (15 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (15 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 25 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Tackle"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time

            def Slash(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 25 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 50
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (25 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/75))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (25 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 25 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Slash"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        if (Player_copy["Max Health"] * 0.05) <= Damage:
                            bleed_chance = random.random()
                            
                            if bleed_chance < 0.15 and (Damage >= (Player_copy["Max Health"] * 0.05) and Damage <= (Player_copy["Max Health"] * 0.1) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.35 and (Damage >= (Player_copy["Max Health"] * 0.1) and Damage <= (Player_copy["Max Health"] * 0.15) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.6 and (Damage >= (Player_copy["Max Health"] * 0.15) and Damage <= (Player_copy["Max Health"] * 0.2) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.85 and (Damage >= (Player_copy["Max Health"] * 0.2) and Damage <= (Player_copy["Max Health"] * 0.3) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance <= 1 and Damage >= (Player_copy["Max Health"] * 0.3):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time


            def Feral_Mauling(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 25 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 50
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (25 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/75))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (25 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 25 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Feral Mauling"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        if (Player_copy["Max Health"] * 0.05) <= Damage:
                            bleed_chance = random.random()
                            
                            if bleed_chance < 0.15 and (Damage >= (Player_copy["Max Health"] * 0.05) and Damage <= (Player_copy["Max Health"] * 0.1) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.35 and (Damage >= (Player_copy["Max Health"] * 0.1) and Damage <= (Player_copy["Max Health"] * 0.15) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.6 and (Damage >= (Player_copy["Max Health"] * 0.15) and Damage <= (Player_copy["Max Health"] * 0.2) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.85 and (Damage >= (Player_copy["Max Health"] * 0.2) and Damage <= (Player_copy["Max Health"] * 0.3) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance <= 1 and Damage >= (Player_copy["Max Health"] * 0.3):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time


            def Demonic_Claw(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 25 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 50
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (25 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/75))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (25 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 25 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Demonic Claw"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        if (Player_copy["Max Health"] * 0.05) <= Damage:
                            bleed_chance = random.random()
                            
                            if bleed_chance < 0.15 and (Damage >= (Player_copy["Max Health"] * 0.05) and Damage <= (Player_copy["Max Health"] * 0.1) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.35 and (Damage >= (Player_copy["Max Health"] * 0.1) and Damage <= (Player_copy["Max Health"] * 0.15) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.6 and (Damage >= (Player_copy["Max Health"] * 0.15) and Damage <= (Player_copy["Max Health"] * 0.2) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.85 and (Damage >= (Player_copy["Max Health"] * 0.2) and Damage <= (Player_copy["Max Health"] * 0.3) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance <= 1 and Damage >= (Player_copy["Max Health"] * 0.3):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time


            def Severance(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 25 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 50
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (25 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/75))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (25 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 25 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Severance"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        if (Player_copy["Max Health"] * 0.05) <= Damage:
                            bleed_chance = random.random()
                            
                            if bleed_chance < 0.15 and (Damage >= (Player_copy["Max Health"] * 0.05) and Damage <= (Player_copy["Max Health"] * 0.1) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.35 and (Damage >= (Player_copy["Max Health"] * 0.1) and Damage <= (Player_copy["Max Health"] * 0.15) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.6 and (Damage >= (Player_copy["Max Health"] * 0.15) and Damage <= (Player_copy["Max Health"] * 0.2) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.85 and (Damage >= (Player_copy["Max Health"] * 0.2) and Damage <= (Player_copy["Max Health"] * 0.3) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance <= 1 and Damage >= (Player_copy["Max Health"] * 0.3):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time

            def Quick_Stab(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 25 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 50
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (25 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/75))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (25 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 25 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Quick Stab"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        if (Player_copy["Max Health"] * 0.05) <= Damage:
                            bleed_chance = random.random()
                            
                            if bleed_chance < 0.15 and (Damage >= (Player_copy["Max Health"] * 0.05) and Damage <= (Player_copy["Max Health"] * 0.1) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.35 and (Damage >= (Player_copy["Max Health"] * 0.1) and Damage <= (Player_copy["Max Health"] * 0.15) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.6 and (Damage >= (Player_copy["Max Health"] * 0.15) and Damage <= (Player_copy["Max Health"] * 0.2) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance < 0.85 and (Damage >= (Player_copy["Max Health"] * 0.2) and Damage <= (Player_copy["Max Health"] * 0.3) ):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                            if bleed_chance <= 1 and Damage >= (Player_copy["Max Health"] * 0.3):
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("You are bleeding")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Bleed"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("You are bleeding")
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time

            def Impulsive_Swing(Player_Skip,Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 100 < Player_copy["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (75 * target["Attack"]/  Player_copy["Defense"]) )
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (75 * Player_copy["Attack"]/  target["Defense"]) )
                    Combat_cost = 100 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Impulsive Swing"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * 3))):
                        if (Player_copy["Max Health"] * random.uniform(0.1,0.25)) <= Damage:
                            chance = random.randint(1,5)
                            if chance == 1:
                                Player_Skip = True
                                print("You are stunned!\n")

                        print(f"{choice} is used")
                        print(target["Type"],f"does {Damage} damage")
                        Player_copy["Health"] -= Damage
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 1
                return Player_copy,target,Turn_Time,Player_Skip
            def Jab(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                if 25 < target["Stamina"]:
                    Percentage = random.random()
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( (10 * target["Attack"]/  Player_copy["Defense"]))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                            Damage = int( (10 * target["Attack"]/  Player_copy["Defense"]))
                    Combat_cost = 25 * ( 1 - target["Magic Density"] /  500 )
                    target["Stamina"] -= Combat_cost
                    Evasion_Chance = random.randint(1,100)
                    choice = "Jab"
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"], f" does {Damage} damage")
                    else:
                        print("They avoided the attack!")
                else:
                    print("Not enough Stamina\n")
                Turn_Time -= 0.1
                return Player_copy,target,Turn_Time
 
    class Spell_Moves:
        class Elemental:

            class Fire:
                def Fireball(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)

                
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25    *  target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Fireball"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            choice = "Fireball"
                            if target["Attribute"] == "Fire":
                                Damage *= 1.5
                            if (Player_copy["Max Health"] * random.uniform(0.05,0.15)) <= Damage:
                                burn_chance = random.randint(1,5)
                                if burn_chance == 1:
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("They have been burnt")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("They have been burnt")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("They have been burnt")

                            Damage = round(Damage)

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f"does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time
                
                def Flame_Breath(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)

                
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 50    *  target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 50    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Flame Breath"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            choice = "Flame Breath"
                            if target["Attribute"] == "Fire":
                                Damage *= 1.5
                            if (Player_copy["Max Health"] * random.uniform(0.05,0.15)) <= Damage:
                                burn_chance = random.randint(1,5)
                                if burn_chance == 1:
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("They have been burnt")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("They have been burnt")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("They have been burnt")

                            Damage = round(Damage)

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f"does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 1
                    return Player_copy,target,Turn_Time
                def Flame_Wall(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)

                
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 30    *  target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 30    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Flame Wall"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        Damage += Damage_Amount
                        choice = "Flame Wall"
                        if target["Attribute"] == "Fire":
                            Damage *= 1.5
                        if (Player_copy["Max Health"] * random.uniform(0.05,0.15)) <= Damage:
                            burn_chance = random.randint(1,5)
                            if burn_chance == 1:
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Burn"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("They have been burnt")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Burn"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("They have been burnt")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Burn"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("They have been burnt")

                        Damage = round(Damage)

                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"],f"does {Damage} damage")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time
                def Molten_Volley(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)

                
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 75    *  target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 75    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Molten Volley"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            choice = "Molten Volley"
                            if target["Attribute"] == "Fire":
                                Damage *= 1.5
                            if (Player_copy["Max Health"] * random.uniform(0.05,0.15)) <= Damage:
                                burn_chance = random.randint(1,5)
                                if burn_chance == 1:
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("They have been burnt")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("They have been burnt")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("They have been burnt")

                            Damage = round(Damage)

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f"does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 1
                    return Player_copy,target,Turn_Time
                def Incinerate(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)

                
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 150    *  target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 150    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Incinerate"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            choice = "Incinerate"
                            if target["Attribute"] == "Fire":
                                Damage *= 1.5
                            if (Player_copy["Max Health"] * random.uniform(0.05,0.15)) <= Damage:
                                burn_chance = random.randint(1,5)
                                if burn_chance == 1:
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("They have been burnt")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("They have been burnt")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("They have been burnt")

                            Damage = round(Damage)

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f"does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 1.5
                    return Player_copy,target,Turn_Time

                def Hellfire(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)

                
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 150    *  target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 150    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Hellfire"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            choice = "Hellfire"
                            if target["Attribute"] == "Fire":
                                Damage *= 1.5
                            if (Player_copy["Max Health"] * random.uniform(0.05,0.15)) <= Damage:
                                burn_chance = random.randint(1,5)
                                if burn_chance == 1:
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                        print("They have been burnt")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                        print("They have been burnt")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Burn"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                        print("They have been burnt")

                            Damage = round(Damage)

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f"does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 1
                    return Player_copy,target,Turn_Time

                def Fire_Hex(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)

                
                    choice = "Fire Hex"
                    if 25 < target["Mana"]:
                        target["Mana"] -= 25
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            choice = "Fire Hex"
                            burn_chance = random.randint(1,1)
                            if burn_chance == 1:
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Burn"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                    print("They have been burnt")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Burn"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                    print("They have been burnt")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Burn"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                    print("They have been burnt")

                            print(f"{choice} is used")
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

            class Ice:
                def Hailstorm(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Hailstorm"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            if target["Attribute"] == "Wind":
                                Damage *= 1.5
                            choice = "Hailstorm"

                            Damage = round(Damage)
                            Damage /= 4
                            Damage = round(Damage)
                            num_Moves = random.randint(1,6)
                            for x in range(num_Moves):
                                Player_copy["Health"] -= Damage
                                chance = random.randint(1,8)
                                if chance == 1 or chance == 2:
                                    target["Defense"] -= 1
                                    print("\nDefense decreased by 1")
                                elif chance == 3 or chance == 4:
                                    target["Defense"] -= 5
                                    print("\nDefense decreased by 4")
                            Damage *= num_Moves
                            Damage = round(Damage)
                            print(f"\n{choice} is used\n")
                            print(f"\nThey hit {num_Moves} times")
                            print(target["Type"], f" does {Damage} damage")
                            
                        else:
                            print("You avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

                def Frostbound_Curse(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)

                
                    choice = "Frostbound Curse"
                    if 25 < target["Mana"]:
                        target["Mana"] -= 25
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            choice = "Frostbound Curse"
                            burn_chance = random.randint(1,1)
                            if burn_chance == 1:
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Freeze"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 2
                                    print("They have been burnt")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Freeze"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 2
                                    print("They have been burnt")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Freeze"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 2
                                    print("They have been burnt")

                            print(f"{choice} is used")
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

                def Frozen_Wasteland(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Frozen Wasteland"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            if target["Attribute"] == "Wind":
                                Damage *= 1.5
                            choice = "Frozen Wasteland"

                            Damage = round(Damage)
                            Damage /= 4
                            Damage = round(Damage)
                            num_Moves = random.randint(1,6)
                            for x in range(num_Moves):
                                Player_copy["Health"] -= Damage
                                chance = random.randint(1,8)
                                if chance == 1 or chance == 2:
                                    target["Defense"] -= 1
                                    print("\nDefense decreased by 1")
                                elif chance == 3 or chance == 4:
                                    target["Defense"] -= 5
                                    print("\nDefense decreased by 4")
                            Damage *= num_Moves
                            Damage = round(Damage)
                            print(f"\n{choice} is used\n")
                            print(f"\nThey hit {num_Moves} times")
                            print(target["Type"], f" does {Damage} damage")
                            
                        else:
                            print("You avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

                def Ice_Shard(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25 * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25 * Player_copy["Magic Damage"]/ (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Ice Shard"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            if target["Attribute"] == "Ice":
                                Damage *= 1.5
                            choice = "Ice Shard"
                            if (Player_copy["Max Health"] * random.uniform(0.05,0.15)) <= Damage:
                                freeze_chance = random.randint(1,5)
                                if freeze_chance == 1:
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 2
                                        print("They have been Frozen")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 2
                                        print("They have been Frozen")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 2
                                        print("They have been Frozen")
                            Damage = round(Damage)
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(f"They do {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

                def Heart_Of_The_Eternal_Winter(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25 * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25 * Player_copy["Magic Damage"]/ (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Heart of the Eternal Winter"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            if target["Attribute"] == "Ice":
                                Damage *= 1.5
                            choice = "Ice Shard"
                            if (Player_copy["Max Health"] * random.uniform(0.05,0.15)) <= Damage:
                                freeze_chance = random.randint(1,5)
                                if freeze_chance == 1:
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 2
                                        print("They have been Frozen")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 2
                                        print("They have been Frozen")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 2
                                        print("They have been Frozen")
                            Damage = round(Damage)
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(f"They do {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time


                def Ice_Lance(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 30 * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 30 * Player_copy["Magic Damage"]/ (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (30 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Ice Lance"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            if target["Attribute"] == "Ice":
                                Damage *= 1.5
                            choice = "Ice Lance"
                            if (Player_copy["Max Health"] * random.uniform(0.05,0.15)) <= Damage:
                                freeze_chance = random.randint(1,5)
                                if freeze_chance == 1:
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 2
                                        print("They have been Frozen")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 2
                                        print("They have been Frozen")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 2
                                        print("They have been Frozen")
                            Damage = round(Damage)
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(f"They do {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

                def Frost_Nova(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25 * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25 * Player_copy["Magic Damage"]/ (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Frost Nova"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            if target["Attribute"] == "Ice":
                                Damage *= 1.5
                            choice = "Frost Nova"
                            if (Player_copy["Max Health"] * random.uniform(0.05,0.15)) <= Damage:
                                freeze_chance = random.randint(1,5)
                                if freeze_chance == 1:
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 2
                                        print("They have been Frozen")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 2
                                        print("They have been Frozen")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 2
                                        print("They have been Frozen")
                            Damage = round(Damage)
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(f"They do {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time


                def Frost_Breath(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25 * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25 * Player_copy["Magic Damage"]/ (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Frost Breath"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            if target["Attribute"] == "Ice":
                                Damage *= 1.5
                            choice = "Frost Breath"
                            if (Player_copy["Max Health"] * random.uniform(0.05,0.15)) <= Damage:
                                freeze_chance = random.randint(1,5)
                                if freeze_chance == 1:
                                    if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 1"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 1"]["Duration"] = 2
                                        print("They have been Frozen")
                                    elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 2"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 2"]["Duration"] = 2
                                        print("They have been Frozen")
                                    elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                        Player_copy["Status Effects"]["Status 3"]["Type"] = "Freeze"
                                        Player_copy["Status Effects"]["Status 3"]["Duration"] = 2
                                        print("They have been Frozen")
                            Damage = round(Damage)
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(f"They do {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

            class Lightning:
                def Shock(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    

                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25 * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25 * Player_copy["Magic Damage"]/ (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Shock"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            if target["Attribute"] == "Lightning":
                                Damage *= 1.5
                            choice = "Shock"
                            Damage = round(Damage)
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f"does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time
            class Water:
                def River_Fist(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage += int( ((25 * target["Attack"]/  Player_copy["Defense"])/2))
                        Damage *= (1 + (target["Critical Damage"]/100))
                        print("\n\nCritical Hit!\n")
                    else:
                        Damage = int( 25    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage += int( ((25 * target["Attack"]/  Player_copy["Defense"])/2))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "River Fist"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            if target["Attribute"] == "Water":
                                Damage *= 1.5
                            choice = "River Fist"

                            Damage = round(Damage)
                            Player_copy["Health"] -= Damage
                            print(f"\n{choice} is used\n")
                            print(target["Type"],f" does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time
            class Earth:
                def Mud_Shot(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Mud Shot"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            if target["Attribute"] == "Earth":
                                Damage *= 1.5
                            choice = "Mud Shot"
                            mud_chance = random.randint(1,5)
                            if mud_chance == 1:
                                Player_copy["Accuracy"] -= (Player_copy["Accuracy"] * 0.1)
                                print(Player_copy["Type"]," Accuracy has decreased by 10%")
                            Damage = round(Damage)
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f" does {Damage} damage")
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time
                
                def Tremor(Player_copy,Enemy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target", None)
                    POI = kwargs.get("POI",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    if Turn_Time >= 1:
                        Target_Critical_Chance = target["Critical Chance"] / 100
                        if target["Category"] == "Beast":
                            Enemy_Critical_Chance *= 1.25
                            Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                        Percentage = random.random()
                        if Percentage <= Target_Critical_Chance:
                            Damage = int( 25   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                            Damage *= (1 + (target["Critical Damage"]/100))
                        else:
                            Damage = int( 25    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        while True:
                            try:   
                                    Mana_Amount = random.randint(1,target["Mana"])
                                    Damage_Amount = Mana_Amount * (25 / 50)
                                    Damage_Amount = round(Damage_Amount)
                                    Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                    Mana_Amount = round(Mana_Amount)
                                    if Mana_Amount > 0:
                                        break
                            except Exception as e:
                                print("Error:", e)
                        choice = "Tremor"
                        if Mana_Amount < target["Mana"]:
                            target["Mana"] -= Mana_Amount
                            Evasion_Chance = random.randint(1,100)
                            if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                                Damage += Damage_Amount
                                if target["Attribute"] == "Earth":
                                    Damage *= 1.5
                                choice = "Tremor"
                                if (Player_copy["Max Health"] * random.uniforn(0.1,0.25)) <= Damage:
                                    chance = random.randint(1,5)
                                    if chance == 1:
                                        Player_Skip = True 
                                        print("You are inflicted with stagger!\n")
                                        Player_copy["Speed"] -= (Player_copy["Speed"] * random.randint(0.1,0.2))
                                        Player_copy["Evasion"] -= (Player_copy["Evasion"] * random.randint(0.1,0.2))
                            

                                Player_copy["Health"] -= Damage
                                print(f"{choice} is used")
                                print(f"They do {Damage} damage")
                                
                            else:
                                print("You avoided the attack!")
                        else:
                            print("It failed because there is not enough mana\n")
                        Turn_Time -= 1
                    else:
                        print("\nNot enough Time\n")
                    return Player_copy,target,Turn_Time,Player_Skip

                def Earthshatter(Player_copy,Enemy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target", None)
                    POI = kwargs.get("POI",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    if Turn_Time >= 1:
                        Target_Critical_Chance = target["Critical Chance"] / 100
                        if target["Category"] == "Beast":
                            Enemy_Critical_Chance *= 1.25
                            Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                        Percentage = random.random()
                        if Percentage <= Target_Critical_Chance:
                            Damage = int( 25   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                            Damage *= (1 + (target["Critical Damage"]/100))
                        else:
                            Damage = int( 25    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        while True:
                            try:   
                                    Mana_Amount = random.randint(1,target["Mana"])
                                    Damage_Amount = Mana_Amount * (25 / 50)
                                    Damage_Amount = round(Damage_Amount)
                                    Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                    Mana_Amount = round(Mana_Amount)
                                    if Mana_Amount > 0:
                                        break
                            except Exception as e:
                                print("Error:", e)
                        choice = "Earthshatter"
                        if Mana_Amount < target["Mana"]:
                            target["Mana"] -= Mana_Amount
                            Evasion_Chance = random.randint(1,100)
                            if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                                Damage += Damage_Amount
                                if target["Attribute"] == "Earth":
                                    Damage *= 1.5
                                choice = "Tremor"
                                if (Player_copy["Max Health"] * random.uniforn(0.1,0.25)) <= Damage:
                                    chance = random.randint(1,5)
                                    if chance == 1:
                                        Player_Skip = True 
                                        print("You are inflicted with stagger!\n")
                                        Player_copy["Speed"] -= (Player_copy["Speed"] * random.randint(0.1,0.2))
                                        Player_copy["Evasion"] -= (Player_copy["Evasion"] * random.randint(0.1,0.2))
                            

                                Player_copy["Health"] -= Damage
                                print(f"{choice} is used")
                                print(f"They do {Damage} damage")
                                
                            else:
                                print("You avoided the attack!")
                        else:
                            print("It failed because there is not enough mana\n")
                        Turn_Time -= 1
                    else:
                        print("\nNot enough Time\n")
                    return Player_copy,target,Turn_Time,Player_Skip

            class Wind:
                def Stone_Slipstream(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Stone Slipstream"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            if target["Attribute"] == "Wind":
                                Damage *= 1.5
                            choice = "Stone Slipstream"

                            Damage = round(Damage)
                            Damage /= 4
                            Damage = round(Damage)
                            num_Moves = random.randint(1,6)
                            for x in range(num_Moves):
                                Player_copy["Health"] -= Damage
                                chance = random.randint(1,8)
                                if chance == 1 or chance == 2:
                                    target["Defense"] -= 1
                                    print("\nDefense decreased by 1")
                                elif chance == 3 or chance == 4:
                                    target["Defense"] -= 5
                                    print("\nDefense decreased by 4")
                            Damage *= num_Moves
                            Damage = round(Damage)
                            print(f"\n{choice} is used\n")
                            print(f"\nThey hit {num_Moves} times")
                            print(target["Type"], f" does {Damage} damage")
                            
                        else:
                            print("You avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time
            class Dark:


                def Despairing_Gaze(Player_copy,typewriters,Text_Speed,fade,Turn_Time):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,Player_copy["Mana"])
                                Power_Amount = Mana_Amount * (100 / 20)
                                Power_Amount = round(Power_Amount)
                                Mana_Amount = Mana_Amount * (1 + Player_copy["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    Player_copy["Attack"] -= Power_Amount
                    Player_copy["Accuracy"] -= Power_Amount
                    Player_copy["Speed"] -= Power_Amount
                    print(f"\n{Player_copy['Type']} is despairing\n")
                    print(f" {Power_Amount} Attack is Lost for 3 turns\n")
                    print(f" {Power_Amount} Accuracy is Lost for 3 turns\n")
                    print(f" {Power_Amount} Speed is Lost for 3 turns\n")
                    Turn_Time -= 0.5

                    return Player_copy,Turn_Time

                def Life_Drain(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25   * Player_copy["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25    * Player_copy["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Life Drain"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            if target["Attribute"] == "Dark":
                                Damage *= 1.5
                            choice = "Life Drain"

                            Damage = round(Damage)
                            if target["Category"] == "Demon":
                                Damage *= 1.5
                            Damage = round(Damage)
                            Player_copy["Health"] -= Damage
                            Health_Gained = round(Damage/2)
                            target["Health"] += Health_Gained
                            target["Health"] = round(target["Health"])
                            print(f"{choice} is used")
                            print(target["Type"],f" does {Damage} damage")
                            print(target["Type"],"Health is now",target["Health"])
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

                def Pharoahs_Curse(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)

                
                    choice = "Pharoahs Curse"
                    if 25 < target["Mana"]:
                        target["Mana"] -= 25
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            choice = "Pharoahs Curse"
                            burn_chance = random.randint(1,1)
                            if burn_chance == 1:
                                if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 1"]["Type"] = "Death"
                                    Player_copy["Status Effects"]["Status 1"]["Duration"] = 10
                                    print("You have been cursed")
                                elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 2"]["Type"] = "Death"
                                    Player_copy["Status Effects"]["Status 2"]["Duration"] = 10
                                    print("You have been cursed")
                                elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                    Player_copy["Status Effects"]["Status 3"]["Type"] = "Deatg"
                                    Player_copy["Status Effects"]["Status 3"]["Duration"] = 10
                                    print("You have been cursed")

                            print(f"{choice} is used")
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

                def Devour_Essence(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    

                    if Turn_Time >= 0.25:
                        while True:
                            try:   
                                    Mana_Amount = random.randint(1,target["Mana"])
                                    Power_Amount = Mana_Amount * (25 / 50)
                                    Power_Amount = round(Power_Amount)
                                    Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                    Mana_Amount = round(Mana_Amount)
                                    if Mana_Amount > 0:
                                        break
                            except Exception as e:
                                print("Error:", e)
                        if Mana_Amount < target["Mana"]:
                            target["Mana"] -= Mana_Amount
                            Evasion_Chance = random.randint(1,100)
                            if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                                choice = "Devour Essence"
                                stat = random.choice(["Max Health","Health","Attack","Defense","Accuracy","Speed","Evasion","Mana","Stamina","Magic Damage","Magic Density","Critical Chance","Critical Damage"])
                                if stat == "Max Health":
                                    target["Max Health"] += Power_Amount
                                    Player_copy["Max Health"] -= Power_Amount
                                if stat == "Health":
                                    target["Health"] += Power_Amount
                                    Player_copy["Health"] -= Power_Amount
                                if stat == "Attack":
                                    target["Attack"] += Power_Amount
                                    Player_copy["Attack"] -= Power_Amount
                                if stat == "Defense":
                                    target["Defense"] += Power_Amount
                                    Player_copy["Defense"] -= Power_Amount
                                if stat == "Accuracy":
                                    target["Accuracy"] += Power_Amount
                                    Player_copy["Accuracy"] -= Power_Amount
                                if stat == "Speed":
                                    target["Speed"] += Power_Amount
                                    Player_copy["Speed"] -= Power_Amount
                                if stat == "Evasion":
                                    target["Evasion"] += Power_Amount
                                    Player_copy["Evasion"] -= Power_Amount
                                if stat == "Mana":
                                    target["Mana"] += Power_Amount
                                    Player_copy["Mana"] -= Power_Amount
                                if stat == "Stamina":
                                    target["Stamina"] += Power_Amount
                                    Player_copy["Stamina"] -= Power_Amount
                                if stat == "Magic Damage":
                                    target["Magic Damage"] += Power_Amount
                                    Player_copy["Magic Damage"] -= Power_Amount
                                if stat == "Magic Density":
                                    target["Magic Density"] += Power_Amount
                                    Player_copy["Magic Density"] -= Power_Amount
                                if stat == "Critical Chance":
                                    target["Critical Chance"] += Power_Amount
                                    Player_copy["Critical Chance"] -= Power_Amount
                                if stat == "Critical Damage":
                                    target["Critical Damage"] += Power_Amount
                                    Player_copy["Critical Damage"] -= Power_Amount
                            else:
                                print("They evaded the attack!")
                        else:
                            print("Not enough Mana...")
                            
                        Turn_Time -= 0.25
                    else:
                        print("Not enough Time...")
                        
                    
                    return Player_copy,target,Turn_Time

                def Unstable_Mutation(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    

                    if Turn_Time >= 0.25:
                        while True:
                            try:   
                                    Mana_Amount = random.randint(1,target["Mana"])
                                    Power_Amount = Mana_Amount * (25 / 50)
                                    Power_Amount = round(Power_Amount)
                                    Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                    Mana_Amount = round(Mana_Amount)
                                    if Mana_Amount > 0:
                                        break
                            except Exception as e:
                                print("Error:", e)
                        if Mana_Amount < target["Mana"]:
                            target["Mana"] -= Mana_Amount
                            choice = "Unstable Mutation"
                            stat = random.choice(["Max Health","Health","Attack","Defense","Accuracy","Speed","Evasion","Mana","Stamina","Magic Damage","Magic Density","Critical Chance","Critical Damage"])
                            if stat == "Max Health":
                                target["Max Health"] += Power_Amount
                            if stat == "Health":
                                target["Health"] += Power_Amount
                            if stat == "Attack":
                                target["Attack"] += Power_Amount
                            if stat == "Defense":
                                target["Defense"] += Power_Amount
                            if stat == "Accuracy":
                                target["Accuracy"] += Power_Amount
                            if stat == "Speed":
                                target["Speed"] += Power_Amount
                            if stat == "Evasion":
                                target["Evasion"] += Power_Amount
                            if stat == "Mana":
                                target["Mana"] += Power_Amount
                            if stat == "Stamina":
                                target["Stamina"] += Power_Amount
                            if stat == "Magic Damage":
                                target["Magic Damage"] += Power_Amount
                            if stat == "Magic Density":
                                target["Magic Density"] += Power_Amount
                            if stat == "Critical Chance":
                                target["Critical Chance"] += Power_Amount
                            if stat == "Critical Damage":
                                target["Critical Damage"] += Power_Amount
                        else:
                            print("Not enough Mana...")
                            
                        Turn_Time -= 0.25
                    else:
                        print("Not enough Time...")
                        
                    
                    return Player_copy,target,Turn_Time
            class Poison:
                def Corrupting_Touch(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    if Turn_Time >= 0.5:
                        Enemy_Critical_Chance = target["Critical Chance"] / 100
                        if target["Category"] == "Beast":
                            Enemy_Critical_Chance *= 1.25
                            Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                        Percentage = random.random()
                        if Percentage <= Enemy_Critical_Chance:
                            Damage = int( 25 * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                            Damage *= (1 + (Player_copy["Critical Damage"]/100))
                        else:
                            Damage = int( 25 * Player_copy["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                        choice = "Corrupting Touch"
                        if Mana_Amount < target["Mana"]:
                            target["Mana"] -= Mana_Amount
                            Evasion_Chance = random.randint(1,100)
                            if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                                Damage += Damage_Amount
                                if target["Attribute"] == "Poison":
                                    Damage *= 1.5
                                choice = "Corrupting Touch"
                                if target["Category"] == "Demon":
                                    Damage *= 1.5
                                Damage = round(Damage)
                                if (Player_copy["Max Health"] * random.uniform(0.05,0.1)) <= Damage:
                                    poison_chance = random.randint(1,5)
                                    if poison_chance == 1:
                                        if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                            Player_copy["Status Effects"]["Status 1"]["Type"] = "Poison"
                                            Player_copy["Status Effects"]["Status 1"]["Duration"] = 2
                                            print("You have been Corrupted")
                                        elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                            Player_copy["Status Effects"]["Status 2"]["Type"] = "Poison"
                                            Player_copy["Status Effects"]["Status 2"]["Duration"] = 2
                                            print("You have been Corrupted")
                                        elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                            Player_copy["Status Effects"]["Status 3"]["Type"] = "Poison"
                                            Player_copy["Status Effects"]["Status 3"]["Duration"] = 2
                                            print("You have been Corrupted")

                                    
                                Damage = Damage / 5
                                Damage = round(Damage)
                                Player_copy["Health"] -= Damage
                                print(f"{choice} is used")
                                print(f"They do {Damage} damage")                                
                            else:
                                print("They avoided the attack!")
                        else:
                            print("It failed because there is not enough mana\n")
                        Turn_Time -= 0.5
                    else:
                        print("\nNot enough Time\n")
                    return Player_copy,target,Turn_Time

                def Toxin_Spray(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    if Turn_Time >= 0.5:
                        Enemy_Critical_Chance = target["Critical Chance"] / 100
                        if target["Category"] == "Beast":
                            Enemy_Critical_Chance *= 1.25
                            Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                        Percentage = random.random()
                        if Percentage <= Enemy_Critical_Chance:
                            Damage = int( 10 * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                            Damage *= (1 + (Player_copy["Critical Damage"]/100))
                        else:
                            Damage = int( 10 * Player_copy["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                        choice = "Toxin Spray"
                        if Mana_Amount < target["Mana"]:
                            target["Mana"] -= Mana_Amount
                            Evasion_Chance = random.randint(1,100)
                            if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                                Damage += Damage_Amount
                                if target["Attribute"] == "Poison":
                                    Damage *= 1.5
                                choice = "Toxin Spray"
                                if target["Category"] == "Demon":
                                 Damage *= 1.5
                                Damage = round(Damage)
                                if (Player_copy["Max Health"] * random.uniform(0.05,0.1)) <= Damage:
                                    poison_chance = random.randint(1,2)
                                    if poison_chance == 1:
                                        if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                            Player_copy["Status Effects"]["Status 1"]["Type"] = "Poison"
                                            Player_copy["Status Effects"]["Status 1"]["Duration"] = 2
                                            print("You have been Poisoned")
                                        elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                            Player_copy["Status Effects"]["Status 2"]["Type"] = "Poison"
                                            Player_copy["Status Effects"]["Status 2"]["Duration"] = 2
                                            print("You have been Poisoned")
                                        elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                            Player_copy["Status Effects"]["Status 3"]["Type"] = "Poison"
                                            Player_copy["Status Effects"]["Status 3"]["Duration"] = 2
                                            print("You have been Poisoned")

                                    
                                
                                Damage = round(Damage)
                                Player_copy["Health"] -= Damage
                                print(f"{choice} is used")
                                print(f"They do {Damage} damage")                                
                            else:
                                print("They avoided the attack!")
                        else:
                            print("It failed because there is not enough mana\n")
                        Turn_Time -= 0.5
                    else:
                        print("\nNot enough Time\n")
                    return Player_copy,target,Turn_Time
                
                def Noxious_Breath(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)

                
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 50    *  target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 50    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Noxious Breath"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            choice = "Noxious Breath"
                            if target["Attribute"] == "Poison":
                                Damage *= 1.5
                                if (Player_copy["Max Health"] * random.uniform(0.05,0.1)) <= Damage:
                                    poison_chance = random.randint(1,2)
                                    if poison_chance == 1:
                                        if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                            Player_copy["Status Effects"]["Status 1"]["Type"] = "Poison"
                                            Player_copy["Status Effects"]["Status 1"]["Duration"] = 2
                                            print("You have been Poisoned")
                                        elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                            Player_copy["Status Effects"]["Status 2"]["Type"] = "Poison"
                                            Player_copy["Status Effects"]["Status 2"]["Duration"] = 2
                                            print("You have been Poisoned")
                                        elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                            Player_copy["Status Effects"]["Status 3"]["Type"] = "Poison"
                                            Player_copy["Status Effects"]["Status 3"]["Duration"] = 2
                                            print("You have been Poisoned")

                            Damage = round(Damage)

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f"does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 1
                    return Player_copy,target,Turn_Time

            class Light:
                def Purify(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25    * Player_copy["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Purify"
                    if Mana_Amount < Player_copy["Mana"]:
                        Player_copy["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            if target["Attribute"] == "Light":
                                Damage *= 1.5
                            choice = "Purify"
                            Damage = round(Damage)

                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f"does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time 
        class Mind:
            def Dominate(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    choice = "Dominate"
                    if 50 < target["Mana"]:
                        target["Mana"] -= 50
                        if target["Level"] > Player_copy["Level"]:
                            print(f"\n\n{choice} is used\n")

                            if 25 <= Player_copy["Stamina"]:
                                Percentage = random.random()
                                Enemy_Critical_Chance = Player_copy["Critical Chance"] / 100
                                if Percentage <= Enemy_Critical_Chance:
                                    Damage = int( (10 * Player_copy["Attack"]/  Player_copy["Defense"]))
                                    Damage *= (1 + (Player_copy["Critical Damage"]/100))
                                    print("\n\nCritical Hit!\n")
                                else:
                                    Damage = int( (10 * Player_copy["Attack"]/  Player_copy["Defense"]))
                                Combat_cost = 25 * ( 1 - Player_copy["Magic Density"] /  500 )
                                Player_copy["Stamina"] -= Combat_cost
                                Evasion_Chance = random.randint(1,100)
                                choice = "Straight Punch"
                                Player_copy["Health"] -= Damage
                                print(f"{choice} is used")
                                print(Player_copy["Type"], f" does {Damage} damage to themself")

                            else:
                                print("Not enough Stamina\n")
                        else:
                            print("\nThey resisted!\n")
                    else:
                        print("\nIt failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time
        class Nature:
                def Grappling_Vines(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)

                    choice = "Grappling Vines"
                    if 50 < target["Mana"]:
                        target["Mana"] -= 50
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            chance = random.random()
                            print(f"\n\n{choice} is used\n")
                            if chance > 0.3:
                                Player_Skip = True
                                print("You are immobile!\n\n")
                            else:
                                print("\nIt Failed... \n\n")

                            
                        else:
                            print("\nThey avoided the attack!\n")
                    else:
                        print("\nIt failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time,Player_Skip 
                def Petrification(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)

                    choice = "Petrification"
                    if 50 < target["Mana"]:
                        target["Mana"] -= 50
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            chance = random.random()
                            print(f"\n\n{choice} is used\n")
                            if chance > 0.3:
                                Player_Skip = True
                                print("You are Stone!\n\n")
                            else:
                                print("\nIt Failed... \n\n")

                            
                        else:
                            print("\nYou avoided the attack!\n")
                    else:
                        print("\nIt failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time,Player_Skip 

                def Scarab_Swarm(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Stone Slipstream"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            choice = "Scarab Swarm"

                            Damage = round(Damage)
                            Damage /= 4
                            Damage = round(Damage)
                            num_Moves = random.randint(1,6)
                            for x in range(num_Moves):
                                Player_copy["Health"] -= Damage
                                chance = random.randint(1,8)
                                if chance == 1 or chance == 2:
                                    target["Defense"] -= 1
                                    print("\nDefense decreased by 1")
                                elif chance == 3 or chance == 4:
                                    target["Defense"] -= 5
                                    print("\nDefense decreased by 4")
                            Damage *= num_Moves
                            Damage = round(Damage)
                            print(f"\n{choice} is used\n")
                            print(f"\nThey hit {num_Moves} times")
                            print(target["Type"], f" does {Damage} damage")
                            
                        else:
                            print("You avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

                def Elemental_Barrage(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Elemental Barrage"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            choice = "Elemental Barrage"

                            Damage = round(Damage)
                            Damage /= 4
                            Damage = round(Damage)
                            num_Moves = random.randint(1,6)
                            for x in range(num_Moves):
                                Player_copy["Health"] -= Damage
                                chance = random.randint(1,8)
                                if chance == 1 or chance == 2:
                                    target["Defense"] -= 1
                                    print("\nDefense decreased by 1")
                                elif chance == 3 or chance == 4:
                                    target["Defense"] -= 5
                                    print("\nDefense decreased by 4")
                            Damage *= num_Moves
                            Damage = round(Damage)
                            print(f"\n{choice} is used\n")
                            print(f"\nThey hit {num_Moves} times")
                            print(target["Type"], f" does {Damage} damage")
                            
                        else:
                            print("You avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

                def Grand_Cataclysm(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (25 / 50)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Grand Cataclysm"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            choice = "Grand Cataclysm"

                            Damage = round(Damage)
                            Damage /= 4
                            Damage = round(Damage)
                            num_Moves = random.randint(1,6)
                            for x in range(num_Moves):
                                Player_copy["Health"] -= Damage
                                chance = random.randint(1,8)
                                if chance == 1 or chance == 2:
                                    target["Defense"] -= 1
                                    print("\nDefense decreased by 1")
                                elif chance == 3 or chance == 4:
                                    target["Defense"] -= 5
                                    print("\nDefense decreased by 4")
                            Damage *= num_Moves
                            Damage = round(Damage)
                            print(f"\n{choice} is used\n")
                            print(f"\nThey hit {num_Moves} times")
                            print(target["Type"], f" does {Damage} damage")
                            
                        else:
                            print("You avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

                def Celestial_Howl(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 10    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 10   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (10 / 100)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Celestial Howl"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f" does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

                def Wrath_Of_The_Apex(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 10    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 10   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (10 / 100)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Wrath of the Apex"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f" does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

        class Arcane:

            def Gravity_Crush(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 10    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 10   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (10 / 100)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Gravity Crush"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f" does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

            def Ethereal_Rupture(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 10    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 10   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (10 / 100)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Ethereal Rupture"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f" does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time


            def Unbound_Fury(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 10    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 10   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (10 / 100)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Unbound Fury"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f" does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

            def Arcane_Spear(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 10    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 10   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (10 / 100)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Arcane Spear"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f" does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

            def Mana_Blast(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 10    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 10   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (10 / 100)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Mana Blast"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f" does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

            def Eternal_Convergence(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 10    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 10   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (10 / 100)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Eternal Convergence"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f" does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time

            def Dimensional_Rift(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                    global typewriter,tw
                    typewriter = typewriters
                    tw = TW(delay=Text_Speed, jitter=True)
                    target = kwargs.get("target",None)
                    Turn_Time = kwargs.get("Turn_Time",None)
                    Enemy1 = kwargs.get("Enemy1",None)
                    Enemy2 = kwargs.get("Enemy2",None)
                    Enemy3 = kwargs.get("Enemy3",None)
                    
                    Enemy_Critical_Chance = target["Critical Chance"] / 100
                    if target["Category"] == "Beast":
                        Enemy_Critical_Chance *= 1.25
                        Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                    Percentage = random.random()
                    if Percentage <= Enemy_Critical_Chance:
                        Damage = int( 10    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                        Damage *= (1 + (target["Critical Damage"]/100))
                    else:
                        Damage = int( 10   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    while True:
                        try:   
                                Mana_Amount = random.randint(1,target["Mana"])
                                Damage_Amount = Mana_Amount * (10 / 100)
                                Damage_Amount = round(Damage_Amount)
                                Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                Mana_Amount = round(Mana_Amount)
                                if Mana_Amount > 0:
                                    break
                        except Exception as e:
                            print("Error:", e)
                    choice = "Dimensional Rift"
                    if Mana_Amount < target["Mana"]:
                        target["Mana"] -= Mana_Amount
                        Evasion_Chance = random.randint(1,100)
                        if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                            Damage += Damage_Amount
                            Player_copy["Health"] -= Damage
                            print(f"{choice} is used")
                            print(target["Type"],f" does {Damage} damage")
                            
                        else:
                            print("They avoided the attack!")
                    else:
                        print("It failed because there is not enough mana\n")
                    Turn_Time -= 0.5
                    return Player_copy,target,Turn_Time
            
            def Empower(target,typewriters,Text_Speed,fade,Turn_Time):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                while True:
                            try:   
                                    Mana_Amount = random.randint(1,target["Mana"])
                                    Power_Amount = Mana_Amount * (10 / 100)
                                    Power_Amount = round(Power_Amount)
                                    Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                    Mana_Amount = round(Mana_Amount)
                                    if Mana_Amount > 0:
                                        break
                            except Exception as e:
                                print("Error:", e)
                target["Buff"]["Value"] = Power_Amount
                target["Buff"]["Type"] = "Attack"
                target["Buff"]["Duration"] = 3
                target["Attack"] += target["Buff"]["Value"]
                print(f"\n{target['Type']} Feels their body surge with power\n")
                print(f" {Power_Amount} Attack is gained for 3 turns\n")
                Turn_Time -= 0.5

                return target,Turn_Time

            def Spell_Disruption(Player_copy,typewriters,Text_Speed,fade,Turn_Time):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                while True:
                    try:   
                            Mana_Amount = random.randint(1,Player_copy["Mana"])
                            Power_Amount = Mana_Amount * (100 / 20)
                            Power_Amount = round(Power_Amount)
                            Mana_Amount = Mana_Amount * (1 + Player_copy["Magic Density"] /  500 )
                            Mana_Amount = round(Mana_Amount)
                            if Mana_Amount > 0:
                                break
                    except Exception as e:
                        print("Error:", e)
                Player_copy["Mana"] -= Power_Amount
                print(f"\n{Player_copy['Type']} feels their mana flow be disrupted\n")
                print(f" {Power_Amount} Attack is gained for 3 turns\n")
                Turn_Time -= 0.5

                return Player_copy,Turn_Time

            def Divine_Ascension(target,typewriters,Text_Speed,fade,Turn_Time):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                while True:
                            try:   
                                    Mana_Amount = random.randint(1,target["Mana"])
                                    Power_Amount = Mana_Amount * (25 / 100)
                                    Power_Amount = round(Power_Amount)
                                    Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                                    Mana_Amount = round(Mana_Amount)
                                    if Mana_Amount > 0:
                                        break
                            except Exception as e:
                                print("Error:", e)
                target["Buff"]["Value"] = Power_Amount
                target["Buff"]["Type"] = "Attack"
                target["Buff"]["Duration"] = 3
                target["Attack"] += target["Buff"]["Value"]
                print(f"\n{target['Type']} Feels their body surge with power\n")
                print(f" {Power_Amount} Attack is gained for 3 turns\n")
                Turn_Time -= 0.5

                return target,Turn_Time

            def Phantom_Chorus(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                Enemy_Critical_Chance = target["Critical Chance"] / 100
                if target["Category"] == "Beast":
                    Enemy_Critical_Chance *= 1.25
                    Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                Percentage = random.random()
                if Percentage <= Enemy_Critical_Chance:
                    Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    Damage *= (1 + (target["Critical Damage"]/100))
                else:
                    Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                while True:
                    try:   
                            Mana_Amount = random.randint(1,target["Mana"])
                            Damage_Amount = Mana_Amount * (25 / 50)
                            Damage_Amount = round(Damage_Amount)
                            Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                            Mana_Amount = round(Mana_Amount)
                            if Mana_Amount > 0:
                                break
                    except Exception as e:
                        print("Error:", e)
                choice = "Phantom Chorus"
                if Mana_Amount < target["Mana"]:
                    target["Mana"] -= Mana_Amount
                    Evasion_Chance = random.randint(1,100)
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Damage += Damage_Amount
                        choice = "Phantom Chorus"

                        Damage = round(Damage)
                        Damage /= 4
                        Damage = round(Damage)
                        num_Moves = random.randint(1,6)
                        for x in range(num_Moves):
                            Player_copy["Health"] -= Damage
                            chance = random.randint(1,8)
                            if chance == 1 or chance == 2:
                                target["Defense"] -= 1
                                print("\nDefense decreased by 1")
                            elif chance == 3 or chance == 4:
                                target["Defense"] -= 5
                                print("\nDefense decreased by 4")
                        Damage *= num_Moves
                        Damage = round(Damage)
                        print(f"\n{choice} is used\n")
                        print(f"\nThey hit {num_Moves} times")
                        print(target["Type"], f" does {Damage} damage")
                        
                    else:
                        print("You avoided the attack!")
                else:
                    print("It failed because there is not enough mana\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time

            def Chrous_Of_Agony(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                Enemy_Critical_Chance = target["Critical Chance"] / 100
                if target["Category"] == "Beast":
                    Enemy_Critical_Chance *= 1.25
                    Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                Percentage = random.random()
                if Percentage <= Enemy_Critical_Chance:
                    Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    Damage *= (1 + (target["Critical Damage"]/100))
                else:
                    Damage = int( 25  * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                while True:
                    try:   
                            Mana_Amount = random.randint(1,target["Mana"])
                            Damage_Amount = Mana_Amount * (25 / 50)
                            Damage_Amount = round(Damage_Amount)
                            Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                            Mana_Amount = round(Mana_Amount)
                            if Mana_Amount > 0:
                                break
                    except Exception as e:
                        print("Error:", e)
                choice = "Chorus of Agony"
                if Mana_Amount < target["Mana"]:
                    target["Mana"] -= Mana_Amount
                    Evasion_Chance = random.randint(1,100)
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Damage += Damage_Amount
                        choice = "Chorus of Agony"

                        Damage = round(Damage)
                        Damage /= 4
                        Damage = round(Damage)
                        num_Moves = random.randint(1,6)
                        for x in range(num_Moves):
                            Player_copy["Health"] -= Damage
                            chance = random.randint(1,8)
                            if chance == 1 or chance == 2:
                                target["Defense"] -= 1
                                print("\nDefense decreased by 1")
                            elif chance == 3 or chance == 4:
                                target["Defense"] -= 5
                                print("\nDefense decreased by 4")
                        Damage *= num_Moves
                        Damage = round(Damage)
                        print(f"\n{choice} is used\n")
                        print(f"\nThey hit {num_Moves} times")
                        print(target["Type"], f" does {Damage} damage")
                        
                    else:
                        print("You avoided the attack!")
                else:
                    print("It failed because there is not enough mana\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time


            def Wailing_Blast(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                Enemy_Critical_Chance = target["Critical Chance"] / 100
                if target["Category"] == "Beast":
                    Enemy_Critical_Chance *= 1.25
                    Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                Percentage = random.random()
                if Percentage <= Enemy_Critical_Chance:
                    Damage = int( 10    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    Damage *= (1 + (target["Critical Damage"]/100))
                else:
                    Damage = int( 10   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                while True:
                    try:   
                            Mana_Amount = random.randint(1,target["Mana"])
                            Damage_Amount = Mana_Amount * (10 / 100)
                            Damage_Amount = round(Damage_Amount)
                            Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                            Mana_Amount = round(Mana_Amount)
                            if Mana_Amount > 0:
                                break
                    except Exception as e:
                        print("Error:", e)
                choice = "Wailing Blast"
                if Mana_Amount < target["Mana"]:
                    target["Mana"] -= Mana_Amount
                    Evasion_Chance = random.randint(1,100)
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Damage += Damage_Amount
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"],f" does {Damage} damage")
                        
                    else:
                        print("They avoided the attack!")
                else:
                    print("It failed because there is not enough mana\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time

            def Primal_Roar(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                Enemy_Critical_Chance = target["Critical Chance"] / 100
                if target["Category"] == "Beast":
                    Enemy_Critical_Chance *= 1.25
                    Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                Percentage = random.random()
                if Percentage <= Enemy_Critical_Chance:
                    Damage = int( 10    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    Damage *= (1 + (target["Critical Damage"]/100))
                else:
                    Damage = int( 10   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                while True:
                    try:   
                            Mana_Amount = random.randint(1,target["Mana"])
                            Damage_Amount = Mana_Amount * (10 / 100)
                            Damage_Amount = round(Damage_Amount)
                            Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                            Mana_Amount = round(Mana_Amount)
                            if Mana_Amount > 0:
                                break
                    except Exception as e:
                        print("Error:", e)
                choice = "Primal Roar"
                if Mana_Amount < target["Mana"]:
                    target["Mana"] -= Mana_Amount
                    Evasion_Chance = random.randint(1,100)
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Damage += Damage_Amount
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"],f" does {Damage} damage")
                        
                    else:
                        print("They avoided the attack!")
                else:
                    print("It failed because there is not enough mana\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time

            def Wrath_Of_The_Damned(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)
                
                Enemy_Critical_Chance = target["Critical Chance"] / 100
                if target["Category"] == "Beast":
                    Enemy_Critical_Chance *= 1.25
                    Enemy_Critical_Chance = round(Enemy_Critical_Chance)
                Percentage = random.random()
                if Percentage <= Enemy_Critical_Chance:
                    Damage = int( 10    * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                    Damage *= (1 + (target["Critical Damage"]/100))
                else:
                    Damage = int( 10   * target["Magic Damage"]    / (Player_copy["Defense"])    * (1 + target["Magic Density"] / 100))
                while True:
                    try:   
                            Mana_Amount = random.randint(1,target["Mana"])
                            Damage_Amount = Mana_Amount * (10 / 100)
                            Damage_Amount = round(Damage_Amount)
                            Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                            Mana_Amount = round(Mana_Amount)
                            if Mana_Amount > 0:
                                break
                    except Exception as e:
                        print("Error:", e)
                choice = "Wrath of the Damned"
                if Mana_Amount < target["Mana"]:
                    target["Mana"] -= Mana_Amount
                    Evasion_Chance = random.randint(1,100)
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        Damage += Damage_Amount
                        Player_copy["Health"] -= Damage
                        print(f"{choice} is used")
                        print(target["Type"],f" does {Damage} damage")
                        
                    else:
                        print("They avoided the attack!")
                else:
                    print("It failed because there is not enough mana\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time

            def Echoing_Curse(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                Enemy1 = kwargs.get("Enemy1",None)
                Enemy2 = kwargs.get("Enemy2",None)
                Enemy3 = kwargs.get("Enemy3",None)

            
                choice = "Echoing Curse"
                if 25 < target["Mana"]:
                    target["Mana"] -= 25
                    Evasion_Chance = random.randint(1,100)
                    if Evasion_Chance > (min(50,(Player_copy["Evasion"] * (1 - (target["Accuracy"]/100))))):
                        choice = "Echoing Curse"
                        burn_chance = random.randint(1,1)
                        if burn_chance == 1:
                            if Player_copy["Status Effects"]["Status 1"]["Type"] == "None":
                                Player_copy["Status Effects"]["Status 1"]["Type"] = "Echo"
                                Player_copy["Status Effects"]["Status 1"]["Duration"] = 3
                                print("They have been echoed")
                            elif Player_copy["Status Effects"]["Status 2"]["Type"] == "None":
                                Player_copy["Status Effects"]["Status 2"]["Type"] = "Echo"
                                Player_copy["Status Effects"]["Status 2"]["Duration"] = 3
                                print("They have been echoed")
                            elif Player_copy["Status Effects"]["Status 3"]["Type"] == "None":
                                Player_copy["Status Effects"]["Status 3"]["Type"] = "Echo"
                                Player_copy["Status Effects"]["Status 3"]["Duration"] = 3
                                print("They have been echoed")

                        print(f"{choice} is used")
                    else:
                        print("They avoided the attack!")
                else:
                    print("It failed because there is not enough mana\n")
                Turn_Time -= 0.5
                return Player_copy,target,Turn_Time


        class Support:
            def Heal(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                Turn_Time = kwargs.get("Turn_Time",None)
                target = kwargs.get("target",None)
                while True:
                    try:   
                        Mana_Amount = random.randint(1,target["Mana"])
                        Damage_Amount = Mana_Amount * (25 / 50)
                        Damage_Amount = round(Damage_Amount)
                        Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                        Mana_Amount = round(Mana_Amount)
                        if Mana_Amount > 0:
                            break
                    except Exception as e:
                        print("Error:", e)
                if Mana_Amount < target["Mana"]:
                    Power =  target["Magic Density"] *  (Mana_Amount /100)
                    Power = round(Power)
                    target["Health"] += Power
                    print(f"{Power} Health has been healed")
                else:
                    print("Not Enough Mana")
                Turn_Time -= 0.5
                return target,Turn_Time
            def Regenerate(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                Turn_Time = kwargs.get("Turn_Time",None)
                target = kwargs.get("target",None)
                while True:
                    try:   
                        Mana_Amount = random.randint(1,target["Mana"])
                        Damage_Amount = Mana_Amount * (50 / 50)
                        Damage_Amount = round(Damage_Amount)
                        Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                        Mana_Amount = round(Mana_Amount)
                        if Mana_Amount > 0:
                            break
                    except Exception as e:
                        print("Error:", e)
                if Mana_Amount < target["Mana"]:
                    Power =  target["Magic Density"] *  (Mana_Amount /100)
                    Power = round(Power)
                    target["Health"] += Power
                    print(f"{Power} Health has been healed")
                else:
                    print("Not Enough Mana")
                Turn_Time -= 0.5
                return target,Turn_Time

            def Mass_Regenerate(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                Turn_Time = kwargs.get("Turn_Time",None)
                target = kwargs.get("target",None)
                while True:
                    try:   
                        Mana_Amount = random.randint(1,target["Mana"])
                        Damage_Amount = Mana_Amount * (65 / 50)
                        Damage_Amount = round(Damage_Amount)
                        Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                        Mana_Amount = round(Mana_Amount)
                        if Mana_Amount > 0:
                            break
                    except Exception as e:
                        print("Error:", e)
                if Mana_Amount < target["Mana"]:
                    Power =  target["Magic Density"] *  (Mana_Amount /100)
                    Power = round(Power)
                    target["Health"] += Power
                    print(f"{Power} Health has been healed")
                else:
                    print("Not Enough Mana")
                Turn_Time -= 0.5
                return target,Turn_Time

            def Royal_Regenerate(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                Turn_Time = kwargs.get("Turn_Time",None)
                target = kwargs.get("target",None)
                while True:
                    try:   
                        Mana_Amount = random.randint(1,target["Mana"])
                        Damage_Amount = Mana_Amount * (75 / 50)
                        Damage_Amount = round(Damage_Amount)
                        Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                        Mana_Amount = round(Mana_Amount)
                        if Mana_Amount > 0:
                            break
                    except Exception as e:
                        print("Error:", e)
                if Mana_Amount < target["Mana"]:
                    Power =  target["Magic Density"] *  (Mana_Amount /100)
                    Power = round(Power)
                    target["Health"] += Power
                    print(f"{Power} Health has been healed")
                else:
                    print("Not Enough Mana")
                Turn_Time -= 0.5
                return target,Turn_Time

            def Mana_Conversion(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                Turn_Time = kwargs.get("Turn_Time",None)
                target = kwargs.get("target",None)
                while True:
                    try:   
                        Mana_Amount = random.randint(1,target["Mana"])
                        Damage_Amount = Mana_Amount * (75 / 50)
                        Damage_Amount = round(Damage_Amount)
                        Mana_Amount = Mana_Amount * (1 + target["Magic Density"] /  500 )
                        Mana_Amount = round(Mana_Amount)
                        if Mana_Amount > 0:
                            break
                    except Exception as e:
                        print("Error:", e)
                if Mana_Amount < target["Mana"]:
                    Power =  target["Magic Density"] *  (Mana_Amount /100)
                    Power = round(Power)
                    target["Health"] += Power
                    print(f"{Power} Health has been healed")
                else:
                    print("Not Enough Mana")
                Turn_Time -= 0.5
                return target,Turn_Time

            def Summon(target,typewriters,Text_Speed,fade,Enemy,Turn_Time):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                T = random.randint(1,3)

                if T == 1:
                    if target["Mana"] >= 70:
                        Ally = copy.deepcopy(Enemy["Tier 1"]["Wolf"])
                        target["Mana"] -= 70
                        print("\n A Wolf is Summoned\n")
                elif T == 2:
                    if target["Mana"] >= 50:
                        Ally = copy.deepcopy(Enemy["Tier 1"]["Goblin"])
                        target["Mana"] -= 50
                        print("\n A Goblin is Summoned\n")
                elif T == 3:
                    if target["Mana"] >= 65:
                        Ally = copy.deepcopy(Enemy["Tier 1"]["Skeleton"])
                        target["Mana"] -= 65
                        print("\n A Skeleton is Summoned\n")
                else:
                    Ally = None
                Turn_Time -= 1
                return {"Returning":[target,Ally,Turn_Time]}
        class Detection:
            def Analyse(Player_copy,typewriters,Text_Speed,fade,**kwargs):
                global typewriter,tw
                typewriter = typewriters
                tw = TW(delay=Text_Speed, jitter=True)
                target = kwargs.get("target",None)
                Turn_Time = kwargs.get("Turn_Time",None)
                choice = "Analyse"
                if 50 < target["Mana"]:
                    target["Mana"] -= 50
                    if target["Level"] > Player_copy["Level"]:
                        print(f"\n\n{choice} is used\n")
                        for key,value in Player_copy.items():
                            print(key,":",value,"\n")
                        back = input("---------------\n\nPress enter to return\n\n")
                    else:
                        print("It Failed...")
                else:
                    print("Not enough Mana")
                Turn_Time -= 0.5
                return target,Turn_Time
            


    class Methods:
        
        def Blood_Offering(target,typewriters,Text_Speed,fade):
            global typewriter,tw
            typewriter = typewriters
            tw = TW(delay=Text_Speed, jitter=True)
            health_lost =  random.choice([0.05,0.1,0.15,0.2])

            if health_lost == 0.05:
                target["Health"] -= (target["Max Health"] * health_lost)
                target["Buff"]["Value"] = ( (target["Attack"] * 0.1) + (target["Magic Damage"] * 0.1))  // 2
                target["Buff"]["Type"] = "Attack And Magic Attack"
                target["Buff"]["Duration"] = 3
                print("They offer thier blood to the Gods \n\n gain 10% more attack and magic attack\n\nLose 5% of max health")
            if health_lost == 0.1:
                target["Health"] -= (target["Max Health"] * health_lost)
                target["Buff"]["Value"] = ( (target["Attack"] * 0.25) + (target["Magic Damage"] * 0.25))  // 2
                target["Buff"]["Type"] = "Attack And Magic Attack"
                target["Buff"]["Duration"] = 3
                print("They offer thier blood to the Gods \n\n gain 25% more attack and magic attack\n\nLose 10% of max health")
            if health_lost == 0.15:
                target["Health"] -= (target["Max Health"] * health_lost)
                target["Buff"]["Value"] = ( (target["Attack"] * 0.4) + (target["Magic Damage"] * 0.4))  // 2
                target["Buff"]["Type"] = "Attack And Magic Attack"
                target["Buff"]["Duration"] = 3
                print("They offer thier blood to the Gods \n\n gain 40% more attack and magic attack\n\nLose 15% of max health")
            if health_lost == 0.2:
                target["Health"] -= (target["Max Health"] * health_lost)
                target["Buff"]["Value"] = ( (target["Attack"] * 0.6) + (target["Magic Damage"] * 0.6))  // 2
                target["Buff"]["Type"] = "Attack And Magic Attack"
                target["Buff"]["Duration"] = 3
                print("They offer thier blood to the Gods \n\n gain 60% more attack and magic attack\n\nLose 20% of max health")
            
            return target
        
        def Blood_Frenzy(target,typewriters,Text_Speed,fade):
            global typewriter,tw
            typewriter = typewriters
            tw = TW(delay=Text_Speed, jitter=True)
            target["Attack"] += (target["Attack"] * 0.5)
            target["Accuracy"] -= (target["Accuracy"] * 0.5)
            print("\n\nThe berserker starts breathing heavily eminating a dangerous presence\n")
            print("\nTheir physical attack increases by 50%\n")
            print("\nTheir accuracy decreases by 50%\n")
            return target
