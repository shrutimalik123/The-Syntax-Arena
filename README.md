# ⚔️ Syntax Arena - Turn-Based RPG Engine

A strategic combat simulator where a player ("The Coder") faces off against a challenging AI ("The Bug"). This project moves beyond simple luck-based mechanics by introducing **Resource Management** (Mana) and **Conditional AI**, forcing the player to choose between raw power, tactical defense, and resource recovery.

This project focuses on teaching:
* **Entity State Management:** Using dictionaries to track multiple attributes (HP, Mana, Defense) for both player and enemy.
* **AI Decision Trees:** Implementing "Survival Logic" where the enemy changes behavior based on its own health.
* **Status Effects:** Using Boolean flags to modify incoming damage calculations.
* **Turn-Based Flow:** Orchestrating a loop that strictly alternates between player input and automated responses.

---

## ✨ Features

* **Three Unique Actions:**
    * **Attack:** Reliable physical damage.
    * **Magic:** High damage at the cost of Mana.
    * **Recharge:** Skip an attack to recover Mana for future spells.
* **Reactive AI:** The enemy doesn't just attack; it will "Brace" for impact and halve incoming damage if its health is low.
* **Dynamic Stats:** Real-time tracking of HP and Mana levels after every turn.
* **Combat Balancing:** Integrated math that handles physical vs. magical damage scaling.

---

## 🚀 How to Run the Game

### 1. Prerequisites
You need **Python 3** installed.

### 2. Setup and Execution
1.  **Save the Code:** Save the script as `syntax_arena.py`.
2.  **Open Terminal:** Navigate to your project folder.
3.  **Run the Script:**
    ```bash
    python syntax_arena.py
    ```

### 3. Gameplay Instructions
1.  **Manage your Mana:** Magic deals the most damage but runs out quickly.
2.  **Watch for Defense:** If the enemy braces, your physical attacks will do 50% less damage.
3.  **Timing is Everything:** Use the `Recharge` action when the enemy is defensive to prepare for a big magic hit.



---

## 🧠 Code Structure Highlights

### Status-Based Math
The game checks if the `defense` flag is True before applying damage. This allows for complex interactions like "Shields" or "Armor" in just a few lines of code.

```python
if enemy['defense']:
    dmg //= 2  # Integer division to keep the UI clean
    print("Damage was halved!")

