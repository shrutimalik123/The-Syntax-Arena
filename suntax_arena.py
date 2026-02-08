import random

def syntax_arena():
    # 1. Combatant Stats
    player = {"name": "Coder", "hp": 100, "mana": 30}
    enemy = {"name": "The Bug", "hp": 100, "defense": False}
    
    print(f"--- ⚔️ Welcome to the Syntax Arena ⚔️ ---")
    print(f"{player['name']} vs {enemy['name']}")

    # 2. Main Combat Loop
    while player['hp'] > 0 and enemy['hp'] > 0:
        print(f"\n{'='*20}")
        print(f"PLAYER: {player['hp']} HP | {player['mana']} Mana")
        print(f"ENEMY : {enemy['hp']} HP")
        print(f"{'='*20}")

        # --- PLAYER TURN ---
        print("\nYour Turn: [A]ttack, [M]agic (10 Mana), [R]echarge")
        move = input("Choose action: ").lower().strip()

        if move == 'a':
            dmg = random.randint(10, 15)
            if enemy['defense']:
                dmg //= 2
                print(f"🛡️ {enemy['name']} was bracing! Damage halved.")
            enemy['hp'] -= dmg
            print(f"💥 You dealt {dmg} damage!")
        
        elif move == 'm':
            if player['mana'] >= 10:
                dmg = random.randint(25, 35)
                player['mana'] -= 10
                enemy['hp'] -= dmg
                print(f"✨ CRITICAL HIT! You dealt {dmg} magic damage!")
            else:
                print("❌ Not enough mana! You fumbled your turn.")
        
        elif move == 'r':
            player['mana'] += 15
            print("🔋 You recharged your mana!")
        
        # Reset enemy defense at end of player turn
        enemy['defense'] = False

        if enemy['hp'] <= 0: break

        # --- ENEMY AI TURN ---
        print(f"\n--- {enemy['name']}'s Turn ---")
        # Simple AI Decision Tree
        if enemy['hp'] < 30:
            enemy['defense'] = True
            print(f"🛡️ {enemy['name']} is taking a defensive stance!")
        else:
            e_dmg = random.randint(12, 18)
            player['hp'] -= e_dmg
            print(f"👾 {enemy['name']} attacked and dealt {e_dmg} damage!")

    # 3. Game Over Logic
    if player['hp'] > 0:
        print("\n🎊 CONGRATULATIONS! You debugged the arena!")
    else:
        print("\n💀 SEGMENTATION FAULT. You have been defeated.")

syntax_arena()
