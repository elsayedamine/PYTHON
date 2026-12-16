from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable:
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    total = initial_power

    def acc(added_pow: int):
        nonlocal total
        total += added_pow
        return total
    return acc


def enchantment_factory(enchantment_type: str) -> Callable:
    def enchant(item_name: str):
        return f"{enchantment_type} {item_name}"
    return enchant


def memory_vault() -> dict[str, Callable]:
    storage = {}

    def store(key: Any, value: Any):
        storage[key] = value

    def recall(key):
        if key not in storage:
            return "Memory not found"
        return storage[key]
    return {"store": store, "recall": recall}
