import alchemy.grimoire.light_spellbook as ls


def validate_ingredients(ingredients: str) -> str:
    for allowed in ls.light_spell_allowed_ingredients():
        if ingredients.casefold() == allowed.casefold():
            return f"VALID {ingredients}"
    return f"INVALID {ingredients}"
