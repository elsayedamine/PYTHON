import functools
import time
from typing import Callable


def spell_timer(func: Callable) -> Callable:
    # Copies metadata from func into wrapper
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Casting {func.__name__}...")
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"Spell completed in {end - start:.3f} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if not args:
                return "Insufficient power for this spell"
            if "power" in kwargs:
                power = kwargs['power']
            elif len(args) >= 3:
                power = args[2]
            else:
                power = args[0]
            if power < min_power:
                return "Insufficient power for this spell"
            return func(*args, **kwargs)
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> Callable:
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    print(f"Spell failed, retrying... (attempt \
                          {attempt}/{max_attempts})")
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return decorator

# THIS IS AN AMAZING FUNC I HAVE
# def limit_calls(max_calls: int) -> Callable:
#     def decorator(func: Callable) -> Callable:
#         calls = 0  # lives across calls

#         @functools.wraps(func)
#         def wrapper(*args, **kwargs):
#             nonlocal calls
#             if calls >= max_calls:
#                 raise RuntimeError(f"{func.__name__} \
#                    exceeded {max_calls} calls")
#             calls += 1
#             return func(*args, **kwargs)

#         def reset():
#             nonlocal calls
#             calls = 0
#         wrapper.reset = reset
#         return wrapper
#     return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return len(name) >= 3 and all(ch.isalpha() or ch == " " for ch in name)

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


def main() -> None:
    @spell_timer
    def fireball() -> str:
        time.sleep(0.1)
        return "Fireball cast!"

    print("Testing spell timer...")
    print("Result:", fireball())

    attempts = 0

    @retry_spell(max_attempts=5)
    def flaky_spell() -> str:
        nonlocal attempts
        attempts += 1
        if attempts < 5:
            raise RuntimeError("Fizzled")
        return "Waaaaaaagh spelled !"

    print("Testing retrying spell...")
    print(flaky_spell())

    # @limit_calls(2)
    # def limited_spell() -> str:
    #     return "Limited spell cast!"

    # print("Testing limit_calls...")
    # print(limited_spell())
    # print(limited_spell())
    # try:
    #     print(limited_spell())
    # except Exception as e:
    #     print(e)
    # limited_spell.reset()
    # print(limited_spell())

    print("Testing MageGuild...")
    print(MageGuild.validate_mage_name("Gandalf"))
    print(MageGuild.validate_mage_name("A1"))

    guild = MageGuild()
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Spark", 5))


if __name__ == "__main__":
    main()
