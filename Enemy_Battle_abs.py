import random
import time
from datetime import datetime
import sys
import builtins
from Text_Writing_Style import TypeWriter as TW
from Enemy_Moves import Enemy_Move as EM
from gamalgo import gamalgo  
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


    
class Enemy_Battle:

    
    
    def Enemy1_Battle(Enemy,Enemy1,b,Player,Player_copy,Evasion1_Stopper,Defense1_Stopper,name,Game,Turn_Time,Player_Skip,typewriters,Text_Speed,fade,**kwargs):

        global typewriter,tw
        typewriter = typewriters
        tw = TW(delay=Text_Speed, jitter=True)
        Enemy2 = kwargs.get("Enemy2",None)
        Enemy3 = kwargs.get("Enemy3",None)

        Move = []
        Attack_Chance = 0
        Defense_Chance = 0
        Spell_Caster = False
        target = Enemy1

        while True:
            if Enemy1["Mana"] > 0:
                Spell_Caster = random.choice([False,True])                

            

            if "Cultist" in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Life Drain","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Quick Stab","Blood Offering"]
            elif "Berserker" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Ice Shard","Empower"]                       
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Bite","Slash","Quick Stab","Blood Frenzy"]
            elif "Rat" in Enemy1["Type"]:
                Attack_Chance = 0.4
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Golem" in Enemy1["Type"]:
                Attack_Chance = 0.4
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Tremor"]                      
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Tackle","Groundbreaker"]
            elif "Skeleton" in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain"]               
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Warrior" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Empower"] 
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Slash","Quick Stab","Axe Kick","Front Kick"]
            elif "Apprentice" in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Life Drain"]                        
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Wolf" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Slash","Tackle"]
            elif "Bandit" in Enemy1["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Fireball","Empower"]                      
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Slash","Quick Stab"]
            elif "Kobold" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Bite","Front Kick"]
            elif "Goblin" in Enemy1["Type"]and "Fighter" not in Enemy1["Type"] and "Archer" not in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Empower"]    
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Ghost" in Enemy1["Type"]:
                Spell_Caster = True
                Attack_Chance = 0.5
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Life Drain","Devour Essence"]
            elif "Imp" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Life Drain","Mana Blast"]                 
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Gladiator" in Enemy1["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Empower"] 
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Spinning Back Kick","Headbutt","Slash","Quick Stab"]
            elif "Executioner" in Enemy1["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Slash","Front Kick"]
            elif "Scavenger" in Enemy1["Type"]:
                Attack_Chance = 0.3
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Quick Stab","Front Kick"]
            elif "Homunculus" in Enemy1["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Life Drain","Devour Essence"]                    
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick"]
            elif "Archer" in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Aimed Shot"]
            elif "Spearman" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball"]                     
                elif Spell_Caster == False:
                    Move += ["Front Kick","Slash","Quick Stab"]
            elif "Spirit" in Enemy1["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Life Drain"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing"]
            elif "Summoner" in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower","Summon"]      
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Demon" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Fireball","Devour Essence","Life Drain"]                        
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Bite","Front Kick"]
            elif "Hound" in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Fighter" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Empower"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick","Spinning Back Kick"]
            elif "Rogue" in Enemy1["Type"] and ("Archer" or "Fighter")not in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]                     
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick","Slash","Quick Stab"]
            elif "Knight" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]                      
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Duelist" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]           
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Beast" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Slash","Tackle"]
            elif "Mage" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Ice Shard","Shock","Fireball","Life Drain","Purify","Grappling Vines","River Fist","Mud Shot","Stone Slipstream","Dominate","Heal"]                
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick"]
            elif "Slime" in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch"]                    
                elif Spell_Caster == False:
                    Move += ["Headbutt","Tackle"]
            elif "Trainee" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]                      
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Axe Kick","Spinning Back Kick","Slash","Quick Stab","Front Kick"]
            elif "Dog" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]                    
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Artificer" in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Life Drain"]                     
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Axe Kick","Front Kick"]
            elif "Spider" in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]                
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Snake" in Enemy1["Type"] or "Serpent" in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.55
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Crawler" in Enemy1["Type"]:
                Attack_Chance = 0.4
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite"]
            elif "Elemental" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast"] 
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick"]
            elif "Horror" in Enemy1["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Corrupting Touch","Devour Essence"]     
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Bite","Front Kick"]
            elif "Crow" in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.55
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Walker" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Front Kick","Straight Punch"]
            elif "Wraith" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Corrupting Touch","Devour Essence"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch"]
            elif "Warrior" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Servant" in Enemy1["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Bat" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]       
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Stalker" in Enemy1["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch","Life Drain","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Front Kick","Straight Punch"]
            elif "Sprite" in Enemy1["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast"]                       
                elif Spell_Caster == False:
                    Move += ["Headbutt","Front Kick"]
            elif "Lord" in Enemy1["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Empower"]                       
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Assassin" in Enemy1["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Quick Stab","Front Kick"]
            elif "Spawn" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Corrupting Touch"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Slash","Front Kick"]
            elif "Acolyte" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Devour Essence"]                            
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Blacksmith" in Enemy1["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Empower"]          
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Soldier" in Enemy1["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Experiment" in Enemy1["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Front Kick","Tackle"]
            elif "Ogre" in Enemy1["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Bite","Front Kick"]
            elif "Potion" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Toxin Spray"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Tackle"]
            elif "Ooze" in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Toxin Spray"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Tackle"]
            elif "Warden" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Shock","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Guard" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Raider" in Enemy1["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Robber" in Enemy1["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Front Kick"]
            elif "Troll" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]                        
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Front Kick"]
            elif "Thief" in Enemy1["Type"]:
                Attack_Chance = 0.4
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]    
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Quick Stab","Front Kick"]
            elif "Guardian" in Enemy1["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Front Kick"]
            elif "Lich" in Enemy1["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Champion" in Enemy1["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Automaton" in Enemy1["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Zombie" in Enemy1["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move+= ["Empower"]
                elif Spell_Caster == False:
                    Move += ["Impulsive Swing","Tackle","Bite","Headbutt"]
            elif "Phantom" in Enemy1["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.75
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Devour Essence","Empower"]
                elif Spell_Caster == False:
                    Move += ["Tackle"]




            if "Venom" in Enemy1["Type"] or "Swamp" in Enemy1["Type"] or "Bog" in Enemy1["Type"] or "Acid" in Enemy1["Type"] or "Toxic" in Enemy1["Type"] or "Venom" in Enemy1["Type"]:
                Enemy1["Attribute"] = "Poison"
                Move += ["Toxic Spray"]
            if "Rot" in Enemy1["Type"] or "Plague" in Enemy1["Type"] or "Disease" in Enemy1["Type"] or "Ruin" in Enemy1["Type"] or "Bone" in Enemy1["Type"]:
                Enemy1["Attribute"] = "Decay"
                Move += ["Corrupting Touch"]
            if "Ice" in Enemy1["Type"] or "Frost" in Enemy1["Type"] or "Frozen" in Enemy1["Type"] or "Snow" in Enemy1["Type"]:
                Enemy1["Attribute"] = "Ice"
                Move += ["Ice Shard"]
            if "Lightning" in Enemy1["Type"] or "Storm" in Enemy1["Type"] or "Tempest" in Enemy1["Type"] or "Thunder" in Enemy1["Type"] or "Charged" in Enemy1["Type"]:
                Enemy1["Attribute"] = "Lightning"
                Move += ["Shock"]
            if "Shadow" in Enemy1["Type"] or "Void" in Enemy1["Type"] or "Dark" in Enemy1["Type"] or "Night" in Enemy1["Type"] or "Phantom" in Enemy1["Type"] or "Lich" in Enemy1["Type"] or "Abyss" in Enemy1["Type"] or "Nightmare" in Enemy1["Type"] or "Demon Lord" in Enemy1["Type"] or "Cursed" in Enemy1["Type"] or "Eclipsed" in Enemy1["Type"]:
                Enemy1["Attribute"] = "Dark"
                Move += ["Corrupting Touch","Life Drain"]
            if "Alchemical" in Enemy1["Type"] or "Mutant" in Enemy1["Type"] or "Experiment" in Enemy1["Type"] or "Potion" in Enemy1["Type"] or "Mutation" in Enemy1["Type"] or "Living" in Enemy1["Type"] or "Mad Alchemist" in Enemy1["Type"] or "Tiny" in Enemy1["Type"] or "Chemical" in Enemy1["Type"]:
                Enemy1["Attribute"] = "Chemical"
                Move += ["Toxin Spray"]
            if "Fire" in Enemy1["Type"] or "Flame" in Enemy1["Type"] or "Burning" in Enemy1["Type"] or "Molten" in Enemy1["Type"] or "Inferno" in Enemy1["Type"] or  "Demon" in Enemy1["Type"] or "Ash" in Enemy1["Type"]:
                Enemy1["Attribute"] = "Fire"
                Move += ["Fireball"]
            if "Shield" in Enemy1["Type"] or "Stone" in Enemy1["Type"] or "Heavy" in Enemy1["Type"] or "Rust" in Enemy1["Type"] or "Steel" in Enemy1["Type"]:
                Enemy1["Defense"] += round(Enemy1["Defense"] * 0.01)
                Move += ["Groundbreaker"]
            if "Ritual" in Enemy1["Type"] or "Ancient" in Enemy1["Type"] or "Tomb" in Enemy1["Type"]:
                Enemy1["Attribute"] = "Cursed"
                Move += ["Devour Essence"]
            if "Bridge" in Enemy1["Type"]:
                Enemy1["Attribute"] = "Bridge"
            if "Armory" in Enemy1["Type"]:
                Enemy1["Attribute"] = "Armory"
                armory_grab = random.choice(["Helmet","Shoulderwear","Armwear","Chestplate","Legwear","Footwear","Weapon","Offhand"])
                print (Enemy1["Type"]," absorbs a ",armory_grab," from their interdimensional armory")
                if armory_grab == "Helmet":
                    Enemy1["Defense"] *= 1.03
                    Enemy1["Defense"] = round(Enemy1["Defense"])
                if armory_grab == "Shoulderwear":
                    Enemy1["Defense"] *= 1.04
                    Enemy1["Defense"] = round(Enemy1["Defense"])
                if armory_grab == "Armwear":
                    Enemy1["Attack"] *= 1.03
                    Enemy1["Attack"] = round(Enemy1["Attack"])
                if armory_grab == "Chestplate":
                    Enemy1["Defense"] *= 1.1
                    Enemy1["Defense"] = round(Enemy1["Defense"])
                if armory_grab == "Legwear":
                    Enemy1["Defense"] *= 1.05
                    Enemy1["Defense"] = round(Enemy1["Defense"])
                if armory_grab == "Footwear":
                    Enemy1["Defense"] *= 1.08
                    Enemy1["Defense"] = round(Enemy1["Defense"])
                if armory_grab == "Weapon":
                    Enemy1["Attack"] *= 1.08
                    Enemy1["Attack"] = round(Enemy1["Attack"])
                if armory_grab == "Offhand":
                    Enemy1["Defense"] *= 1.07
                    Enemy1["Defense"] = round(Enemy1["Defense"])
                                                                
            if "Arena" in Enemy1["Type"] or "Pit" in Enemy1["Type"]:
                Enemy1["Attribute"] = "Crowd"
                Move += ["Empower"]
            if "Rogue" in Enemy1["Type"] or "Wind" in Enemy1["Type"] or "Dust" in Enemy1["Type"]:
                Enemy1["Attribute "] = "Agile"
                Enemy1["Speed"] += round(Enemy1["Speed"] * 0.01)
                Move += ["Stone Slipstream"]
            if "War" in Enemy1["Type"]:
                Enemy1["Attribute"] = "Aggressive"
                Enemy1["Attack"] += round(Enemy1["Attack"] * 0.05)
                Move += ["Empower"]

            if Enemy1["Category"] == "Undead":
                Move += ["Corrupting Touch"]
                if Attack_Chance <= 0.9 and Defense_Chance <= 0.9:
                    Attack_Chance += 0.1
                    Defense_Chance += 0.1
                else:
                    Attack_Chance = 1
                    Defense_Chance = 0

            if Enemy1["Category"] == "Humanoid":
                Move += ["Mana Blast"]
                if Attack_Chance >= 0.1:
                    Attack_Chance -= 0.1
                else:
                    Attack_Chance = 0
                    
            if Enemy1["Category"] == "Demon":
                Move += ["Fireball"]
                if Attack_Chance <= 0.8 and Defense_Chance <= 0.8:
                    Attack_Chance += 0.2
                    Defense_Chance += 0.2
                else:
                    Attack_Chance = 1
                    Defense_Chance = 0
            if Enemy1["Category"] == "Beast":
                Move += ["Empower"]
                if Attack_Chance <= 0.8 and Defense_Chance <= 0.8:
                    Attack_Chance += 0.2
                    Defense_Chance += 0.2
                else:
                    Attack_Chance = 1
                    Defense_Chance = 0
                    
            if Enemy1["Category"] == "Abberation":
                m = random.randint(1,3)
                if m == 1:
                    if Attack_Chance <= 0.8 and Defense_Chance <= 0.8:
                        Attack_Chance += 0.2
                        Defense_Chance += 0.2
                    else:
                        Attack_Chance = 1
                        Defense_Chance = 0
                if m == 2:
                    if Attack_Chance >= 0.2:
                        Attack_Chance -= 0.2
                    else:
                        Attack_Chance = 0
                if m == 3:
                    if Attack_Chance >= 0.2 and Defense_Chance >= 0.2:
                        Attack_Chance -= 0.2
                        Defense_Chance -= 0.2
                    else:
                        Attack_Chance = 0
                        Defense_Chance = 0
            if Enemy1["Category"] == "Construct":
                if Attack_Chance >= 0.1:
                    Attack_Chance -= 0.1
                else:
                    Attack_Chance = 0
            if Enemy1["Category"] == "Elemental":
                Enemy1["Magic Density"] *= 1.01
                Enemy1["Magic Density"] = round(Enemy1["Magic Density"])
            if Enemy1["Behaviour"] == "Aggressive":
                if Attack_Chance <= 0.8 and Defense_Chance <= 0.8:
                    Attack_Chance += 0.2
                    Defense_Chance += 0.2
                else:
                    Attack_Chance = 1
                    Defense_Chance = 0
            if Enemy1["Behaviour"] == "Defensive":
                if Attack_Chance >= 0.1:
                    Attack_Chance -= 0.1
                else:
                    Attack_Chance = 0
            if Enemy1["Behaviour"] == "Evasive":
                if Attack_Chance >= 0.1 and Defense_Chance >= 0.1:
                    Attack_Chance -= 0.1
                    Defense_Chance -= 0.1
                else:
                    Attack_Chance = 0
                    Defense_Chance = 0

            Move_Selected = random.choice(Move)


                    
            ratio = random.random()
            if ratio <= Attack_Chance:
                    if Enemy1["Mana"] > 0:
                        if Move_Selected in ["Mana Blast"] and Turn_Time >= 0.5:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Arcane.Mana_Blast(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                        if Move_Selected in ["Tremor"] and Turn_Time >= 1:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Elemental.Ground.Tremor(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)            
                            break
                        elif Move_Selected in ["Fireball"] and Turn_Time >= 0.5:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Elemental.Fire.Fireball(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Ice Shard"] and Turn_Time >= 0.5:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Elemental.Ice.Ice_Shard(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Shock"] and Turn_Time >= 0.5:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Elemental.Lightning.Shock(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Life Drain"] and Turn_Time >= 0.5:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Elemental.Dark.Life_Drain(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Summon"] and Turn_Time >= 1:
                                            Result = EM.Spell_Moves.Arcane.Summon(target,typewriter,Text_Speed,fade,Enemy,Turn_Time)
                                            target = Result["Returning"][0]
                                            if Enemy2 == None:
                                                Enemy2 = Result["Returning"][1]
                                                b = 2
                                            elif Enemy3 == None:
                                                Enemy3 = Result["Returning"][1]
                                                b = 3
                                            target = Result["Returning"][2]
                                            break
                        elif Move_Selected in ["Empower"] and Turn_Time >= 0.5:
                            target,Turn_Time = EM.Spell_Moves.Arcane.Empower(target,typewriter,Text_Speed,fade,Turn_Time)
                            break
                        elif Move_Selected in ["Devour Essence"] and Turn_Time >= 0.25:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Elemental.Dark.Devour_Essence(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Corrupting Touch"] and Turn_Time >= 0.5:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Elemental.Poison.Corrupting_Touch(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Purify"] and Turn_Time >= 0.5:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Elemental.Light.Purify(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Grappling Vines"] and Turn_Time >= 0.5:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Nature.Grappling_Vines(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["River Fist"] and Turn_Time >= 0.5:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Elemental.Water.River_Fist(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Mud Shot"] and Turn_Time >= 0.5:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Elemental.Earth.Mud_Shot(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Stone Slipstream"] and Turn_Time >= 0.5:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Elemental.Wind.Stone_Slipstream(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Dominate"] and Turn_Time >= 0.5:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Mind.Dominate(Player_copy,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Heal"] and Turn_Time >= 0.5:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Support.Heal(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Toxin Spray"] and Turn_Time >= 0.5:
                            Player_copy,Enemy1,Turn_Time = EM.Spell_Moves.Elemental.Poison.Toxin_Spray(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                            break
                    if Move_Selected in ["Straight Punch"] and Turn_Time >= 0.5:
                        Player_copy,Enemy1,Turn_Time = EM.Melee_Moves.Arms.Straight_Punch(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Impulsive Swing"] and Turn_Time >= 1:
                        Player_copy,Enemy1,Turn_Time,Player_Skip = EM.Melee_Moves.Arms.Impulsive_Swing(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Front Kick"] and Turn_Time >= 0.5:
                        Player_copy,Enemy1,Turn_Time = EM.Melee_Moves.Legs.Front_Kick(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Headbutt"] and Turn_Time >= 1:
                        Player_copy,Enemy1,Turn_Time,Player_Skip = EM.Melee_Moves.Head.Headbutt(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Bite"] and Turn_Time >= 0.5:
                        Player_copy,Enemy1,Turn_Time = EM.Melee_Moves.Arms.Straight_Punch(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Slash"] and Turn_Time >= 0.5:
                        Player_copy,Enemy1,Turn_Time = EM.Melee_Moves.Arms.Slash(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Quick Stab"] and Turn_Time >= 0.5:
                        Player_copy,Enemy1,Turn_Time = EM.Melee_Moves.Arms.Quick_Stab(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Tackle"] and Turn_Time >= 0.5:
                        Player_copy,Enemy1,Turn_Time = EM.Melee_Moves.Arms.Tackle(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Spinning Back Kick"] and Turn_Time >= 1:
                        Player_copy,Enemy1,Turn_Time,Player_Skip = EM.Melee_Moves.Legs.Spinning_Back_Kick(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Axe Kick"] and Turn_Time >= 1:
                        Player_copy,Enemy1,Turn_Time,Player_Skip = EM.Melee_Moves.Legs.Axe_Kick(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Blood Offering"]:
                        target = EM.Methods.Blood_Offering(target,typewriter,Text_Speed,fade)
                        break
                    elif Move_Selected in ["Blood Frenzy"]:
                        target = EM.Methods.Blood_Frenzy(target,typewriter,Text_Speed,fade)
                        break                    
                    elif Move_Selected in ["Aimed Shot"] and Turn_Time >= 0.5:
                        Player_copy,Enemy1,Turn_Time = EM.Melee_Moves.Arms.Aimed_Shot(Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Groundbreaker"] and Turn_Time >= 1:
                        Player_copy,Enemy1,Turn_Time,Player_Skip = EM.Melee_Moves.Legs.Groundbreaker(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Enemy1=Enemy1,Turn_Time=Turn_Time,target=target)
                        break
                    else:
                        Turn_Time -= Turn_Time
                        break
            elif ratio > Attack_Chance and ratio <= Defense_Chance:                    
                Turn_Time -= Turn_Time
                if Enemy1["Mana"] > 10:
                    Heal = (1+ (Enemy1["Max Health"]* 0.05))
                    Heal = round(Heal)
                    Enemy1["Mana"] -= (Enemy1["Mana"] * 0.1)
                    Enemy1["Mana"] = round(Enemy1["Mana"])
                    Enemy1["Health"] += Heal
                    print(f"\n",Enemy1["Type"]," casts a heal spell\n")
                    print(f"\n+ {Heal} health\n")
                else:
                    print(f"\n",Enemy1["Type"]," does not have enough mana to cast a heal spell\n")
                    print(f"\n",Enemy1["Type"]," braces to withstand your next attack\n")
                    if Enemy1["Attribute"] == "Bridge":
                        Enemy1["Defense"] += 20
                    else:
                        Enemy1["Defense"] += 10
                    Defense1_Stopper = True
                break

                    
            elif ratio > Defense_Chance:
                Turn_Time -= Turn_Time
                Enemy1["Evasion"] += (Enemy1["Evasion"] * 0.1)
                Enemy1["Evasion"] = round(Enemy1["Evasion"])
                print(f"\n",Enemy1["Type"]," moves away growing wary\n")
                print("+ 10 Evasion")
                Evasion1_Stopper = True
                break





        return  Enemy1,Enemy2,Enemy3,Player_copy,Evasion1_Stopper,Defense1_Stopper,Turn_Time,Player_Skip,Move,b

    def Enemy2_Battle(Enemy,Enemy2,b,Player,Player_copy,Evasion2_Stopper,Defense2_Stopper,name,Game,Turn_Time,Player_Skip,typewriters,Text_Speed,fade,**kwargs):

        global typewriter,tw
        typewriter = typewriters
        tw = TW(delay=Text_Speed, jitter=True)
        Enemy1 = kwargs.get("Enemy1",None)
        Enemy3 = kwargs.get("Enemy3",None)

        Move = []
        Attack_Chance = 0
        Defense_Chance = 0
        Spell_Caster = False
        target = Enemy2

        while True:
            if Enemy2["Mana"] > 0:
                Spell_Caster = random.choice([False,True])           

            

            if "Cultist" in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Life Drain","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Quick Stab","Blood Offering"]
            elif "Berserker" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Ice Shard","Empower"]                       
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Bite","Slash","Quick Stab","Blood Frenzy"]
            elif "Rat" in Enemy2["Type"]:
                Attack_Chance = 0.4
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Golem" in Enemy2["Type"]:
                Attack_Chance = 0.4
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Tremor"]                      
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Tackle","Groundbreaker"]
            elif "Skeleton" in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain"]               
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Warrior" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard"] 
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Slash","Quick Stab","Axe Kick","Front Kick"]
            elif "Apprentice" in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Life Drain"]                        
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Wolf" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Slash","Tackle"]
            elif "Bandit" in Enemy2["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Fireball","Empower"]                      
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Slash","Quick Stab"]
            elif "Kobold" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Bite","Front Kick"]
            elif "Goblin" in Enemy2["Type"]and "Fighter" not in Enemy2["Type"] and "Archer" not in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Empower"]    
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Ghost" in Enemy2["Type"]:
                Spell_Caster = True
                Attack_Chance = 0.5
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Life Drain","Devour Essence"]
            elif "Imp" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Life Drain","Mana Blast"]                 
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Gladiator" in Enemy2["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Empower"] 
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Spinning Back Kick","Headbutt","Slash","Quick Stab"]
            elif "Executioner" in Enemy2["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Slash","Front Kick"]
            elif "Scavenger" in Enemy2["Type"]:
                Attack_Chance = 0.3
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Quick Stab","Front Kick"]
            elif "Homunculus" in Enemy2["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Life Drain","Devour Essence"]                    
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick"]
            elif "Archer" in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Aimed Shot"]
            elif "Spearman" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball"]                     
                elif Spell_Caster == False:
                    Move += ["Front Kick","Slash","Quick Stab"]
            elif "Spirit" in Enemy2["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Life Drain"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing"]
            elif "Summoner" in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower","Summon"]      
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Demon" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Fireball","Devour Essence","Life Drain"]                        
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Bite","Front Kick"]
            elif "Hound" in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Fighter" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Empower"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick","Spinning Back Kick"]
            elif "Rogue" in Enemy2["Type"] and ("Archer" or "Fighter")not in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]                     
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick","Slash","Quick Stab"]
            elif "Knight" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]                      
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Duelist" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]           
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Beast" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Slash","Tackle"]
            elif "Mage" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Ice Shard","Shock","Fireball","Life Drain","Purify","Grappling Vines","River Fist","Mud Shot","Stone Slipstream","Dominate","Heal"]                
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick"]
            elif "Slime" in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch"]                    
                elif Spell_Caster == False:
                    Move += ["Headbutt","Tackle"]
            elif "Trainee" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]                      
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Axe Kick","Spinning Back Kick","Slash","Quick Stab","Front Kick"]
            elif "Dog" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]                    
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Artificer" in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Life Drain"]                     
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Axe Kick","Front Kick"]
            elif "Spider" in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]                
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Snake" in Enemy2["Type"] or "Serpent" in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.55
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Crawler" in Enemy2["Type"]:
                Attack_Chance = 0.4
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite"]
            elif "Elemental" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast"] 
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick"]
            elif "Horror" in Enemy2["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Corrupting Touch","Devour Essence"]     
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Bite","Front Kick"]
            elif "Crow" in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.55
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Walker" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Front Kick","Straight Punch"]
            elif "Wraith" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Corrupting Touch","Devour Essence"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch"]
            elif "Warrior" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Servant" in Enemy2["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Bat" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]       
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Stalker" in Enemy2["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch","Life Drain","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Front Kick","Straight Punch"]
            elif "Sprite" in Enemy2["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast"]                       
                elif Spell_Caster == False:
                    Move += ["Headbutt","Front Kick"]
            elif "Lord" in Enemy2["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Empower"]                       
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Assassin" in Enemy2["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Quick Stab","Front Kick"]
            elif "Spawn" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Corrupting Touch"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Slash","Front Kick"]
            elif "Acolyte" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Devour Essence"]                            
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Blacksmith" in Enemy2["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Empower"]          
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Soldier" in Enemy2["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Experiment" in Enemy2["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Front Kick","Tackle"]
            elif "Ogre" in Enemy2["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Bite","Front Kick"]
            elif "Potion" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Toxin Spray"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Tackle"]
            elif "Ooze" in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Toxin Spray"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Tackle"]
            elif "Warden" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Shock","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Guard" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Raider" in Enemy2["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Robber" in Enemy2["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Front Kick"]
            elif "Troll" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]                        
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Front Kick"]
            elif "Thief" in Enemy2["Type"]:
                Attack_Chance = 0.4
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]    
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Quick Stab","Front Kick"]
            elif "Guardian" in Enemy2["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Front Kick"]
            elif "Lich" in Enemy2["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Champion" in Enemy2["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Automaton" in Enemy2["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Zombie" in Enemy2["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move+= ["Empower"]
                elif Spell_Caster == False:
                    Move += ["Impulsive Swing","Tackle","Bite","Headbutt"]
            elif "Phantom" in Enemy2["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.75
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Devour Essence","Empower"]
                elif Spell_Caster == False:
                    Move += ["Tackle"]




            if "Venom" in Enemy2["Type"] or "Swamp" in Enemy2["Type"] or "Bog" in Enemy2["Type"] or "Acid" in Enemy2["Type"] or "Toxic" in Enemy2["Type"] or "Venom" in Enemy2["Type"]:
                Enemy2["Attribute"] = "Poison"
                Move += ["Toxic Spray"]
            if "Rot" in Enemy2["Type"] or "Plague" in Enemy2["Type"] or "Disease" in Enemy2["Type"] or "Ruin" in Enemy2["Type"] or "Bone" in Enemy2["Type"]:
                Enemy2["Attribute"] = "Decay"
                Move += ["Corrupting Touch"]
            if "Ice" in Enemy2["Type"] or "Frost" in Enemy2["Type"] or "Frozen" in Enemy2["Type"] or "Snow" in Enemy2["Type"]:
                Enemy2["Attribute"] = "Ice"
                Move += ["Ice Shard"]
            if "Lightning" in Enemy2["Type"] or "Storm" in Enemy2["Type"] or "Tempest" in Enemy2["Type"] or "Thunder" in Enemy2["Type"] or "Charged" in Enemy2["Type"]:
                Enemy2["Attribute"] = "Lightning"
                Move += ["Shock"]
            if "Shadow" in Enemy2["Type"] or "Void" in Enemy2["Type"] or "Dark" in Enemy2["Type"] or "Night" in Enemy2["Type"] or "Phantom" in Enemy2["Type"] or "Lich" in Enemy2["Type"] or "Abyss" in Enemy2["Type"] or "Nightmare" in Enemy2["Type"] or "Demon Lord" in Enemy2["Type"] or "Cursed" in Enemy2["Type"] or "Eclipsed" in Enemy2["Type"]:
                Enemy2["Attribute"] = "Dark"
                Move += ["Corrupting Touch","Life Drain"]
            if "Alchemical" in Enemy2["Type"] or "Mutant" in Enemy2["Type"] or "Experiment" in Enemy2["Type"] or "Potion" in Enemy2["Type"] or "Mutation" in Enemy2["Type"] or "Living" in Enemy2["Type"] or "Mad Alchemist" in Enemy2["Type"] or "Tiny" in Enemy2["Type"] or "Chemical" in Enemy2["Type"]:
                Enemy2["Attribute"] = "Chemical"
                Move += ["Toxin Spray"]
            if "Fire" in Enemy2["Type"] or "Flame" in Enemy2["Type"] or "Burning" in Enemy2["Type"] or "Molten" in Enemy2["Type"] or "Inferno" in Enemy2["Type"] or  "Demon" in Enemy2["Type"] or "Ash" in Enemy2["Type"]:
                Enemy2["Attribute"] = "Fire"
                Move += ["Fireball"]
            if "Shield" in Enemy2["Type"] or "Stone" in Enemy2["Type"] or "Heavy" in Enemy2["Type"] or "Rust" in Enemy2["Type"] or "Steel" in Enemy2["Type"]:
                Enemy2["Defense"] += round(Enemy2["Defense"] * 0.01)
                Move += ["Groundbreaker"]
            if "Ritual" in Enemy2["Type"] or "Ancient" in Enemy2["Type"] or "Tomb" in Enemy2["Type"]:
                Enemy2["Attribute"] = "Cursed"
                Move += ["Devour Essence"]
            if "Bridge" in Enemy2["Type"]:
                Enemy2["Attribute"] = "Bridge"
            if "Armory" in Enemy2["Type"]:
                Enemy2["Attribute"] = "Armory"
                armory_grab = random.choice(["Helmet","Shoulderwear","Armwear","Chestplate","Legwear","Footwear","Weapon","Offhand"])
                print (Enemy2["Type"]," absorbs a ",armory_grab," from their interdimensional armory")
                if armory_grab == "Helmet":
                    Enemy2["Defense"] *= 1.03
                    Enemy2["Defense"] = round(Enemy2["Defense"])
                if armory_grab == "Shoulderwear":
                    Enemy2["Defense"] *= 1.04
                    Enemy2["Defense"] = round(Enemy2["Defense"])
                if armory_grab == "Armwear":
                    Enemy2["Attack"] *= 1.03
                    Enemy2["Attack"] = round(Enemy2["Attack"])
                if armory_grab == "Chestplate":
                    Enemy2["Defense"] *= 1.1
                    Enemy2["Defense"] = round(Enemy2["Defense"])
                if armory_grab == "Legwear":
                    Enemy2["Defense"] *= 1.05
                    Enemy2["Defense"] = round(Enemy2["Defense"])
                if armory_grab == "Footwear":
                    Enemy2["Defense"] *= 1.08
                    Enemy2["Defense"] = round(Enemy2["Defense"])
                if armory_grab == "Weapon":
                    Enemy2["Attack"] *= 1.08
                    Enemy2["Attack"] = round(Enemy2["Attack"])
                if armory_grab == "Offhand":
                    Enemy2["Defense"] *= 1.07
                    Enemy2["Defense"] = round(Enemy2["Defense"])
                                                                
            if "Arena" in Enemy2["Type"] or "Pit" in Enemy2["Type"]:
                Enemy2["Attribute"] = "Crowd"
                Move += ["Empower"]
            if "Rogue" in Enemy2["Type"] or "Wind" in Enemy2["Type"] or "Dust" in Enemy2["Type"]:
                Enemy2["Attribute "] = "Agile"
                Enemy2["Speed"] += round(Enemy2["Speed"] * 0.01)
                Move += ["Stone Slipstream"]
            if "War" in Enemy2["Type"]:
                Enemy2["Attribute"] = "Aggressive"
                Enemy2["Attack"] += round(Enemy2["Attack"] * 0.05)
                Move += ["Empower"]

            if Enemy2["Category"] == "Undead":
                Move += ["Corrupting Touch"]
                if Attack_Chance <= 0.9 and Defense_Chance <= 0.9:
                    Attack_Chance += 0.1
                    Defense_Chance += 0.1
                else:
                    Attack_Chance = 1
                    Defense_Chance = 0

            if Enemy2["Category"] == "Humanoid":
                Move += ["Mana Blast"]
                if Attack_Chance >= 0.1:
                    Attack_Chance -= 0.1
                else:
                    Attack_Chance = 0
                    
            if Enemy2["Category"] == "Demon":
                Move += ["Fireball"]
                if Attack_Chance <= 0.8 and Defense_Chance <= 0.8:
                    Attack_Chance += 0.2
                    Defense_Chance += 0.2
                else:
                    Attack_Chance = 1
                    Defense_Chance = 0
            if Enemy2["Category"] == "Beast":
                Move += ["Empower"]
                if Attack_Chance <= 0.8 and Defense_Chance <= 0.8:
                    Attack_Chance += 0.2
                    Defense_Chance += 0.2
                else:
                    Attack_Chance = 1
                    Defense_Chance = 0
                    
            if Enemy2["Category"] == "Abberation":
                m = random.randint(1,3)
                if m == 1:
                    if Attack_Chance <= 0.8 and Defense_Chance <= 0.8:
                        Attack_Chance += 0.2
                        Defense_Chance += 0.2
                    else:
                        Attack_Chance = 1
                        Defense_Chance = 0
                if m == 2:
                    if Attack_Chance >= 0.2:
                        Attack_Chance -= 0.2
                    else:
                        Attack_Chance = 0
                if m == 3:
                    if Attack_Chance >= 0.2 and Defense_Chance >= 0.2:
                        Attack_Chance -= 0.2
                        Defense_Chance -= 0.2
                    else:
                        Attack_Chance = 0
                        Defense_Chance = 0
            if Enemy2["Category"] == "Construct":
                if Attack_Chance >= 0.1:
                    Attack_Chance -= 0.1
                else:
                    Attack_Chance = 0
            if Enemy2["Category"] == "Elemental":
                Enemy2["Magic Density"] *= 1.01
                Enemy2["Magic Density"] = round(Enemy2["Magic Density"])
            if Enemy2["Behaviour"] == "Aggressive":
                if Attack_Chance <= 0.8 and Defense_Chance <= 0.8:
                    Attack_Chance += 0.2
                    Defense_Chance += 0.2
                else:
                    Attack_Chance = 1
                    Defense_Chance = 0
            if Enemy2["Behaviour"] == "Defensive":
                if Attack_Chance >= 0.1:
                    Attack_Chance -= 0.1
                else:
                    Attack_Chance = 0
            if Enemy2["Behaviour"] == "Evasive":
                if Attack_Chance >= 0.1 and Defense_Chance >= 0.1:
                    Attack_Chance -= 0.1
                    Defense_Chance -= 0.1
                else:
                    Attack_Chance = 0
                    Defense_Chance = 0
                
            Move_Selected = random.choice(Move)

                    
            ratio = random.random()
            if ratio <= Attack_Chance:
                    if Enemy2["Mana"] > 0:
                        if Move_Selected in ["Mana Blast"] and Turn_Time >= 0.5:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Arcane.Mana_Blast(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                        if Move_Selected in ["Tremor"] and Turn_Time >= 1:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Elemental.Ground.Tremor(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)            
                            break
                        elif Move_Selected in ["Fireball"] and Turn_Time >= 0.5:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Elemental.Fire.Fireball(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Ice Shard"] and Turn_Time >= 0.5:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Elemental.Ice.Ice_Shard(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Shock"] and Turn_Time >= 0.5:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Elemental.Lightning.Shock(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Life Drain"] and Turn_Time >= 0.5:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Elemental.Dark.Life_Drain(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Summon"] and Turn_Time >= 1:
                                            Result = EM.Spell_Moves.Arcane.Summon(target,typewriter,Text_Speed,fade,Enemy,Turn_Time)
                                            target = Result["Returning"][0]
                                            if Enemy2 == None:
                                                Enemy2 = Result["Returning"][1]
                                                b = 2
                                            elif Enemy3 == None:
                                                Enemy3 = Result["Returning"][1]
                                                b = 3
                                            target = Result["Returning"][2]
                                            break
                        elif Move_Selected in ["Empower"] and Turn_Time >= 0.5:
                            target,Turn_Time = EM.Spell_Moves.Arcane.Empower(target,typewriter,Text_Speed,fade,Turn_Time)
                            break
                        elif Move_Selected in ["Devour Essence"] and Turn_Time >= 0.25:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Elemental.Dark.Devour_Essence(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Corrupting Touch"] and Turn_Time >= 0.5:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Elemental.Poison.Corrupting_Touch(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Purify"] and Turn_Time >= 0.5:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Elemental.Light.Purify(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Grappling Vines"] and Turn_Time >= 0.5:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Nature.Grappling_Vines(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["River Fist"] and Turn_Time >= 0.5:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Elemental.Water.River_Fist(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Mud Shot"] and Turn_Time >= 0.5:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Elemental.Earth.Mud_Shot(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Stone Slipstream"] and Turn_Time >= 0.5:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Elemental.Wind.Stone_Slipstream(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Dominate"] and Turn_Time >= 0.5:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Mind.Dominate(Player_copy,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Heal"] and Turn_Time >= 0.5:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Support.Heal(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Toxin Spray"] and Turn_Time >= 0.5:
                            Player_copy,Enemy2,Turn_Time = EM.Spell_Moves.Elemental.Poison.Toxin_Spray(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                            break
                    if Move_Selected in ["Straight Punch"] and Turn_Time >= 0.5:
                        Player_copy,Enemy2,Turn_Time = EM.Melee_Moves.Arms.Straight_Punch(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Impulsive Swing"] and Turn_Time >= 1:
                        Player_copy,Enemy2,Turn_Time,Player_Skip = EM.Melee_Moves.Arms.Impulsive_Swing(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Front Kick"] and Turn_Time >= 0.5:
                        Player_copy,Enemy2,Turn_Time = EM.Melee_Moves.Legs.Front_Kick(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Headbutt"] and Turn_Time >= 1:
                        Player_copy,Enemy2,Turn_Time,Player_Skip = EM.Melee_Moves.Head.Headbutt(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Bite"] and Turn_Time >= 0.5:
                        Player_copy,Enemy2,Turn_Time = EM.Melee_Moves.Arms.Straight_Punch(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Slash"] and Turn_Time >= 0.5:
                        Player_copy,Enemy2,Turn_Time = EM.Melee_Moves.Arms.Slash(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Quick Stab"] and Turn_Time >= 0.5:
                        Player_copy,Enemy2,Turn_Time = EM.Melee_Moves.Arms.Quick_Stab(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Tackle"] and Turn_Time >= 0.5:
                        Player_copy,Enemy2,Turn_Time = EM.Melee_Moves.Arms.Tackle(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Spinning Back Kick"] and Turn_Time >= 1:
                        Player_copy,Enemy2,Turn_Time,Player_Skip = EM.Melee_Moves.Legs.Spinning_Back_Kick(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Axe Kick"] and Turn_Time >= 1:
                        Player_copy,Enemy2,Turn_Time,Player_Skip = EM.Melee_Moves.Legs.Axe_Kick(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Blood Offering"]:
                        target = EM.Methods.Blood_Offering(target,typewriter,Text_Speed,fade)
                        break
                    elif Move_Selected in ["Blood Frenzy"]:
                        target = EM.Methods.Blood_Frenzy(target,typewriter,Text_Speed,fade)
                        break                    
                    elif Move_Selected in ["Aimed Shot"] and Turn_Time >= 0.5:
                        Player_copy,Enemy2,Turn_Time = EM.Melee_Moves.Arms.Aimed_Shot(Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Groundbreaker"] and Turn_Time >= 1:
                        Player_copy,Enemy2,Turn_Time,Player_Skip = EM.Melee_Moves.Legs.Groundbreaker(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Enemy2=Enemy2,Turn_Time=Turn_Time,target=target)
                        break
                    else:
                        Turn_Time -= Turn_Time
                        break
            elif ratio > Attack_Chance and ratio <= Defense_Chance:
                Turn_Time -= Turn_Time
                if Enemy2["Mana"] > 10:
                    Heal = (1+ (Enemy2["Max Health"]* 0.05))
                    Heal = round(Heal)
                    Enemy2["Mana"] -= (Enemy2["Mana"] * 0.1)
                    Enemy2["Mana"] = round(Enemy2["Mana"])
                    Enemy2["Health"] += Heal
                    print(f"\n",Enemy2["Type"]," casts a heal spell\n")
                    print(f"\n+ {Heal} health\n")
                else:
                    print(f"\n",Enemy2["Type"]," does not have enough mana to cast a heal spell\n")
                    print(f"\n",Enemy2["Type"]," braces to withstand your next attack\n")
                    if Enemy2["Attribute"] == "Bridge":
                        Enemy2["Defense"] += 20
                    else:
                        Enemy2["Defense"] += 10
                    Defense2_Stopper = True
                break

                    
            elif ratio > Defense_Chance:
                Turn_Time -= Turn_Time
                Enemy2["Evasion"] += (Enemy2["Evasion"] * 0.1)
                Enemy2["Evasion"] = round(Enemy2["Evasion"])
                print(f"\n",Enemy2["Type"]," moves away growing wary\n")
                print("+ 10 Evasion")
                Evasion2_Stopper = True
                break





        return  Enemy1,Enemy2,Enemy3,Player_copy,Evasion2_Stopper,Defense2_Stopper,Turn_Time,Player_Skip,Move,b
    
    def Enemy3_Battle(Enemy,Enemy3,b,Player,Player_copy,Evasion3_Stopper,Defense3_Stopper,name,Game,Turn_Time,Player_Skip,typewriters,Text_Speed,fade,**kwargs):

        global typewriter,tw
        typewriter = typewriters
        tw = TW(delay=Text_Speed, jitter=True)
        Enemy2 = kwargs.get("Enemy2",None)
        Enemy1 = kwargs.get("Enemy1",None)

        Move = []
        Attack_Chance = 0
        Defense_Chance = 0
        Spell_Caster = False
        target = Enemy3

        while True:
            
            if Enemy3["Mana"] > 0:
                Spell_Caster = random.choice([False,True])
            

            if "Cultist" in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Life Drain","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Quick Stab","Blood Offering"]
            elif "Berserker" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Ice Shard","Empower"]                       
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Bite","Slash","Quick Stab","Blood Frenzy"]
            elif "Rat" in Enemy3["Type"]:
                Attack_Chance = 0.4
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Golem" in Enemy3["Type"]:
                Attack_Chance = 0.4
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Tremor"]                      
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Tackle","Groundbreaker"]
            elif "Skeleton" in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain"]               
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Warrior" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard"] 
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Slash","Quick Stab","Axe Kick","Front Kick"]
            elif "Apprentice" in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Life Drain"]                        
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Wolf" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Slash","Tackle"]
            elif "Bandit" in Enemy3["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Fireball","Empower"]                      
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Slash","Quick Stab"]
            elif "Kobold" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Bite","Front Kick"]
            elif "Goblin" in Enemy3["Type"]and "Fighter" not in Enemy3["Type"] and "Archer" not in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Empower"]    
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Ghost" in Enemy3["Type"]:
                Spell_Caster = True
                Attack_Chance = 0.5
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Life Drain","Devour Essence"]
            elif "Imp" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Life Drain","Mana Blast"]                 
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Gladiator" in Enemy3["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Empower"] 
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Spinning Back Kick","Headbutt","Slash","Quick Stab"]
            elif "Executioner" in Enemy3["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Slash","Front Kick"]
            elif "Scavenger" in Enemy3["Type"]:
                Attack_Chance = 0.3
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Quick Stab","Front Kick"]
            elif "Homunculus" in Enemy3["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Life Drain","Devour Essence"]                    
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick"]
            elif "Archer" in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Aimed Shot"]
            elif "Spearman" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball"]                     
                elif Spell_Caster == False:
                    Move += ["Front Kick","Slash","Quick Stab"]
            elif "Spirit" in Enemy3["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Life Drain"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing"]
            elif "Summoner" in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower","Summon"]      
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Front Kick"]
            elif "Demon" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Fireball","Devour Essence","Life Drain"]                        
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Bite","Front Kick"]
            elif "Hound" in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Fighter" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Empower"]
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick","Spinning Back Kick"]
            elif "Rogue" in Enemy3["Type"] and ("Archer" or "Fighter")not in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]                     
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick","Slash","Quick Stab"]
            elif "Knight" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]                      
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Duelist" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]           
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Beast" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Slash","Tackle"]
            elif "Mage" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Ice Shard","Shock","Fireball","Life Drain","Purify","Grappling Vines","River Fist","Mud Shot","Stone Slipstream","Dominate","Heal"]                
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick"]
            elif "Slime" in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch"]                    
                elif Spell_Caster == False:
                    Move += ["Headbutt","Tackle"]
            elif "Trainee" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]                      
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Axe Kick","Spinning Back Kick","Slash","Quick Stab","Front Kick"]
            elif "Dog" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]                    
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Artificer" in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Life Drain"]                     
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Axe Kick","Front Kick"]
            elif "Spider" in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]                
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Snake" in Enemy3["Type"] or "Serpent" in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.55
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Crawler" in Enemy3["Type"]:
                Attack_Chance = 0.4
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite"]
            elif "Elemental" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast"] 
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Front Kick"]
            elif "Horror" in Enemy3["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Corrupting Touch","Devour Essence"]     
                elif Spell_Caster == False:
                    Move += ["Straight Punch","Impulsive Swing","Bite","Front Kick"]
            elif "Crow" in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.55
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Walker" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Front Kick","Straight Punch"]
            elif "Wraith" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Corrupting Touch","Devour Essence"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch"]
            elif "Warrior" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Servant" in Enemy3["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Bat" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]       
                elif Spell_Caster == False:
                    Move += ["Headbutt","Bite","Tackle"]
            elif "Stalker" in Enemy3["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch","Life Drain","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Front Kick","Straight Punch"]
            elif "Sprite" in Enemy3["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast"]                       
                elif Spell_Caster == False:
                    Move += ["Headbutt","Front Kick"]
            elif "Lord" in Enemy3["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Empower"]                       
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Assassin" in Enemy3["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Quick Stab","Front Kick"]
            elif "Spawn" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Corrupting Touch"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Slash","Front Kick"]
            elif "Acolyte" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Devour Essence"]                            
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Blacksmith" in Enemy3["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Empower"]          
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Soldier" in Enemy3["Type"]:
                Attack_Chance = 0.9
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Experiment" in Enemy3["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Front Kick","Tackle"]
            elif "Ogre" in Enemy3["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Bite","Front Kick"]
            elif "Potion" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Toxin Spray"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Tackle"]
            elif "Ooze" in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Toxin Spray"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Tackle"]
            elif "Warden" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Shock","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Guard" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Raider" in Enemy3["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.85
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Robber" in Enemy3["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.7
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Front Kick"]
            elif "Troll" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]                        
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Front Kick"]
            elif "Thief" in Enemy3["Type"]:
                Attack_Chance = 0.4
                Defense_Chance = 0.6
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]    
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Quick Stab","Front Kick"]
            elif "Guardian" in Enemy3["Type"]:
                Attack_Chance = 0.5
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Front Kick"]
            elif "Lich" in Enemy3["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Corrupting Touch","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Champion" in Enemy3["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.9
                if Spell_Caster == True:
                    Move += ["Mana Blast","Fireball","Ice Shard","Shock","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Straight Punch","Slash","Quick Stab","Front Kick"]
            elif "Automaton" in Enemy3["Type"]:
                Attack_Chance = 0.6
                Defense_Chance = 0.8
                if Spell_Caster == True:
                    Move += ["Mana Blast","Empower"]
                elif Spell_Caster == False:
                    Move += ["Headbutt","Impulsive Swing","Straight Punch","Front Kick"]
            elif "Zombie" in Enemy3["Type"]:
                Attack_Chance = 0.8
                Defense_Chance = 0.95
                if Spell_Caster == True:
                    Move+= ["Empower"]
                elif Spell_Caster == False:
                    Move += ["Impulsive Swing","Tackle","Bite","Headbutt"]
            elif "Phantom" in Enemy3["Type"]:
                Attack_Chance = 0.7
                Defense_Chance = 0.75
                if Spell_Caster == True:
                    Move += ["Mana Blast","Life Drain","Devour Essence","Empower"]
                elif Spell_Caster == False:
                    Move += ["Tackle"]




            if "Venom" in Enemy3["Type"] or "Swamp" in Enemy3["Type"] or "Bog" in Enemy3["Type"] or "Acid" in Enemy3["Type"] or "Toxic" in Enemy3["Type"] or "Venom" in Enemy3["Type"]:
                Enemy3["Attribute"] = "Poison"
                Move += ["Toxic Spray"]
            if "Rot" in Enemy3["Type"] or "Plague" in Enemy3["Type"] or "Disease" in Enemy3["Type"] or "Ruin" in Enemy3["Type"] or "Bone" in Enemy3["Type"]:
                Enemy3["Attribute"] = "Decay"
                Move += ["Corrupting Touch"]
            if "Ice" in Enemy3["Type"] or "Frost" in Enemy3["Type"] or "Frozen" in Enemy3["Type"] or "Snow" in Enemy3["Type"]:
                Enemy3["Attribute"] = "Ice"
                Move += ["Ice Shard"]
            if "Lightning" in Enemy3["Type"] or "Storm" in Enemy3["Type"] or "Tempest" in Enemy3["Type"] or "Thunder" in Enemy3["Type"] or "Charged" in Enemy3["Type"]:
                Enemy3["Attribute"] = "Lightning"
                Move += ["Shock"]
            if "Shadow" in Enemy3["Type"] or "Void" in Enemy3["Type"] or "Dark" in Enemy3["Type"] or "Night" in Enemy3["Type"] or "Phantom" in Enemy3["Type"] or "Lich" in Enemy3["Type"] or "Abyss" in Enemy3["Type"] or "Nightmare" in Enemy3["Type"] or "Demon Lord" in Enemy3["Type"] or "Cursed" in Enemy3["Type"] or "Eclipsed" in Enemy3["Type"]:
                Enemy3["Attribute"] = "Dark"
                Move += ["Corrupting Touch","Life Drain"]
            if "Alchemical" in Enemy3["Type"] or "Mutant" in Enemy3["Type"] or "Experiment" in Enemy3["Type"] or "Potion" in Enemy3["Type"] or "Mutation" in Enemy3["Type"] or "Living" in Enemy3["Type"] or "Mad Alchemist" in Enemy3["Type"] or "Tiny" in Enemy3["Type"] or "Chemical" in Enemy3["Type"]:
                Enemy3["Attribute"] = "Chemical"
                Move += ["Toxin Spray"]
            if "Fire" in Enemy3["Type"] or "Flame" in Enemy3["Type"] or "Burning" in Enemy3["Type"] or "Molten" in Enemy3["Type"] or "Inferno" in Enemy3["Type"] or  "Demon" in Enemy3["Type"] or "Ash" in Enemy3["Type"]:
                Enemy3["Attribute"] = "Fire"
                Move += ["Fireball"]
            if "Shield" in Enemy3["Type"] or "Stone" in Enemy3["Type"] or "Heavy" in Enemy3["Type"] or "Rust" in Enemy3["Type"] or "Steel" in Enemy3["Type"]:
                Enemy3["Defense"] += round(Enemy3["Defense"] * 0.01)
                Move += ["Groundbreaker"]
            if "Ritual" in Enemy3["Type"] or "Ancient" in Enemy3["Type"] or "Tomb" in Enemy3["Type"]:
                Enemy3["Attribute"] = "Cursed"
                Move += ["Devour Essence"]
            if "Bridge" in Enemy3["Type"]:
                Enemy3["Attribute"] = "Bridge"
            if "Armory" in Enemy3["Type"]:
                Enemy3["Attribute"] = "Armory"
                armory_grab = random.choice(["Helmet","Shoulderwear","Armwear","Chestplate","Legwear","Footwear","Weapon","Offhand"])
                print (Enemy3["Type"]," absorbs a ",armory_grab," from their interdimensional armory")
                if armory_grab == "Helmet":
                    Enemy3["Defense"] *= 1.03
                    Enemy3["Defense"] = round(Enemy3["Defense"])
                if armory_grab == "Shoulderwear":
                    Enemy3["Defense"] *= 1.04
                    Enemy3["Defense"] = round(Enemy3["Defense"])
                if armory_grab == "Armwear":
                    Enemy3["Attack"] *= 1.03
                    Enemy3["Attack"] = round(Enemy3["Attack"])
                if armory_grab == "Chestplate":
                    Enemy3["Defense"] *= 1.1
                    Enemy3["Defense"] = round(Enemy3["Defense"])
                if armory_grab == "Legwear":
                    Enemy3["Defense"] *= 1.05
                    Enemy3["Defense"] = round(Enemy3["Defense"])
                if armory_grab == "Footwear":
                    Enemy3["Defense"] *= 1.08
                    Enemy3["Defense"] = round(Enemy3["Defense"])
                if armory_grab == "Weapon":
                    Enemy3["Attack"] *= 1.08
                    Enemy3["Attack"] = round(Enemy3["Attack"])
                if armory_grab == "Offhand":
                    Enemy3["Defense"] *= 1.07
                    Enemy3["Defense"] = round(Enemy3["Defense"])
                                                                                                                
            if "Arena" in Enemy3["Type"] or "Pit" in Enemy3["Type"]:
                Enemy3["Attribute"] = "Crowd"
                Move += ["Empower"]
            if "Rogue" in Enemy3["Type"] or "Wind" in Enemy3["Type"] or "Dust" in Enemy3["Type"]:
                Enemy3["Attribute"] = "Agile"
                Enemy3["Speed"] += round(Enemy3["Speed"] * 0.01)
                Move += ["Stone Slipstream"]
            if "War" in Enemy3["Type"]:
                Enemy3["Attribute"] = "Aggressive"
                Enemy3["Attack"] += round(Enemy3["Attack"] * 0.05)
                Move += ["Empower"]

            if Enemy3["Category"] == "Undead":
                Move += ["Corrupting Touch"]
                if Attack_Chance <= 0.9 and Defense_Chance <= 0.9:
                    Attack_Chance += 0.1
                    Defense_Chance += 0.1
                else:
                    Attack_Chance = 1
                    Defense_Chance = 0

            if Enemy3["Category"] == "Humanoid":
                Move += ["Mana Blast"]
                if Attack_Chance >= 0.1:
                    Attack_Chance -= 0.1
                else:
                    Attack_Chance = 0
                    
            if Enemy3["Category"] == "Demon":
                Move += ["Fireball"]
                if Attack_Chance <= 0.8 and Defense_Chance <= 0.8:
                    Attack_Chance += 0.2
                    Defense_Chance += 0.2
                else:
                    Attack_Chance = 1
                    Defense_Chance = 0
            if Enemy3["Category"] == "Beast":
                Move += ["Empower"]
                if Attack_Chance <= 0.8 and Defense_Chance <= 0.8:
                    Attack_Chance += 0.2
                    Defense_Chance += 0.2
                else:
                    Attack_Chance = 1
                    Defense_Chance = 0
                    
            if Enemy3["Category"] == "Abberation":
                m = random.randint(1,3)
                if m == 1:
                    if Attack_Chance <= 0.8 and Defense_Chance <= 0.8:
                        Attack_Chance += 0.2
                        Defense_Chance += 0.2
                    else:
                        Attack_Chance = 1
                        Defense_Chance = 0
                if m == 2:
                    if Attack_Chance >= 0.2:
                        Attack_Chance -= 0.2
                    else:
                        Attack_Chance = 0
                if m == 3:
                    if Attack_Chance >= 0.2 and Defense_Chance >= 0.2:
                        Attack_Chance -= 0.2
                        Defense_Chance -= 0.2
                    else:
                        Attack_Chance = 0
                        Defense_Chance = 0
            if Enemy3["Category"] == "Construct":
                if Attack_Chance >= 0.1:
                    Attack_Chance -= 0.1
                else:
                    Attack_Chance = 0
            if Enemy3["Category"] == "Elemental":
                Enemy3["Magic Density"] *= 1.01
                Enemy3["Magic Density"] = round(Enemy3["Magic Density"])
            if Enemy3["Behaviour"] == "Aggressive":
                if Attack_Chance <= 0.8 and Defense_Chance <= 0.8:
                    Attack_Chance += 0.2
                    Defense_Chance += 0.2
                else:
                    Attack_Chance = 1
                    Defense_Chance = 0
            if Enemy3["Behaviour"] == "Defensive":
                if Attack_Chance >= 0.1:
                    Attack_Chance -= 0.1
                else:
                    Attack_Chance = 0
            if Enemy3["Behaviour"] == "Evasive":
                if Attack_Chance >= 0.1 and Defense_Chance >= 0.1:
                    Attack_Chance -= 0.1
                    Defense_Chance -= 0.1
                else:
                    Attack_Chance = 0
                    Defense_Chance = 0

            Move_Selected = random.choice(Move)

                    
            ratio = random.random()
            if ratio <= Attack_Chance:
                    if Enemy3["Mana"] > 0:
                        if Move_Selected in ["Mana Blast"] and Turn_Time >= 0.5:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Arcane.Mana_Blast(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                        if Move_Selected in ["Tremor"] and Turn_Time >= 1:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Elemental.Ground.Tremor(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)            
                            break
                        elif Move_Selected in ["Fireball"] and Turn_Time >= 0.5:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Elemental.Fire.Fireball(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Ice Shard"] and Turn_Time >= 0.5:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Elemental.Ice.Ice_Shard(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Shock"] and Turn_Time >= 0.5:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Elemental.Lightning.Shock(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Life Drain"] and Turn_Time >= 0.5:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Elemental.Dark.Life_Drain(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Summon"] and Turn_Time >= 1:
                                            Result = EM.Spell_Moves.Arcane.Summon(target,typewriter,Text_Speed,fade,Enemy,Turn_Time)
                                            target = Result["Returning"][0]
                                            if Enemy2 == None:
                                                Enemy2 = Result["Returning"][1]
                                                b = 2
                                            elif Enemy3 == None:
                                                Enemy3 = Result["Returning"][1]
                                                b = 3
                                            target = Result["Returning"][2]
                                            break
                        elif Move_Selected in ["Empower"] and Turn_Time >= 0.5:
                            target,Turn_Time = EM.Spell_Moves.Arcane.Empower(target,typewriter,Text_Speed,fade,Turn_Time)
                            break
                        elif Move_Selected in ["Devour Essence"] and Turn_Time >= 0.25:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Elemental.Dark.Devour_Essence(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Corrupting Touch"] and Turn_Time >= 0.5:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Elemental.Poison.Corrupting_Touch(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Purify"] and Turn_Time >= 0.5:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Elemental.Light.Purify(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Grappling Vines"] and Turn_Time >= 0.5:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Nature.Grappling_Vines(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["River Fist"] and Turn_Time >= 0.5:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Elemental.Water.River_Fist(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Mud Shot"] and Turn_Time >= 0.5:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Elemental.Earth.Mud_Shot(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Stone Slipstream"] and Turn_Time >= 0.5:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Elemental.Wind.Stone_Slipstream(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Dominate"] and Turn_Time >= 0.5:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Mind.Dominate(Player_copy,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Heal"] and Turn_Time >= 0.5:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Support.Heal(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                        elif Move_Selected in ["Toxin Spray"] and Turn_Time >= 0.5:
                            Player_copy,Enemy3,Turn_Time = EM.Spell_Moves.Elemental.Poison.Toxin_Spray(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                            break
                    if Move_Selected in ["Straight Punch"] and Turn_Time >= 0.5:
                        Player_copy,Enemy3,Turn_Time = EM.Melee_Moves.Arms.Straight_Punch(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Impulsive Swing"] and Turn_Time >= 1:
                        Player_copy,Enemy3,Turn_Time,Player_Skip = EM.Melee_Moves.Arms.Impulsive_Swing(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Front Kick"] and Turn_Time >= 0.5:
                        Player_copy,Enemy3,Turn_Time = EM.Melee_Moves.Legs.Front_Kick(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Headbutt"] and Turn_Time >= 1:
                        Player_copy,Enemy3,Turn_Time,Player_Skip = EM.Melee_Moves.Head.Headbutt(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Bite"] and Turn_Time >= 0.5:
                        Player_copy,Enemy3,Turn_Time = EM.Melee_Moves.Head.Bite(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Slash"] and Turn_Time >= 0.5:
                        Player_copy,Enemy3,Turn_Time = EM.Melee_Moves.Arms.Slash(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Quick Stab"] and Turn_Time >= 0.5:
                        Player_copy,Enemy3,Turn_Time = EM.Melee_Moves.Arms.Quick_Stab(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Tackle"] and Turn_Time >= 0.5:
                        Player_copy,Enemy3,Turn_Time = EM.Melee_Moves.Arms.Tackle(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Spinning Back Kick"] and Turn_Time >= 1:
                        Player_copy,Enemy3,Turn_Time,Player_Skip = EM.Melee_Moves.Legs.Spinning_Back_Kick(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Axe Kick"] and Turn_Time >= 1:
                        Player_copy,Enemy3,Turn_Time,Player_Skip = EM.Melee_Moves.Legs.Axe_Kick(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Blood Offering"]:
                        target = EM.Methods.Blood_Offering(target,typewriter,Text_Speed,fade)
                        break
                    elif Move_Selected in ["Blood Frenzy"]:
                        target = EM.Methods.Blood_Frenzy(target,typewriter,Text_Speed,fade)
                        break                    
                    elif Move_Selected in ["Aimed Shot"] and Turn_Time >= 0.5:
                        Player_copy,Enemy3,Turn_Time = EM.Melee_Moves.Arms.Aimed_Shot(Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                        break
                    elif Move_Selected in ["Groundbreaker"] and Turn_Time >= 1:
                        Player_copy,Enemy3,Turn_Time,Player_Skip = EM.Melee_Moves.Legs.Groundbreaker(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Enemy3=Enemy3,Turn_Time=Turn_Time,target=target)
                        break
                    else:
                        Turn_Time -= Turn_Time
                        break
            elif ratio > Attack_Chance and ratio <= Defense_Chance:
                Turn_Time -= Turn_Time
                if Enemy3["Mana"] > 10:
                    Heal = (1+ (Enemy3["Max Health"]* 0.05))
                    Heal = round(Heal)
                    Enemy3["Mana"] -= (Enemy3["Mana"] * 0.1)
                    Enemy3["Mana"] = round(Enemy3["Mana"])
                    Enemy3["Health"] += Heal
                    print(f"\n",Enemy3["Type"]," casts a heal spell\n")
                    print(f"\n+ {Heal} health\n")
                else:
                    print(f"\n",Enemy3["Type"]," does not have enough mana to cast a heal spell\n")
                    print(f"\n",Enemy3["Type"]," braces to withstand your next attack\n")
                    if Enemy3["Attribute"] == "Bridge":
                        Enemy3["Defense"] += 20
                    else:
                        Enemy3["Defense"] += 10
                    Defense3_Stopper = True
                break

                    
            elif ratio > Defense_Chance:
                Turn_Time -= Turn_Time
                Enemy3["Evasion"] += (Enemy3["Evasion"] * 0.1)
                Enemy3["Evasion"] = round(Enemy3["Evasion"])
                print(f"\n",Enemy3["Type"]," moves away growing wary\n")
                print("+ 10 Evasion")
                Evasion3_Stopper = True
                break





        return  Enemy1,Enemy2,Enemy3,Player_copy,Evasion3_Stopper,Defense3_Stopper,Turn_Time,Player_Skip,Move,b
    def Boss_Battle(Enemy,Boss,Player,Player_copy,name,Game,Turn_Time,Player_Skip,typewriters,Text_Speed,fade):
        global typewriter,tw
        typewriter = typewriters
        tw = TW(delay=Text_Speed, jitter=True)
        Spell_Caster = False
        target = Boss
        Move = ""

        while True:
            
            if Boss["Mana"] > 0:
                Spell_Caster = random.choice([False,True])
            

            if "Drake" in Boss["Type"]:
                if Spell_Caster == True:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Molten Volley": 25,
                            "Flame Breath": 15,
                            "Flame Wall": 10,
                            "Regenerate":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Molten Volley": 25,
                            "Incinerate": 15,
                            "Flame Breath": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Fireball": 25,
                            "Flame Breath": 15,
                            "Flame Wall": 10  
                        }
                        Move = gamalgo.ratio(Move_Chance)
                elif Spell_Caster == False:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Crunch": 25,
                            "Tail Sweep": 15,
                            "Hardened Scales": 10,
                            "Aerial Impact":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Aerial Impact": 25,
                            "Crunch": 15,
                            "Tail Slam": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Hardened Scales": 25,
                            "Wing Guard": 15,
                            "Crunch": 10,
                            "Tail Sweep": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)

            if "Lesser Demon Eligos" in Boss["Type"]:
                if Spell_Caster == True:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Molten Volley": 25,
                            "Flame Breath": 15,
                            "Flame Wall": 10,
                            "Regenerate":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Molten Volley": 25,
                            "Incinerate": 15,
                            "Flame Breath": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Fireball": 25,
                            "Hellfire": 15,
                            "Fire Hex": 10,
                            "Regenerate": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                elif Spell_Caster == False:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Crunch": 25,
                            "Tail Slam": 15,
                            "Soul Rend":10,
                            "Demonic Claw":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Soul Rend": 25,
                            "Crunch": 15,
                            "Tail Slam": 10,
                            "Severance":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Demonic Claw": 25,
                            "Wing Guard": 15,
                            "Crunch": 10,
                            "Tail Slam": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)
            if "Ogre" in Boss["Type"]:
                if Boss["Phase"] == "Enraged":
                    Move_Chance = {
                        "Crude Swing": 25,
                        "Stomp": 15,
                        "Hardened Skin": 10,
                        "Crashing Fist": 10
                    }
                    Move = gamalgo.ratio(Move_Chance)
                elif Boss["Phase"] == "Berserk":
                    Move_Chance = {
                        "Crashing Fist": 25,
                        "Pound": 15,
                        "Thrash": 10,
                        "Consumption":10
                    }
                    Move = gamalgo.ratio(Move_Chance)
                else:
                    Move_Chance = {
                        "Hardened Skin": 25,
                        "Crude Swing": 15,
                        "Stomp": 10
                    }
                    Move = gamalgo.ratio(Move_Chance)

            if "Basilisk" in Boss["Type"]:
                if Spell_Caster == True:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Toxin Spray": 25,
                            "Noxious Breath": 15,
                            "Petrification": 10,
                            "Regenerate":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Noxious Breath": 25,
                            "Petrification": 15,
                            "Consumption": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Toxin Spray": 25,
                            "Noxious Breath": 15
                        }
                        Move = gamalgo.ratio(Move_Chance)
                elif Spell_Caster == False:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Crunch": 25,
                            "Tail Slam": 15,
                            "Hardened Scales": 10,
                            "Poisonous Fangs": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Crunch": 15,
                            "Tail Slam": 10,
                            "Poisonous Fangs": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Hardened Scales": 25,
                            "Crunch": 10,
                            "Tail Sweep": 10,
                        }
                        Move = gamalgo.ratio(Move_Chance)
            if "Pharoah" in Boss["Type"]:
                if Spell_Caster == True:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Pharoahs Curse":25,
                            "Pharoahs Will": 15,
                            "Scarab Swarm":10,
                            "Royal Regenerate":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Wrath Of Ra": 25,
                            "Judgement Of Anubis": 15,
                            "Divine Ascension":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Pharoahs Curse": 25,
                            "Scarab Swarm":10,
                            "Royal Regenerate":10
                        }
                        Move = gamalgo.ratio(Move_Chance)

            if "Yeti" in Boss["Type"]:
                if Spell_Caster == True:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Ice Shard": 25,
                            "Frost Breath": 15,
                            "Regenerate":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Frost Breath": 25,
                            "Frost Nova": 15,
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Ice Shard": 25,
                            "Regenerate": 15,
                            "Hailstorm":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                elif Spell_Caster == False:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Glacial Gnash": 25,
                            "Crashing Fist": 15,
                            "Hardened Skin": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Glacial Gnash": 15,
                            "Collosal Impact": 10,
                            "Consumption": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Hardened Skin": 25,
                            "Crunch": 10,
                            "Crashing Fist": 10,
                        }
                        Move = gamalgo.ratio(Move_Chance)
            if "Wizard" in Boss["Type"]:
                if Spell_Caster == True:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Gravity Crush":25,
                            "Mana Conversion": 15,
                            "Arcane Spear":10,
                            "Elemental Barrage":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Eternal Convergence": 25,
                            "Dimensional Rift": 15,
                            "Grand Cataclysm":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Ice Lance": 25,
                            "Spell Disruption":15,
                            "Mana Conversion":10,
                            "Arcane Spear":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
            if "The Wailing Mass" in Boss["Type"]:
                if Spell_Caster == True:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Unstable Mutation": 25,
                            "Echoing Curse": 15,
                            "Wailing Blast": 10,
                            "Mass Regenerate":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Chorus Of Agony": 25,
                            "Wrath Of The Damned": 15,
                            "Consumption": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Wailing Blast": 25,
                            "Phantom Chorus": 15,
                            "Unstable Mutation":10,
                            "Mass Regenerate": 15
                        }
                        Move = gamalgo.ratio(Move_Chance)
                elif Spell_Caster == False:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Mass Slam": 25,
                            "Crushing Embrace": 15,
                            "Fleshquake": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Fleshquake": 15,
                            "Consumption": 10,
                            "Collosal Impact": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Mass Slam": 25,
                            "Grasping Limbs": 10,
                            "Bone Barrage": 10,
                        }
                        Move = gamalgo.ratio(Move_Chance)

            if "Gnoll" in Boss["Type"]:
                if Spell_Caster == True:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Earthshatter": 25,
                            "Celestial Howl": 15,
                            "Regenerate":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Wrath Of The Apex": 25,
                            "Unbound Fury": 15
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Primal Roar": 25,
                            "Regenerate": 15,
                            "Earthshatter": 10  
                        }
                        Move = gamalgo.ratio(Move_Chance)
                elif Spell_Caster == False:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Mountain Breaker": 25,
                            "Savage Mauling": 15,
                            "Hardened Hide": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Savage Mauling": 25,
                            "Mountain Breaker": 15,
                            "Apex Strike": 10,
                            "Consumption":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Hardened Hide": 25,
                            "Brutal Slam": 15,
                            "Crunch": 10,
                            "Rending Claws": 10
                        }
                        Move = gamalgo.ratio(Move_Chance)

            if "Troll" in Boss["Type"]:
                if Boss["Phase"] == "Enraged":
                    Move_Chance = {
                        "Crude Swing": 25,
                        "Boulder Toss": 15,
                        "Hardened Skin": 10,
                        "Wild Claw Slashes": 10
                    }
                    Move = gamalgo.ratio(Move_Chance)
                elif Boss["Phase"] == "Berserk":
                    Move_Chance = {
                        "Boulder Toss": 25,
                        "Bone Snapper": 15,
                        "Whirlwind Thrash": 10,
                        "Consumption":10
                    }
                    Move = gamalgo.ratio(Move_Chance)
                else:
                    Move_Chance = {
                        "Hardened Skin": 25,
                        "Crude Swing": 15,
                        "Wild Claw Slashes": 10
                    }
                    Move = gamalgo.ratio(Move_Chance)

            if "Wendigo" in Boss["Type"]:
                if Spell_Caster == True:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Frozen Wasteland": 15,
                            "Regenerate":10,
                            "Despairing Gaze":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Ethereal Rupture": 15,
                            "Heart Of The Eternal Winter":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Frozen Wasteland": 25,
                            "Regenerate": 15,
                            "Frostbound Curse": 10  
                        }
                        Move = gamalgo.ratio(Move_Chance)
                elif Spell_Caster == False:
                    if Boss["Phase"] == "Enraged":
                        Move_Chance = {
                            "Devouring Bite": 25,
                            "Feral Mauling": 15,
                            "Rending Claws": 10,
                            "Soul Rend": 15
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    elif Boss["Phase"] == "Berserk":
                        Move_Chance = {
                            "Feral Mauling": 25,
                            "Antlered Cataclysm": 15,
                            "Devouring Bite": 10,
                            "Consumption":10
                        }
                        Move = gamalgo.ratio(Move_Chance)
                    else:
                        Move_Chance = {
                            "Antler Gore": 15,
                            "Devouring Bite": 10,
                            "Rending Claws": 10,
                            "Soul Rend": 15
                        }
                        Move = gamalgo.ratio(Move_Chance)


            Move_Selected = Move
            if Boss["Mana"] > 0:
                if Move_Selected in ["Fireball"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Fire.Fireball(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Flame Breath"] and Turn_Time >= 1:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Fire.Flame_Breath(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Flame Wall"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Fire.Flame_Wall(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Molten Volley"] and Turn_Time >= 1:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Fire.Molten_Volley(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Regenerate"] and Turn_Time >= 0.5:
                    Boss,Turn_Time = EM.Spell_Moves.Support.Regenerate(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Mana Conversion"] and Turn_Time >= 0.5:
                    Boss,Turn_Time = EM.Spell_Moves.Support.Mana_Conversion(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Royal Regenerate"] and Turn_Time >= 0.5:
                    Boss,Turn_Time = EM.Spell_Moves.Support.Royal_Regenerate(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Mass Regenerate"] and Turn_Time >= 0.5:
                    Boss,Turn_Time = EM.Spell_Moves.Support.Mass_Regenerate(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Incinerate"] and Turn_Time >= 1.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Fire.Incinerate(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Hellfire"] and Turn_Time >= 1.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Fire.Hellfire(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Fire Hex"] and Turn_Time >= 1.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Fire.Fire_Hex(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Toxin Spray"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Poison.Toxin_Spray(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Noxious Breath"] and Turn_Time >= 1:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Poison.Noxious_Breath(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Grappling Vines"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Nature.Petrification(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Scarab Swarm"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Nature.Scarab_Swarm(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Hailstorm"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Ice.Hailstorm(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Frozen Wasteland"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Ice.Frozen_Wasteland(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Frostbound Curse"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Ice.Frostbound_Curse(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Heart Of The Eternal Winter"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Ice.Heart_Of_The_Eternal_Winter(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Pharoahs Curse"] and Turn_Time >= 1.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Dark.Pharoahs_Curse(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Ice Shard"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Ice.Ice_Shard(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Ice Lance"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Ice.Ice_Lance(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Frost Nova"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Ice.Frost_Nova(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Frost Breath"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Ice.Frost_Breath(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Spell Disruption"] and Turn_Time >= 0.5:
                    Player_copy,Turn_Time = EM.Spell_Moves.Arcane.Spell_Disruption(Player_copy,typewriter,Text_Speed,fade,Turn_Time)
                    break
                elif Move_Selected in ["Arcane Spear"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Arcane.Arcane_Spear(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Dimensional Rift"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Arcane.Dimensional_Rift(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Eternal Convergence"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Arcane.Eternal_Convergence(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Elemental Barrage"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Nature.Elemental_Barrage(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Grand Cataclysm"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Nature.Grand_Cataclysm(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Wrath Of The Apex"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Nature.Wrath_Of_The_Apex(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Gravity Crush"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Arcane.Gravity_Crush(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Ethereal Rupture"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Arcane.Ethereal_Rupture(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Unstable Mutation"] and Turn_Time >= 0.25:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Dark.Unstable_Mutation(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Despairing Gaze"] and Turn_Time >= 0.25:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Dark.Despairing_Gaze(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Wailing Blast"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Arcane.Wailing_Blast(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Primal Roar"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Arcane.Primal_Roar(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Unbound Fury"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Arcane.Unbound_Fury(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Celestial Howl"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Nature.Celestial_Howl(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Phantom Chorus"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Arcane.Phantom_Chorus(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Chorus Of Agony"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Arcane.Chrous_Of_Agony(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Wrath Of The Damned"] and Turn_Time >= 0.5:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Arcane.Wrath_Of_The_Damned(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                    break
                elif Move_Selected in ["Earthshatter"] and Turn_Time >= 1:
                    Player_copy,Boss,Turn_Time = EM.Spell_Moves.Elemental.Earth.Earthshatter(Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)            
                    break
            if Move_Selected in ["Tail Sweep"] and Turn_Time >= 0.5:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Legs.Tail_Sweep(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Tail Slam"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Legs.Tail_Slam(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Aerial Impact"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Body.Aerial_Impact(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Collosal Impact"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Body.Collosal_Impact(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Brutal Slam"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Body.Brutal_Slam(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Mass Slam"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Body.Mass_Slam(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Crushing Embrace"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Body.Crushing_Embrace(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Grasping Limbs"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Body.Grasping_Limbs(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Bone Barrage"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Body.Bone_Barrage(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Fleshquake"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Legs.Fleshquake(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Hardened Scales"] and Turn_Time >= 0.5:
                Boss,Turn_Time = EM.Melee_Moves.Body.Hardened_Scales(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Wing Guard"] and Turn_Time >= 0.5:
                Boss,Turn_Time = EM.Melee_Moves.Body.Wing_Guard(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Crunch"] and Turn_Time >= 0.5:
                Player_copy,Boss,Turn_Time = EM.Melee_Moves.Head.Crunch(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Glacial Gnash"] and Turn_Time >= 0.5:
                Player_copy,Boss,Turn_Time = EM.Melee_Moves.Head.Glacial_Gnash(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Antler Gore"] and Turn_Time >= 0.5:
                Player_copy,Boss,Turn_Time = EM.Melee_Moves.Head.Antler_Gore(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Antlered Cataclysm"] and Turn_Time >= 0.5:
                Player_copy,Boss,Turn_Time = EM.Melee_Moves.Head.Antlered_Cataclysm(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Devouring Bite"] and Turn_Time >= 0.5:
                Player_copy,Boss,Turn_Time = EM.Melee_Moves.Head.Devouring_Bite(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Poisonous Fangs"] and Turn_Time >= 0.5:
                Player_copy,Boss,Turn_Time = EM.Melee_Moves.Head.Poisonous_Fangs(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Crude Swing"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Arms.Crude_Swing(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Hardened Skin"] and Turn_Time >= 0.5:
                Boss,Turn_Time = EM.Melee_Moves.Body.Hardened_Skin(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Hardened Hide"] and Turn_Time >= 0.5:
                Boss,Turn_Time = EM.Melee_Moves.Body.Hardened_Hide(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Stomp"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Legs.Stomp(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Crashing Fist"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Arms.Crashing_Fist(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Mountain Breaker"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Arms.Mountain_Breaker(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Savage Mauling"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Arms.Savage_Mauling(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Apex Strike"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Arms.Apex_Strike(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Wild Claw Slashes"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Arms.Wild_Claw_Slashes(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Boulder Toss"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Arms.Boulder_Toss(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Bone Snapper"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Arms.Bone_Snapper(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Pound"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Legs.Pound(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Boss=Boss,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Thrash"] and Turn_Time >= 1:
                Player_copy,Boss,Turn_Time,Player_Skip = EM.Melee_Moves.Body.Thrash(Player_Skip,Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Consumption"] and Turn_Time >= 0.5:
                Player_copy,Boss,Turn_Time = EM.Melee_Moves.Head.Consumption(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Soul Rend"] and Turn_Time >= 0.5:
                Player_copy,Boss,Turn_Time = EM.Melee_Moves.Arms.Soul_Rend(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Demonic Claw"] and Turn_Time >= 0.5:
                Player_copy,Boss,Turn_Time = EM.Melee_Moves.Arms.Demonic_Claw(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Feral Mauling"] and Turn_Time >= 0.5:
                Player_copy,Boss,Turn_Time = EM.Melee_Moves.Arms.Feral_Mauling(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Rending Claws"] and Turn_Time >= 0.5:
                Player_copy,Boss,Turn_Time = EM.Melee_Moves.Arms.Rending_Claws(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            elif Move_Selected in ["Severance"] and Turn_Time >= 0.5:
                Player_copy,Boss,Turn_Time = EM.Melee_Moves.Arms.Severance(Player_copy,typewriter,Text_Speed,fade,Turn_Time=Turn_Time,target=target)
                break
            else:
                Turn_Time -= Turn_Time
                break
        return Boss,Player_copy,Turn_Time,Player_Skip
