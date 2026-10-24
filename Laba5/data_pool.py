"""Генерація пулів: 200 інгредієнтів та 50 зілль з рецептами."""
import random
from collections import Counter
from typing import List

from config import (INGREDIENT_POOL_SIZE, POTION_POOL_SIZE, POOL_SEED)
from exceptions import DataGenerationError
from models import Ingredient, Potion

PROPERTIES = ["Вогонь", "Вода", "Земля", "Повітря", "Світло",
              "Темрява", "Життя", "Смерть", "Розум", "Хаос"]

BASE_NAMES = ["Папороть", "Корінь мандрагори", "Мох", "Гриб-дощовик", "Полин",
              "Ромашка", "Лаванда", "Звіробій", "Чортополох", "Живокіст",
              "Кора дуба", "Лист м'яти", "Цвіт липи", "Кропива", "Материнка",
              "Деревій", "Хміль", "Блекота", "Шипшина", "Чебрець"]

EFFECTS = ["Лікування", "Сили", "Швидкості", "Невидимості", "Захисту",
           "Мудрості", "Удачі", "Стійкості", "Нічного бачення", "Дихання під водою"]

ROMAN = ["I", "II", "III", "IV", "V"]


def build_ingredient_pool() -> List[Ingredient]:
    """10 властивостей x 20 назв = 200 унікальних інгредієнтів."""
    try:
        pool = []
        for prop in PROPERTIES:
            for idx, base in enumerate(BASE_NAMES):
                rarity = idx // 5 + 1
                pool.append(Ingredient(f"{base} ({prop})", prop, rarity))
        if len(pool) < INGREDIENT_POOL_SIZE:
            raise DataGenerationError("Пул інгредієнтів менший за мінімум.")
        return pool
    except (TypeError, ValueError) as err:
        raise DataGenerationError(f"Помилка генерації інгредієнтів: {err}") from err


def build_potion_pool() -> List[Potion]:
    """10 ефектів x 5 рівнів = 50 зілль. Рівень t потребує t+1 інгредієнтів."""
    try:
        rng = random.Random(POOL_SEED)
        used = set()
        pool = []
        for effect in EFFECTS:
            for tier in range(1, 6):
                needed = tier + 1
                combo = None
                for _ in range(1000):
                    candidate = tuple(sorted(rng.choices(PROPERTIES, k=needed)))
                    if candidate not in used:
                        combo = candidate
                        break
                if combo is None:
                    raise DataGenerationError("Не вдалося створити унікальний рецепт.")
                used.add(combo)
                price = needed * 18 + tier * 12
                pool.append(Potion(f"Зілля {effect} {ROMAN[tier - 1]}",
                                   tier, dict(Counter(combo)), price))
        if len(pool) < POTION_POOL_SIZE:
            raise DataGenerationError("Пул зілль менший за мінімум.")
        return pool
    except (TypeError, ValueError, IndexError) as err:
        raise DataGenerationError(f"Помилка генерації зілль: {err}") from err
