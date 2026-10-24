"""Весь ввід/вивід: безпечне читання та красиве виведення."""
from typing import Dict

from config import MAX_DAYS, WIN_GOLD, DAILY_RENT
from exceptions import InvalidInputError
from shop import price_of


def ask_int(prompt: str, low: int, high: int) -> int:
    while True:
        try:
            value = int(input(prompt).strip())
            if not low <= value <= high:
                raise InvalidInputError(f"Введіть число від {low} до {high}.")
            return value
        except ValueError:
            print("Потрібно ввести ціле число.")
        except InvalidInputError as err:
            print(err)


def ask_yes_no(prompt: str) -> bool:
    while True:
        try:
            answer = input(prompt + " (т/н): ").strip().lower()
            if answer in ("т", "так", "y", "yes"):
                return True
            if answer in ("н", "ні", "n", "no"):
                return False
            raise InvalidInputError("Відповідайте «т» або «н».")
        except InvalidInputError as err:
            print(err)


def print_intro() -> None:
    print("=" * 56)
    print("   ГРА «АЛХІМІК»")
    print("=" * 56)
    print(f"Мета: накопичити {WIN_GOLD} золота за {MAX_DAYS} днів.")
    print(f"Щодня ти платиш {DAILY_RENT} золота за оренду лабораторії.")
    print("Щодня видається 5 інгредієнтів. Вар зілля та продавай їх увечері.\n")


def print_status(player) -> None:
    print(f"\n--- День {player.day}/{MAX_DAYS} | Золото: {player.gold}/{WIN_GOLD} ---")


def print_ingredients(inv) -> None:
    print(f"\n[Інгредієнти] слотів зайнято: {inv.slot_count - inv.free_slots()}/{inv.slot_count}")
    try:
        any_item = False
        for i, s in enumerate(inv.slots, 1):
            if s:
                any_item = True
                print(f"  {i:>2}. {s.item.name} [{s.item.prop}] x{s.count}")
        if not any_item:
            print("  (порожньо)")
    except AttributeError as err:
        print(f"Не вдалося показати інвентар: {err}")


def print_potions(inv, market: Dict[str, float] = None) -> None:
    print(f"\n[Зілля] слотів зайнято: {inv.slot_count - inv.free_slots()}/{inv.slot_count}")
    any_item = False
    for i, s in enumerate(inv.slots, 1):
        if s:
            any_item = True
            extra = f" | ціна сьогодні: {price_of(s.item, market)} за шт." if market else ""
            print(f"  {i:>2}. {s.item.name} x{s.count}{extra}")
    if not any_item:
        print("  (порожньо)")


def format_recipe(potion) -> str:
    return ", ".join(f"{prop} x{n}" for prop, n in potion.recipe.items())


def print_recipe_book(potions) -> None:
    print("\n[Книга рецептів]")
    for p in potions:
        print(f"  {p.name:<34} | {format_recipe(p):<38} | база: {p.base_price}")
