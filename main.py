# Base Character class
import math
import random # Random import so i can randomize attack damage based on a range

class Character: # Main parent character class
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  

    def attack(self, opponent): # Attack method that randomizes attack damage
        ran = random.randint(1, self.attack_power)
        opponent.health -= ran
        print(f"{self.name} attacks {opponent.name} for {ran} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def special_ability(self, opponent): # Special ability method that has my 4 charachter classes with 2 unique special abilities 
        if isinstance(self, Warrior):
            choice = int(input("Which ability would you want? \n [1 - SLASH 2 - RAGE]: "))
            if choice == 1:
                damage = random.randint(int(self.attack_power/2), self.attack_power*2) # Random damage based on range 
                opponent.health -= damage
                print(f"{self.name} uses SLASH on {opponent.name} for {damage} damage!")
            elif choice == 2:
                damage = random.randint(int(self.attack_power/1.5), self.attack_power*5) # Random damage based on range
                opponent.health -= damage
                print(f"{self.name} uses RAGE on {opponent.name} for {damage} damage!")
                  
        elif isinstance(self, Mage):
            choice = int(input("Which ability would you want? \n [1 - FIREBALL 2 - LIGHTNING BOLT]: "))
            if choice == 1:
                damage = random.randint(int(self.attack_power/3), self.attack_power*1.5) # Random damage based on range
                opponent.health -= damage
                print(f"{self.name} uses FIREBALL on {opponent.name} for {damage} damage!")
            elif choice == 2:
                damage = random.randint(int(self.attack_power/2.2), self.attack_power*2) # Random damage based on range
                opponent.health -= damage
                print(f"{self.name} uses LIGHTNING BOLT on {opponent.name} for {damage} damage!")
        
        elif isinstance(self, Hunter):
            choice = int(input("Which ability would you want? \n [1 - SNIPE 2 - EXPLODING ARROW]: "))
            if choice == 1:
                damage = random.randint(int(self.attack_power/2), self.attack_power*2) # Random damage based on range   
                opponent.health -= damage
                print(f"{self.name} uses SNIPE on {opponent.name} for {damage} damage!")
            elif choice == 2:
                damage = random.randint(int(self.attack_power/2), self.attack_power*2) # Random damage based on range
                opponent.health -= damage
                print(f"{self.name} uses EXPLODING ARROW on {opponent.name} for {damage} damage!")

        elif isinstance(self, Knight):
            choice = int(input("Which ability would you want? \n [1 - SHIELD BASH 2 - DEVINE SMITE]: "))
            if choice == 1:
                damage = random.randint(int(self.attack_power/2), self.attack_power*2) # Random damage based on range  
                opponent.health -= damage
                print(f"{self.name} uses SHIELD BASH on {opponent.name} for {damage} damage!")
            elif choice == 2:
                damage = random.randint(int(self.attack_power/2), self.attack_power*2) # Random damage based on range
                opponent.health -= damage
                print(f"{self.name} uses DEVINE SMITE on {opponent.name} for {damage} damage!")
         
    def heal(self): # Heal method + 20 
        self.health += 20
        print(f"{self.name} regenerates 20 health! Current health: {self.health}")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=10)

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

class Hunter(Character):
    def __init__(self, name):
        super().__init__(name, health=120, attack_power=15)

class Knight(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)


def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Hunter") 
    print("4. Knight")  

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1': # Added 2 new classes
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Hunter(name)
    elif class_choice == '4':
        return Knight(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            player.special_ability(wizard)
        elif choice == '3':
            player.heal()

        elif choice == '4':
            player.display_stats()
        else:
            print("Invalid choice. Try again.")

        if wizard.health > 0:
            wizard.regenerate()
            wizard.attack(player)

        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            break

    if wizard.health <= 0:
        print(f"The wizard {wizard.name} has been defeated by {player.name}!")

def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()