"""Ринок: ціни за день та продаж зілль."""
import random
from typing import Dict, List

from config import PRICE_FLUCTUATION
from exceptions import ItemNotFoundError
from models import Potion


def roll_market(potion_pool: List[Potion], rng: random.Random) -> Dict[str, float]:
    """Множник ціни для кожного зілля на сьогодні."""
    try:
        low, high = PRICE_FLUCTUATION
        return {p.name: round(rng.uniform(low, high), 2) for p in potion_pool}
    except (TypeError, ValueError):
        return {p.name: 1.0 for p in potion_pool}


def price_of(potion: Potion, market: Dict[str, float]) -> int:
    try:
        return max(1, round(potion.base_price * market.get(potion.name, 1.0)))
    except (TypeError, AttributeError):
        return max(1, getattr(potion, "base_price", 1))


def sell_slot(player, index: int, market: Dict[str, float]) -> int:
    """Продає цілий слот зілля. index з 0. Повертає виручку."""
    try:
        slot = player.potions.take_slot(index)
        earned = price_of(slot.item, market) * slot.count
        player.gold += earned
        return earned
    except ItemNotFoundError:
        raise


def sell_all(player, market: Dict[str, float]) -> int:
    total = 0
    for index in range(player.potions.slot_count):
        try:
            total += sell_slot(player, index, market)
        except ItemNotFoundError:
            continue  # порожній слот - пропускаємо
    return total
