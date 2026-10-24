"""Моделі даних: інгредієнт, зілля, комірка інвентаря."""
from dataclasses import dataclass, field
from typing import Any, Dict


@dataclass(frozen=True)
class Ingredient:
    name: str
    prop: str      # властивість (стихія), за якою підбираються рецепти
    rarity: int    # 1 - звичайний ... 4 - рідкісний


@dataclass(eq=False)
class Potion:
    name: str
    tier: int
    recipe: Dict[str, int] = field(default_factory=dict)  # властивість -> кількість
    base_price: int = 0


@dataclass
class Slot:
    item: Any
    count: int
