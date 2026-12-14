import random
import time
import copy
import sys
import os
from datetime import datetime
from Enemy_Level_Up_abs import Level_Up_Enemy as L
class Bosses:
    def Tier_1(Player_copy,Bosses,place,Tower_Level_Choice):
        print(place)
        if Tower_Level_Choice == 1:
            Lower_Level = 1
            Upper_Level = 4
        if Tower_Level_Choice == 2:
            Lower_Level = 4
            Upper_Level = 8
        if Tower_Level_Choice == 3:
            Lower_Level = 8
            Upper_Level = 12
        if place == "Burning Armory":
            Boss = copy.deepcopy(Bosses["Tier 1"]["Drake"])
            Boss["Level"] = random.randint(Lower_Level,Upper_Level)
            Boss,Boss_Starting_Mana = L.Level_Up_Boss(Boss,Player_copy)
        if place == "Crumbling Bridge":
            Boss = copy.deepcopy(Bosses["Tier 1"]["Ogre"])
            Boss["Level"] = random.randint(Lower_Level,Upper_Level)
            Boss,Boss_Starting_Mana = L.Level_Up_Boss(Boss,Player_copy)
        if place == "Dark Ritual Room":
            Boss = copy.deepcopy(Bosses["Tier 1"]["Lesser Demon Eligos"])
            Boss["Level"] = random.randint(Lower_Level,Upper_Level)
            Boss,Boss_Starting_Mana = L.Level_Up_Boss(Boss,Player_copy)
        if place == "Poison Swamp Chamber":
            Boss = copy.deepcopy(Bosses["Tier 1"]["Basilisk"])
            Boss["Level"] = random.randint(Lower_Level,Upper_Level)
            Boss,Boss_Starting_Mana = L.Level_Up_Boss(Boss,Player_copy)
        if place == "Collapsing Ruins":
            Boss = copy.deepcopy(Bosses["Tier 1"]["Pharoah"])
            Boss["Level"] = random.randint(Lower_Level,Upper_Level)
            Boss,Boss_Starting_Mana = L.Level_Up_Boss(Boss,Player_copy)
        if place == "Frozen Cavern":
            Boss = copy.deepcopy(Bosses["Tier 1"]["Yeti"])
            Boss["Level"] = random.randint(Lower_Level,Upper_Level)
            Boss,Boss_Starting_Mana = L.Level_Up_Boss(Boss,Player_copy)
        if place == "Storm Tower Top":
            Boss = copy.deepcopy(Bosses["Tier 1"]["Wizard"])
            Boss["Level"] = random.randint(Lower_Level,Upper_Level)
            Boss,Boss_Starting_Mana = L.Level_Up_Boss(Boss,Player_copy)
        if place == "Alchemist Lab":
            Boss = copy.deepcopy(Bosses["Tier 1"]["The Wailing Mass"])
            Boss["Level"] = random.randint(Lower_Level,Upper_Level)
            Boss,Boss_Starting_Mana = L.Level_Up_Boss(Boss,Player_copy)
        if place == "Blood Arena":
            Boss = copy.deepcopy(Bosses["Tier 1"]["Bruinax"])
            Boss["Level"] = random.randint(Lower_Level,Upper_Level)
            Boss,Boss_Starting_Mana = L.Level_Up_Boss(Boss,Player_copy)
        if place == "Cave":
            Boss = copy.deepcopy(Bosses["Tier 1"]["Troll"])
            Boss["Level"] = random.randint(Lower_Level,Upper_Level)
            Boss,Boss_Starting_Mana = L.Level_Up_Boss(Boss,Player_copy)
        if place == "Shadow Realm Floor":
            Boss = copy.deepcopy(Bosses["Tier 1"]["Wendigo"])
            Boss["Level"] = random.randint(Lower_Level,Upper_Level)
            Boss,Boss_Starting_Mana = L.Level_Up_Boss(Boss,Player_copy)
        print(Boss)
        return Boss,Boss_Starting_Mana
