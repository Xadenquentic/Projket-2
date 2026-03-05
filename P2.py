__author__  = "Anne Onym"
__version__ = "1.0.0"
__email__   = "namn.efternamn@elev.ga.ntig.se"
# -------------Import börjar
import time
import os
import math
import sys
import libs
import json
#--------------import slutar
#Spara skript fick från gilip --------
script_folder = os.path.dirname(os.path.abspath(__file__))

FILENAME = os.path.join(script_folder, "data.json")

if os.path.exists(FILENAME):
    with open(FILENAME, "r", encoding="utf-8") as f:
        mylist = json.load(f)
else:
    mylist = ["LegitBot", "Ragebot", "AntiAim", "Chams"]

def save_data():
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(mylist, f, ensure_ascii=False, indent=4)
    print(f"Listan har sparats till {FILENAME}")



# --- Färger ---
class bcolors:
    PURPLE = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    DEFAULT = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
#SLutet av färger ----------------
# --- Start av Funktioner ---

def cls():
    os.system('cls' if os.name == 'nt' else 'clear') #definerar en funktion för att clear screen lätt

def loading_animation():
    cls()
    laddar_text = ["Laddar.", "Laddar..", "Laddar...", "Laddar ⏾⋆.˚ "]
    for text in laddar_text:
        print(f"{bcolors.DEFAULT}{text}")
        time.sleep(0.3)
        cls() #en väldigt dålig makeshift text "animation" för skojs skull 

def print_list():
    rainbow = [bcolors.PURPLE, bcolors.BLUE, bcolors.CYAN, bcolors.GREEN, bcolors.YELLOW, bcolors.RED]
    print(f"\n{bcolors.DEFAULT}{bcolors.BOLD}--- SKEET FEATURES UI({len(mylist)}) ---{bcolors.DEFAULT}")
    
    for i, item in enumerate(mylist):
        color = rainbow[i % len(rainbow)] 
        print(f"{i}: {color}{item}{bcolors.DEFAULT}")
        
    print(f"{bcolors.DEFAULT}---------------------------{bcolors.DEFAULT}\n") # printar användarens lista i unika färger och med 

def append_feature():

    new_item = input(f"{bcolors.PURPLE}{bcolors.BOLD}Add a feature to your cheat: {bcolors.YELLOW}")
    mylist.append(new_item)
    print(f"{bcolors.GREEN}Added {new_item}!{bcolors.DEFAULT}")  #låter användaren lägga till ett objekt i sin lista med .append

def pop_feature():
    if len(mylist) == 0:
        print(f"{bcolors.RED}Nothing to delete!{bcolors.DEFAULT}")
        time.sleep(1)
        return  #låter användaren ta bort en sak ur sin lista med .pop
    
    print_list()
    try:

        choice = int(input(f"{bcolors.PURPLE}{bcolors.BOLD}Enter the index to delete: {bcolors.YELLOW}"))
        removed = mylist.pop(choice)
        print(f"{bcolors.RED}Removed: {removed}{bcolors.DEFAULT}")
    except:
        print(f"{bcolors.RED}Invalid input! Use a number from the list.{bcolors.DEFAULT}")
        input("Press Enter to continue...") # Paussa så användaren kan få se misstaget och inte va dum och inte repetera d

def edit_feature():
    if len(mylist) == 0:
        print(f"{bcolors.RED}Nothing to edit!{bcolors.DEFAULT}")
        time.sleep(1)
        return #låter dig redigera objekt inuti listan 
        
    print_list()
    try:
        index = int(input(f"{bcolors.PURPLE}{bcolors.BOLD}Enter number to change: {bcolors.YELLOW}"))
        new_name = input(f"{bcolors.PURPLE}{bcolors.BOLD}Enter new name: {bcolors.DEFAULT}")
        mylist[index] = new_name
        print(f"{bcolors.GREEN}Feature updated!{bcolors.DEFAULT}")
    except:
        print(f"{bcolors.RED}Error: Pick a number that exists in the list.{bcolors.DEFAULT}")
        input("Press Enter to continue...") #printar nya namn lista efter append eller pop eller edit 
#---------Slutet av funktioner
# --- Main Programmet med loopar och callbacks ---

mylist = ["LegitBot", "Ragebot", "AntiAim", "Chams"]
loading_animation()

while True:
    cls()
    print(f"{bcolors.GREEN}{bcolors.BOLD}Welcome to Amalgam.WIN code UI!{bcolors.DEFAULT}")
    
    print(f"\n{bcolors.RED}     _                    _                                     _       ")
    print(f"{bcolors.RED}    / \   _ __ ___   __ _| | __ _  __ _ _ __ ___      __      _(_)_ __  ")
    print(f"{bcolors.RED}   / _ \ | '_ ` _ \ / _` | |/ _` |/ _` | '_ ` _ \     \ \ /\ / / | '_ \ ")
    print(f"{bcolors.RED}  / ___ \| | | | | | (_| | | (_| | (_| | | | | | |  _  \ V  V /| | | | |")
    print(f"{bcolors.RED} /_/   \_\_| |_| |_|\__,_|_|\__, |\__,_|_| |_| |_| (_)  \_/\_/ |_|_| |_|")
    print(f"{bcolors.RED}                            |___/                                  ")

    print_list()
    

    print(f"{bcolors.YELLOW}{bcolors.BOLD}1. Add feature{bcolors.DEFAULT}")
    print(f"{bcolors.YELLOW}{bcolors.BOLD}2. Delete feature{bcolors.DEFAULT}")
    print(f"{bcolors.YELLOW}{bcolors.BOLD}3. Edit feature{bcolors.DEFAULT}")
    print(f"{bcolors.RED}{bcolors.UNDERLINE}4. / q. Quit{bcolors.DEFAULT}")
    
    # låter användaren skriva i en unik färg från skalan ovan
    choice = input(f"\n{bcolors.CYAN}{bcolors.BOLD}What do you want to do? (1-4): {bcolors.YELLOW}")

    if choice == "1":
        append_feature()
        time.sleep(0.5)
    elif choice == "2":
        pop_feature()
        time.sleep(0.5)
    elif choice == "3":
        edit_feature()
        time.sleep(0.5)
    elif choice.lower() in ["4", "q", "quit"]:
        print(f"\n{bcolors.YELLOW}Closing... You finished with {len(mylist)}, features.as you can see here!: ", (mylist),"")
        print("Goodbye!")
        break
    else:
        print(f"{bcolors.RED}{bcolors.BOLD}Not an option, read instructions and try again.{bcolors.DEFAULT}") #printar att användaren har varit lite korkad och skall läsa instruktionerna till program varan.
        time.sleep(0.6)
        
        # Time eventuelt tillagt i framtiden.
save_data()