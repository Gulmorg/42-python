import alchemy.grimoire.light_validator as lv


def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    if (lv.validate_ingredients(ingredients).split()[0] == "VALID"):
        return f"{spell_name} recorded"
    return f"{spell_name} rejected"
