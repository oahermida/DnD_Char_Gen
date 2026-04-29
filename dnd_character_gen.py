import random
from races import race_names
from classes_info import classes_stat_order, base_hit_dice, class_skills
from backgrounds import background_skills
from skills import skill_ability
# --- Character Stats ---
# Stores the 6 core D&D stats, all starting at 0
character = {
    "Strength": 0,
    "Dexterity": 0,
    "Constitution": 0,
    "Intelligence": 0,
    "Wisdom": 0,
    "Charisma": 0,
}
modifiers = {
    "Strength": 0,
    "Dexterity": 0,
    "Constitution": 0,
    "Intelligence": 0,
    "Wisdom": 0,
    "Charisma": 0,
}
# --- Character Level & Proficiency ---
level = 1
proficiency_bonus = 2
proficient_skills = set()
stat_list = ["Strength", "Dexterity", "Constitution", "Intelligence", "Wisdom", "Charisma"]
# --- Stat Rolling ---
# Rolls 4d6, drops the lowest die, returns the sum
def roll_stat():
    results = []
    for i in range(4):
        results.append(random.randint(1, 6))
    results.remove(min(results))
    return sum(results)

# --- Stat Printing ---
# Prints a single stat with a category label based on its value
def printing(i):
    if character[i] > 15:
        print(f"Your {i} is: {character[i]} ({modifiers[i]}) Exceptional!")
    elif character[i] > 10:
        print(f"Your {i} is: {character[i]} ({modifiers[i]}) Average!")
    else:
        print(f"Your {i} is: {character[i]} ({modifiers[i]}) Poor!")


# --- Valid input ---
def get_valid_input(prompt, min_val, max_val):
    while True:
        try:
          user_input = int(input(prompt))
          if user_input >= min_val and user_input <= max_val:
              return user_input
          else:
              print(f"Out of range! Please choose a number between {min_val} and {max_val}")
        except ValueError:
            print(f"Invalid input! Please enter a number between {min_val} and {max_val}")
        
# --- Build skill block ---
def build_skill_block(skill_ability, modifiers, proficient_skills, proficiency_bonus):
    skill_lines = ""
    for skill, ability in skill_ability.items():
        base = modifiers[ability]
        bonus = proficiency_bonus if skill in proficient_skills else 0
        total = base + bonus
        marker = " (P)" if skill in proficient_skills else ""
        skill_lines += f"  {skill:<20} {total:+d}{marker}\n"
    return skill_lines

# --- Roll All Stats ---
# Fills the character dictionary with freshly rolled values
print("Rolling your stats using the 4d6 drop lowest method — rolling 4 six-sided dice and dropping the lowest result, six times.")
for key in character:
    character[key] = roll_stat()

# --- Race Selection ---
# Player picks a race by number, converted to a name via race_list
race_list = ["Human", "Elf", "Dwarf", "Halfling", "Gnome", "Half-Elf", "Half-Orc", "Tiefling", "Dragonborn"]
nr_race = get_valid_input("What race would you like to play as? Choose the number.\n1. Human\n2. Elf\n3. Dwarf\n4. Halfling\n5. Gnome\n6. Half-Elf\n7. Half-Orc\n8. Tiefling\n9. Dragonborn\n", 1, 9) - 1
race = race_list[nr_race]
character_languages = race_names[race]["languages"]
# --- Name Generation ---
# Combines a random prefix and suffix for first and last name based on race
def gen_name():
    name = random.choice(race_names[race]["prefixes"]) + random.choice(race_names[race]["suffixes"])
    last_name = random.choice(race_names[race]["last_prefixes"]) + random.choice(race_names[race]["last_suffixes"])
    return name + " " + last_name

print(f"You are a(n) {race}")
print("You speak: " + ", ".join(race_names[race]["languages"]))
# --- Name Reroll Loop ---
# Keeps generating names until the player is happy with one
while True:
    full_name = gen_name()
    print(f"Your name is: {full_name}")
    ok_name = get_valid_input("Do you like this name? Choose a number: 1. Yes 2. No\n",1,2)
    if ok_name == 1:
        break

