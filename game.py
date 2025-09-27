import random

health = 100
gold = 50
items = []

while health > 0:
    event = random.choice(["monster", "chest", "empty"])

    if event == "monster":
        monster_health = random.randint(20, 40)
        print(f"Monster with {monster_health} Health!")
        while monster_health > 0 and health > 0:
            move = input("attack/run: ")
            if move == "attack":
                damage = random.randint(5, 15)
                monster_health -= damage
                print("You hit for", damage)
                if monster_health > 0:
                    hit = random.randint(3, 8)
                    health -= hit
                    print("Monster hits for", hit)
            else:
                print("You ran!")
                break
        if monster_health <= 0:
            gold += 10
            print("Monster down! Gold+10")

    elif event == "chest":
        item = random.choice(["potion", "shield"])
        items.append(item)
        print("You found", item)

    else:
        print("Empty room")

    print("HP:", health, "Gold:", gold, "Items:", items)
    act = input("continue/use/quit: ")

    if act == "use" and items:
        it = items.pop(0)
        if it == "potion":
            health += 10
            print("Potion heals +10")
        elif it == "shield":
            print("Shield will block next hit")
    elif act == "quit":
        print("You left with", gold, "gold.")
        break

print("Game Over")
