# 🗡️ Python Battle Game: Defeat the Evil Wizard

A turn-based RPG battle game built in Python featuring object-oriented programming, multiple character classes, and strategic combat mechanics.

## ✨ Features

- **4 Unique Character Classes** with balanced stats and abilities
- **Randomized Damage System** for dynamic combat
- **Special Abilities** - Each class has 2 unique special attacks
- **Healing Mechanics** for strategic gameplay
- **Turn-based Combat** with multiple action choices
- **Object-Oriented Design** using inheritance and polymorphism
- **Enemy AI** with regeneration abilities

## 🏛️ Character Classes

### 🛡️ **Warrior**
- **Health:** 140 HP
- **Attack Power:** 25
- **Special Abilities:**
  - **SLASH:** Damage range: 12-50 (attack_power/2 to attack_power*2)
  - **RAGE:** Damage range: 16-125 (attack_power/1.5 to attack_power*5)
- **Strategy:** High health tank with powerful burst damage

### 🔮 **Mage**
- **Health:** 100 HP  
- **Attack Power:** 10
- **Special Abilities:**
  - **FIREBALL:** Damage range: 3-15 (attack_power/3 to attack_power*1.5)
  - **LIGHTNING BOLT:** Damage range: 4-20 (attack_power/2.2 to attack_power*2)
- **Strategy:** Glass cannon with consistent magical damage

### 🏹 **Hunter** *(NEW CLASS)*
- **Health:** 120 HP
- **Attack Power:** 15
- **Special Abilities:**
  - **SNIPE:** Damage range: 7-30 (attack_power/2 to attack_power*2)
  - **EXPLODING ARROW:** Damage range: 7-30 (attack_power/2 to attack_power*2)
- **Strategy:** Balanced ranged fighter with precise attacks

### ⚔️ **Knight** *(NEW CLASS)*
- **Health:** 100 HP
- **Attack Power:** 35
- **Special Abilities:**
  - **SHIELD BASH:** Damage range: 17-70 (attack_power/2 to attack_power*2)
  - **DEVINE SMITE:** Damage range: 17-70 (attack_power/2 to attack_power*2)
- **Strategy:** High damage output with divine-powered attacks

### 🧙‍♂️ **Evil Wizard (Boss)**
- **Health:** 150 HP
- **Attack Power:** 15
- **Special Ability:** Regenerates 5 HP every turn
- **Challenge:** Constant healing makes prolonged battles difficult

## 🎯 Gameplay Mechanics

### Combat Actions
1. **Attack:** Basic attack with randomized damage (1 to attack_power)
2. **Special Ability:** Choose from 2 unique class-specific abilities
3. **Heal:** Restore 20 HP instantly
4. **View Stats:** Check current health and attack power

### Damage System
- **Basic Attacks:** Random damage from 1 to your attack power
- **Special Abilities:** Each has unique damage ranges based on class balance
- **Randomization:** Uses `random.randint()` for dynamic combat outcomes

### Win Conditions
- **Victory:** Reduce the Evil Wizard's health to 0 or below
- **Defeat:** Your character's health reaches 0 or below

## 🛠️ Technical Implementation

### Object-Oriented Programming Concepts


### Random Damage Generation

## 🎮 Game Flow

1. **Character Selection:** Choose from 4 classes
2. **Name Your Hero:** Enter a custom character name
3. **Battle Phase:** Turn-based combat begins
4. **Strategic Decisions:** Attack, use abilities, heal, or check stats
5. **Victory or Defeat:** Battle continues until one fighter falls

## 🧠 Strategy Tips

- **Warrior:** Use RAGE for maximum damage, but manage health carefully
- **Mage:** Consistent damage output, use healing strategically
- **Hunter:** Balanced approach, good for tactical players
- **Knight:** High damage potential, finish battles quickly
- **General:** The wizard regenerates health, so sustained damage is key!

## 🔧 Key Programming Features

- **Inheritance:** Efficient code reuse through base Character class
- **Polymorphism:** Single method handles all class types dynamically
- **Encapsulation:** Clean separation of character attributes and methods
- **Random Module:** Dynamic damage for engaging gameplay
- **User Input Validation:** Handles invalid menu choices gracefully
- **Game Loop:** Continuous battle until win/lose condition

## 🎯 Learning Objectives Demonstrated

- Object-Oriented Programming principles
- Class inheritance and method overriding
- Polymorphism through isinstance() checks
- Random number generation for game mechanics
- User input handling and validation
- Game state management
- Code organization and documentation

## 🚀 Future Enhancements

- Add more character classes (Assassin, Paladin, etc.)
- Implement equipment and inventory systems
- Create multiple enemy types
- Add experience points and leveling
- Implement save/load game functionality
- Create a graphical user interface

## 📝 Author

**Catalina** - Advanced Python Programming Final Project

---

*This project demonstrates advanced Python programming concepts including OOP, inheritance, polymorphism, and game development fundamentals.*