# --- Sorting stats based on priority ---
class_list = ["Barbarian", "Bard", "Cleric", "Druid", "Fighter", "Monk", "Paladin", "Ranger", "Rogue", "Sorcerer", "Warlock", "Wizard"]
nr_class = get_valid_input("What class would you like to play as? Choose the number.\n1. Barbarian\n2. Bard\n3. Cleric\n4. Druid\n5. Fighter\n6. Monk\n7. Paladin\n8. Ranger\n9. Rogue\n10. Sorcerer\n11. Warlock\n12. Wizard\n",1 ,12) - 1
chosen_class = class_list[nr_class]
print(f"Your stats will be assigned to best suit a {chosen_class}. You can swap them afterwards.")
character_values = sorted(character.values(), reverse=True)
for i in range(6):
    character[classes_stat_order[chosen_class][i]] = character_values[i]

# --- Updated position for the stat swap ---

for key in character:
    print(f"Your unmodified {key} is: {character[key]}")
while True:
    boolean_ho = get_valid_input("Do you want to swap any of your unmodified stats?\n1. Yes\n2. No\n",1,2)
    if boolean_ho == 2:
        break
    swap_choice_a = get_valid_input("What stat would you like to change?\n1. Strength\n2. Dexterity\n3. Constitution\n4. Intelligence\n5. Wisdom\n6. Charisma\n",1,6) - 1
    swap_choice_b = get_valid_input("For which other stat?\n1. Strength\n2. Dexterity\n3. Constitution\n4. Intelligence\n5. Wisdom\n6. Charisma\n",1,6) - 1
    swap_a = stat_list[swap_choice_a]
    swap_b = stat_list[swap_choice_b]
    temp = character[swap_a]
    character[swap_a] = character[swap_b]
    character[swap_b] = temp
    for key in character:
        print(f"Your unmodified {key} is: {character[key]}")
# --- Choose Background ---
print("Your background represents your character's history. It grants 2 skill proficiencies, tools, and starting equipment.")
nr_background = get_valid_input("What background would you like? Choose the number.\n1.Acolyte\n2.Criminal\n3.Folk Hero\n4.Noble\n5.Sage\n6.Soldier\n", 1, 6) - 1
background_list = ["Acolyte", "Criminal", "Folk Hero", "Noble", "Sage", "Soldier"]
chosen_background = background_list[nr_background]
background_tools = background_skills[chosen_background]["tools"]
background_equipment = background_skills[chosen_background]["equipment"]
proficient_skills.update(background_skills[chosen_background]["skills"])
print(f"Background: {chosen_background}\nTool Proficiencies: {background_tools}\nEquipment: {background_equipment}\nSkills added: {proficient_skills}")

# --- Choose Skills ---
def pick_skills(skill_pool, count, proficient_skills):
        print(f"You may choose {count} skills.")
        for i in range(count):
            menu = ""
            updated_list = [skill for skill in skill_pool if skill not in proficient_skills]
            for o, skill in enumerate(updated_list):
                menu += f"{o+1}. {skill}\n"
            while True:
                nr_skill_choice = get_valid_input(f"Choose {count - i} skills:\n{menu}",1, len(updated_list))
                chosen_skill = updated_list[nr_skill_choice - 1]
                if chosen_skill in proficient_skills:
                    print("You already posses that skill, add another.")  # warn the player
                else:
                    proficient_skills.add(chosen_skill)
                    break
        return proficient_skills
