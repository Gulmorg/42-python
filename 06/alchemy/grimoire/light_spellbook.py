import alchemy.grimoire as grim


def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    if (grim.validate_ingredients(ingredients).split()[0] == "VALID"):
        return f"{spell_name} recorded"
    return f"{spell_name} rejected"
