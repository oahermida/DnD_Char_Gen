# --- Race Data ---
# Each race has name generation parts and racial stat modifiers
race_names = {
    "Human": {
        "modifiers": {"Strength": 1, "Dexterity": 1, "Constitution": 1, "Intelligence": 1, "Wisdom": 1, "Charisma": 1},
        "prefixes": ["Al", "Ber", "Car", "Dan", "Ed", "Far", "Gar", "Hal", "Ian", "Jon"],
        "suffixes": ["ric", "win", "ford", "ton", "man", "ard", "bert", "wick", "ley", "son"],
        "last_prefixes": ["Black", "Brown", "Stone", "Wood", "Green", "White", "North", "South", "East", "West"],
        "last_suffixes": ["wood", "field", "ford", "wick", "ton", "hill", "bridge", "vale", "moor", "shore"],
        "languages": ["Common", "One language of your choice"]
    },
    "Elf": {
        "modifiers": {"Dexterity": 2},
        "prefixes": ["Ael", "Cael", "Eld", "Fae", "Gal", "Lith", "Mel", "Syl", "Thal", "Wyn"],
        "suffixes": ["rin", "wyn", "ien", "ael", "dor", "ith", "iel", "aris", "ion", "eth"],
        "last_prefixes": ["Aer", "Dawn", "Moon", "Star", "Sun", "Silver", "Gold", "Mist", "Wind", "Leaf"],
        "last_suffixes": ["shadow", "whisper", "song", "dance", "bloom", "glow", "drift", "shine", "veil", "brook"],
        "languages": ["Common", "Elvish"]
    },
    "Dwarf": {
        "modifiers": {"Constitution": 2},
        "prefixes": ["Bor", "Dur", "Gim", "Kor", "Mor", "Nar", "Thor", "Tur", "Ulf", "Vol"],
        "suffixes": ["ik", "din", "dur", "gar", "in", "rin", "un", "ur", "ak", "om"],
        "last_prefixes": ["Anvil", "Axe", "Boulder", "Flint", "Forge", "Granite", "Iron", "Rock", "Stone", "Steel"],
        "last_suffixes": ["beard", "brow", "fist", "foot", "hand", "head", "helm", "heart", "shield", "strike"],
        "languages": ["Common", "Dwarvish"]
    },
    "Halfling": {
        "modifiers": {"Dexterity": 2},
        "prefixes": ["Bil", "Cor", "Del", "Fil", "Mer", "Pip", "Rob", "Sam", "Tar", "Wil"],
        "suffixes": ["bo", "do", "kin", "lin", "lo", "on", "pin", "ric", "ton", "wise"],
        "last_prefixes": ["Bright", "Clover", "Good", "Green", "Hale", "Merry", "Quick", "Short", "Sweet", "Warm"],
        "last_suffixes": ["barrel", "burrow", "dale", "field", "foot", "hill", "hollow", "meadow", "thorn", "vale"],
        "languages": ["Common"]
    },
    "Gnome": {
        "modifiers": {"Intelligence": 2},
        "prefixes": ["Alb", "Bim", "Dib", "Fiz", "Glib", "Nim", "Pim", "Quib", "Rib", "Zib"],
        "suffixes": ["ble", "dle", "fik", "gle", "kin", "le", "nik", "ple", "wick", "zle"],
        "last_prefixes": ["Bim", "Click", "Cog", "Fizz", "Gear", "Spark", "Spring", "Tick", "Whir", "Zap"],
        "last_suffixes": ["bolt", "crank", "gadget", "gear", "hammer", "spring", "tinker", "twist", "whistle", "wrench"],
        "languages": ["Common", "Gnomish"]
    },
    "Half-Elf": {
        "modifiers": {"Charisma": 2, "bonus+1a": 1, "bonus+1b": 1},
        "prefixes": ["Aer", "Bren", "Cael", "Dar", "Eli", "Fael", "Gar", "Lir", "Sael", "Tyr"],
        "suffixes": ["an", "ath", "en", "iel", "in", "ion", "ir", "on", "oth", "yn"],
        "last_prefixes": ["Dusk", "Moon", "Shadow", "Silver", "Star", "Storm", "Sun", "Twilight", "Wind", "Wood"],
        "last_suffixes": ["born", "breeze", "brook", "dance", "dream", "grace", "heart", "rose", "song", "wood"],
        "languages": ["Common", "Elvish", "One language of your choice"]
    },
    "Half-Orc": {
        "modifiers": {"Strength": 2, "Constitution": 1},
        "prefixes": ["Drak", "Grak", "Korg", "Morg", "Rag", "Rok", "Thrak", "Urg", "Vrak", "Zug"],
        "suffixes": ["ash", "ga", "gar", "gash", "gor", "nak", "rak", "tar", "ugh", "usk"],
        "last_prefixes": ["Black", "Blood", "Bone", "Dark", "Death", "Grim", "Iron", "Shadow", "Skull", "War"],
        "last_suffixes": ["basher", "breaker", "crusher", "fang", "fury", "grinder", "maw", "render", "smasher", "tusk"],
        "languages": ["Common", "Orc"]
    },
    "Tiefling": {
        "modifiers": {"Charisma": 2, "Intelligence": 1},
        "prefixes": ["Ash", "Bael", "Car", "Dam", "Inv", "Lev", "Meph", "Nym", "Pyr", "Zer"],
        "suffixes": ["ath", "el", "emon", "iel", "ifer", "ius", "ix", "on", "os", "us"],
        "last_prefixes": ["Ash", "Cinder", "Ember", "Flame", "Pyre", "Scorch", "Sear", "Shadow", "Smoke", "Vex"],
        "last_suffixes": ["bane", "brand", "burn", "curse", "hex", "mark", "rift", "scar", "scorch", "veil"],
        "languages": ["Common", "Infernal"]
    },
    "Dragonborn": {
        "modifiers": {"Strength": 2, "Charisma": 1},
        "prefixes": ["Aark", "Bala", "Drak", "Ghesh", "Heskan", "Kriv", "Mehen", "Nadar", "Patrin", "Rhogar"],
        "suffixes": ["aan", "aar", "aas", "ash", "ein", "esh", "ias", "iin", "oth", "uun"],
        "last_prefixes": ["Claw", "Fang", "Fire", "Frost", "Scale", "Shadow", "Storm", "Thunder", "Wind", "Wing"],
        "last_suffixes": ["breath", "claw", "fang", "flame", "scale", "shadow", "strike", "tail", "wing", "wrath"],
        "languages": ["Common", "Draconic"]
    }
}