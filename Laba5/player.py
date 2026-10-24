"""Гравець: золото, день, два інвентарі."""
import random
from typing import List, Tuple

from config import (DAILY_INGREDIENTS, INGREDIENT_SLOTS, INGREDIENT_STACK,
                    POTION_SLOTS, POTION_STACK, START_GOLD)
from exceptions import InventoryFullError
from inventory import Inventory
from models import Ingredient


class Player:
    def __init__(self, name: str = "Алхімік"):
        self.name = name
        self.gold = START_GOLD
        self.day = 1
        self.ingredients = Inventory(INGREDIENT_SLOTS, INGREDIENT_STACK, "Інградієнти")
        self.potions = Inventory(POTION_SLOTS, POTION_STACK, "Зілля")

    def receive_daily_ingredients(self, pool: List[Ingredient], rng: random.Random
                                  ) -> Tuple[List[Ingredient], List[Ingredient]]:
        """Видає 5 інгредієнтів. Повертає (отримані, втрачені через брак місця).
        Рідкісніші інгредієнти випадають рідше."""
        received, lost = [], []
        try:
            weights = [1.0 / ing.rarity for ing in pool]
            drops = rng.choices(pool, weights=weights, k=DAILY_INGREDIENTS)
        except (ValueError, IndexError, TypeError):
            drops = []
        for ing in drops:
            try:
                self.ingredients.add(ing, 1)
                received.append(ing)
            except InventoryFullError:
                lost.append(ing)
            except ValueError:
                lost.append(ing)
        return received, lost
