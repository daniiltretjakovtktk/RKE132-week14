from utils_fails import get_random_file
from character import Hero
from character import Villian

hero_name = get_random_file(r'data\heroes.txt')
hero_weapon = get_random_file(r'data\weapons.txt')
villian_name = get_random_file(r'data\villains.txt')
villian_weapon = get_random_file(r'data\weapons.txt')

hero = Hero(hero_name, hero_weapon)
villian = Villian(villian_name, villian_weapon)
print("=== BATTLE BEGINS ===")

print(f"Hero {hero.name} | HP: {hero.hp} | Weapon: {hero.weapon}")
print(f"Villian {villian.name} | HP: {villian.hp} | Weapon: {villian.weapon}")

round_number = 1

while hero.is_alive() and villian.is_alive():
    print(f"---Round {round_number} ---")

    hero.attack(villian)


    if not villian.is_alive():
        break

    villian.attack(hero)

    round_number = round_number + 1 

print("=== BATTLE ENDS ===")

if hero.is_alive():
    print("Hero saves the day!")
else: 
    print("Dark side wins!")