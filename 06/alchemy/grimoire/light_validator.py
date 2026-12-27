import alchemy.grimoire as grim


def validate_ingredients(ingredients: str) -> str:
    for allowed in grim.light_spell_allowed_ingredients():
        if ingredients.casefold() == allowed.casefold():
            return f"VALID {ingredients}"
    return f"INVALID {ingredients}"
