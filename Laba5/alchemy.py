"""Варіння зілля: підбір інгредієнтів за рецептом."""
from typing import List, Tuple

from exceptions import (InventoryFullError, ItemNotFoundError,
                        NotEnoughIngredientsError)
from inventory import Inventory
from models import Potion


def plan_ingredients(ingredients: Inventory, potion: Potion) -> List[Tuple[str, int]]:
    """Підбирає, що саме списати (спочатку найдешевші/найпоширеніші)."""
    try:
        available = ingredients.aggregate()
        plan: List[Tuple[str, int]] = []
        for prop, need in potion.recipe.items():
            candidates = sorted(
                [(it, cnt) for it, cnt in available.values() if it.prop == prop],
                key=lambda pair: (pair[0].rarity, pair[0].name))
            for item, cnt in candidates:
                if need == 0:
                    break
                take = min(cnt, need)
                plan.append((item.name, take))
                need -= take
            if need > 0:
                raise NotEnoughIngredientsError(f"Бракує {need} x «{prop}»")
        return plan
    except (AttributeError, TypeError) as err:
        raise NotEnoughIngredientsError(f"Помилка рецепта: {err}") from err


def can_craft(player, potion: Potion) -> bool:
    try:
        if player.potions.capacity_for(potion) < 1:
            return False
        plan_ingredients(player.ingredients, potion)
        return True
    except (NotEnoughIngredientsError, ValueError):
        return False


def craft_potion(player, potion: Potion) -> None:
    """Звариває 1 зілля. Спочатку всі перевірки, потім зміни (без часткових втрат)."""
    try:
        if player.potions.capacity_for(potion) < 1:
            raise InventoryFullError("Інвентар зілля заповнений")
        plan = plan_ingredients(player.ingredients, potion)
        for name, amount in plan:
            player.ingredients.remove(name, amount)
        player.potions.add(potion, 1)
    except ItemNotFoundError as err:
        raise NotEnoughIngredientsError(str(err)) from err
