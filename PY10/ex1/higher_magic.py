from collections.abc import Callable


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} damage"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def returned_compined_spell_func(target: str, power: int):
        return spell1(target, power), spell2(target, power)
    return returned_compined_spell_func


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified_spell(target: str, power: int):
        return base_spell(target, power * multiplier)
    return amplified_spell


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def conditioned_cast(target: str, power: int):
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return conditioned_cast


def spell_sequence(spells: list[Callable]) -> Callable:
    def called_spells(target: str, power: int):
        outputs = []
        for spell in spells:
            outputs.append(spell(target, power))
        return outputs
    return called_spells


if __name__ == "__main__":
    def strong_enough(target: str, power: int) -> bool:
        return power >= 20

    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    print("Combined spell result:", ", ".join(combined("Dragon", 10)))

    print("\nTesting power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    print("Original:", 10)
    print("Amplified:", mega_fireball("Dragon", 10))

    print("\nTesting conditional caster...")
    safe_spell = conditional_caster(strong_enough, fireball)
    print(safe_spell("Dragon", 10))
    print(safe_spell("Dragon", 30))

    print("\nTesting spell sequence...")
    sequence = spell_sequence([fireball, heal])
    print(sequence("Dragon", 25))
