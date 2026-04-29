# --- Class Stat Priority Order ---
# Lists stats from most to least important for each class
# Used to assign rolled values optimally
classes_stat_order = {
    "Barbarian":  ["Strength", "Constitution", "Dexterity", "Wisdom", "Charisma", "Intelligence"],
    "Bard":       ["Charisma", "Dexterity", "Constitution", "Wisdom", "Intelligence", "Strength"],
    "Cleric":     ["Wisdom", "Constitution", "Strength", "Charisma", "Dexterity", "Intelligence"],
    "Druid":      ["Wisdom", "Constitution", "Dexterity", "Intelligence", "Charisma", "Strength"],
    "Fighter":    ["Strength", "Constitution", "Dexterity", "Wisdom", "Charisma", "Intelligence"],
    "Monk":       ["Dexterity", "Wisdom", "Constitution", "Strength", "Charisma", "Intelligence"],
    "Paladin":    ["Strength", "Charisma", "Constitution", "Wisdom", "Dexterity", "Intelligence"],
    "Ranger":     ["Dexterity", "Wisdom", "Constitution", "Strength", "Charisma", "Intelligence"],
    "Rogue":      ["Dexterity", "Intelligence", "Constitution", "Charisma", "Wisdom", "Strength"],
    "Sorcerer":   ["Charisma", "Constitution", "Dexterity", "Wisdom", "Intelligence", "Strength"],
    "Warlock":    ["Charisma", "Constitution", "Dexterity", "Wisdom", "Intelligence", "Strength"],
    "Wizard":     ["Intelligence", "Constitution", "Dexterity", "Wisdom", "Charisma", "Strength"],
}

# --- Class Hit Dice ---
# The size of the hit die each class uses
# At level 1, HP = hit die size (max) + Constitution modifier
base_hit_dice = {
    "Barbarian": 12,
    "Bard":      8,
    "Cleric":    8,
    "Druid":     8,
    "Fighter":   10,
    "Monk":      8,
    "Paladin":   10,
    "Ranger":    10,
    "Rogue":     8,
    "Sorcerer":  6,
    "Warlock":   8,
    "Wizard":    6,
}

class_skills = {
    "Barbarian": {"count": 2, "skills": ["Animal Handling", "Athletics", "Intimidation", "Nature", "Perception", "Survival"]},
    "Bard": {"count": 3, "skills": ["Acrobatics", "Animal Handling", "Arcana", "Athletics", "Deception", "History", "Insight", "Intimidation", "Investigation", "Medicine", "Nature", "Perception", "Performance", "Persuasion", "Religion", "Sleight of Hand", "Stealth", "Survival"]},
    "Cleric": {"count": 2, "skills": ["History", "Insight", "Medicine", "Persuasion", "Religion"]},
    "Druid": {"count": 2, "skills": ["Arcana", "Animal Handling", "Insight", "Medicine", "Nature", "Perception", "Religion", "Survival"]},
    "Fighter": {"count": 2, "skills": ["Acrobatics", "Animal Handling", "Athletics", "History", "Insight", "Intimidation", "Perception", "Survival"]},
    "Monk": {"count": 2, "skills": ["Acrobatics", "Athletics", "History", "Insight", "Religion", "Stealth"]},
    "Paladin": {"count": 2, "skills": ["Athletics", "Insight", "Intimidation", "Medicine", "Persuasion", "Religion"]},
    "Ranger": {"count": 3, "skills": ["Animal Handling", "Athletics", "Insight", "Investigation", "Nature", "Perception", "Stealth", "Survival"]},
    "Rogue": {"count": 4, "skills": ["Acrobatics", "Athletics", "Deception", "Insight", "Intimidation", "Investigation", "Perception", "Performance", "Persuasion", "Sleight of Hand", "Stealth"]},
    "Sorcerer": {"count": 2, "skills": ["Arcana", "Deception", "Insight", "Intimidation", "Persuasion", "Religion"]},
    "Warlock": {"count": 2, "skills": ["Arcana", "Deception", "History", "Intimidation", "Investigation", "Nature", "Religion"]},
    "Wizard": {"count": 2, "skills": ["Arcana", "History", "Insight", "Investigation", "Medicine", "Religion"]},
}