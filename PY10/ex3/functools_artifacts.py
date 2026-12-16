import functools
import operator
from typing import Callable, Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    match operation:
        case "add":
            return functools.reduce(operator.add, spells)
        case "multiply":
            return functools.reduce(operator.mul, spells)
        case "max":
            return functools.reduce(lambda a, b: a if a >= b else b, spells)
        case "min":
            return functools.reduce(lambda a, b: a if a <= b else b, spells)
        case _:
            raise ValueError(f"Unknown operation: {operation}")


def partial_enchanter(base_enchantment:
                      Callable[[int, str, str], str]) -> dict[str, Callable]:
    ret = {}
    ret["fire_enchant"] = functools.partial(base_enchantment, 50, "fire")
    ret["water_enchant"] = functools.partial(base_enchantment, 50, "water")
    ret["air_enchant"] = functools.partial(base_enchantment, 50, "air")
    return ret


# in this one the cache is cleared every time we call memoized cuz the scope
# of the cache is memoized only now
# def memoized_fibonacci(n: int) -> int:
#     @functools.lru_cache
#     def fib(k: int) -> int:
#         if k < 0:
#             return 0
#         if k <= 1:
#             return k
#         return fib(k - 1) + fib(k - 2)

#     return fib(n)


@functools.lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        return 0
    if n <= 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @functools.singledispatch
    def dispatcher(value: Any):
        return "Unknown spell type"

    @dispatcher.register(int)
    def _(value: int) -> str:
        return f"Damage spell: {value} damage"

    @dispatcher.register(str)
    def _(value: str) -> str:
        return f"Enchantment: {value}"

    @dispatcher.register(list)
    def _(value: list) -> str:
        return f"Multi-cast: {len(value)} spells"

    return dispatcher

# d = spell_dispatcher()
# assert d(42) == "Damage spell: 42 damage"
# assert d("fireball") == "Enchantment: fireball"
# assert d(["a", "b", "c"]) == "Multi-cast: 3 spells"
# assert d(3.14) == "Unknown spell type"
