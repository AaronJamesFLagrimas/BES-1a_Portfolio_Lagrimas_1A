#DUNGEONS AND DRAGONS CHARACTER SHEET
#PORTFOLIO 1

print("=" * 55)
print("         DUNGEONS AND DRAGONS CHARACTER SHEET")
print("=" * 55)
print()

#---String inputs--
character_name = input("Enter your character's name: ")
player_name = input("Enter your name: ")
char_class = input("Enter your character's class and level: ")
race = input("Enter your character's race: ")
background = input("Enter your character's background: ")
alignment = input("Enter your character's alignment: ")

#---Integer inputs---
experience = int(input("Experience points: "))
armor_class = int(input("Armor class: "))
initiative = int(input("Initiative: "))
speed = int(input("Speed (ft): "))
hit_points = int(input("Hit points: "))
current_hp = int(input("Current hit points: "))
temp_hp = int(input("Temporary HP: "))

#---Float inputs---
Strength = float(input("Strength Score: "))
Dexterity = float(input("Dexterity Score: "))
Constitution = float(input("Constitution Score: "))
Intelligence = float(input("Intelligence Score: "))
Wisdom = float(input("Wisdom Score: "))
Charisma = float(input("Charisma Score: "))

#---Calculations---
str_modifier = (Strength - 10) // 2
dex_modifier = (Dexterity - 10) // 2    
con_modifier = (Constitution - 10) // 2
int_modifier = (Intelligence - 10) // 2
wis_modifier = (Wisdom - 10) // 2
cha_modifier = (Charisma - 10) // 2
passive_wisdom = 10 + wis_modifier
hp_remaining = current_hp + temp_hp

#---Display character sheet---
print()
print("=" * 55)
print(f"Character Name: {character_name}") 
print(f"Player Name: {player_name}")
print(f"Class and Level: {char_class}")
print(f"Race: {race}")
print(f"Background: {background}")
print(f"Alignment: {alignment}")
print(f"Experience Points: {experience}XP")
print("-" * 55)
print(f"Armor Class: {armor_class}")
print(f"Initiative: {initiative}")
print(f"Speed: {speed} ft")
print("-" * 55)
print(f"Hit Points Max: {hit_points}")
print(f"Current HP: {current_hp}")
print(f"Temporary HP: {temp_hp}")
print(f"HP Remaining: {hp_remaining}")
print("-" * 55)
print(" ABILITY SCORES")
print("-" * 55)
print(f"Strength: {Strength} (Modifier: {str_modifier})")
print(f"Dexterity: {Dexterity} (Modifier: {dex_modifier})")
print(f"Constitution: {Constitution} (Modifier: {con_modifier})")
print(f"Intelligence: {Intelligence} (Modifier: {int_modifier})")
print(f"Wisdom: {Wisdom} (Modifier: {wis_modifier})")
print(f"Charisma: {Charisma} (Modifier: {cha_modifier})")
print("-" * 55)
print(f"Passive Wisdom (Perception): {passive_wisdom}")
print("=" * 55)

#---Summary/Conclusion---
print("Adventurer's log:")
print(f"  A {race} {char_class} with a {background} background,")
print(f"  aligned as {alignment} with {experience} XP.")
print(f"  They have {current_hp} out of {hit_points} HP remaining,")
print(f"  with {temp_hp} temporary HP and an armor class of {armor_class}.")
print(f"  Moving at {speed} ft, their ability modifiers are:")
print(f"  STR {str_modifier}, DEX {dex_modifier}, CON {con_modifier}, INT {int_modifier}, WIS {wis_modifier}, CHA {cha_modifier}.")
print(f"  Passive Wisdom (Perception): {passive_wisdom}.")
print()
print("  \"Your adventure begins now. May the dice favor you.\"")
print("=" * 55)