print(f"As a {chosen_class}, you may choose {class_skills[chosen_class]['count']} skill proficiencies from your class list. Proficient skills add +{proficiency_bonus} to their modifier.")
proficient_skills = pick_skills(class_skills[chosen_class]["skills"], class_skills[chosen_class]["count"], proficient_skills)
# --- Apply Racial Modifiers ---
# Adds racial stat bonuses to character, skipping Half-Elf bonus slots
print("Adding racial ability score increases...")
for key, value in race_names[race]["modifiers"].items():
    if not key.startswith("bonus"):
        character[key] += value

# --- Half-Elf Bonus Stats ---
# Half-Elf gets +1 to any two stats of the player's choice
if race == "Half-Elf":
    print("As a Half-Elf, you gain Skill Versatility — proficiency in 2 skills of your choice from any skill.")
    proficient_skills = pick_skills(list(skill_ability.keys()), 2, proficient_skills)
    choice_frst_bon = get_valid_input("Additionally, choose a stat to add a +1 (Other than Charisma)\n1. Strength\n2. Dexterity\n3. Constitution\n4. Intelligence\n5. Wisdom\n",1,5) - 1
    while True:
        choice_scnd_bon = get_valid_input("Choose a second stat to add a +1 (Other than Charisma)\n1. Strength\n2. Dexterity\n3. Constitution\n4. Intelligence\n5. Wisdom\n",1,5) - 1
        if choice_frst_bon != choice_scnd_bon:
            break
        else:
            print("-----WARNING: You can't choose the same option twice, please choose another.-----")
    character[stat_list[choice_frst_bon]] += 1
    character[stat_list[choice_scnd_bon]] += 1

# --- Calculate Modifiers ---
def calculate_modifier(score):
    return (score - 10) // 2
for key in character:
    modifiers[key] = calculate_modifier(character[key])

# --- Print Stats ---
for key in character:
    printing(key)
print("--- SKILLS --- (P) = Proficient")
print(build_skill_block(skill_ability, modifiers, proficient_skills, proficiency_bonus))
# --- Hit Dice ---
hp = base_hit_dice[chosen_class] + modifiers["Constitution"]
print(f"Your HP is: {hp}")
# --- Initiative ---
initiative = modifiers["Dexterity"]
print(f"Your Initiative mod. is: {initiative}")
# --- AC ---
ac = 10 + modifiers["Dexterity"]
print(f"Your AC is: {ac}")
# --- Language ---
print("You can speak: " + ", ".join(character_languages))

# --- Export to text file ---
export_choice = get_valid_input("Do you want to export this character to a text file?\n1. Yes\n2. No\n", 1, 2)

if export_choice == 1:
    filename = input("Enter file name: ").strip() + ".txt"
    skill_lines = build_skill_block(skill_ability, modifiers, proficient_skills, proficiency_bonus)
    tools_str = ", ".join(background_tools)
    equipment_str = ", ".join(background_equipment)

    character_sheet = f"""=== D&D CHARACTER SHEET ===
Name:       {full_name}
Race:       {race}
Class:      {chosen_class}
Background: {chosen_background}
You speak:  {", ".join(character_languages)}

--- ABILITY SCORES ---
Strength:     {character['Strength']} ({modifiers['Strength']:+d})
Dexterity:    {character['Dexterity']} ({modifiers['Dexterity']:+d})
Constitution: {character['Constitution']} ({modifiers['Constitution']:+d})
Intelligence: {character['Intelligence']} ({modifiers['Intelligence']:+d})
Wisdom:       {character['Wisdom']} ({modifiers['Wisdom']:+d})
Charisma:     {character['Charisma']} ({modifiers['Charisma']:+d})

--- SKILLS --- (P) = Proficient | Proficiency Bonus: +{proficiency_bonus}
{skill_lines}
--- COMBAT ---
HP:         {hp}
Initiative: {initiative:+d}
AC:         {ac}

--- BACKGROUND DETAILS ---
Tool Proficiencies: {tools_str}
Equipment: {equipment_str}
"""

    with open(filename, "w", encoding="utf-8") as file:
        file.write(character_sheet)

    print(f"Character exported to {filename}")