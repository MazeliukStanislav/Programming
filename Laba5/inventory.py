"""Універсальний інвентар зі слотами та стаками."""
from typing import Dict, List, Optional, Tuple

from exceptions import InventoryFullError, ItemNotFoundError
from models import Slot


class Inventory:
    def __init__(self, slots: int, stack_size: int, title: str):
        try:
            if not isinstance(slots, int) or not isinstance(stack_size, int):
                raise TypeError("slots і stack_size мають бути цілими числами")
            if slots <= 0 or stack_size <= 0:
                raise ValueError("slots і stack_size мають бути > 0")
        except (TypeError, ValueError) as err:
            raise ValueError(f"Некоректні параметри інвентаря: {err}") from err
        self.title = title
        self.stack_size = stack_size
        self._slots: List[Optional[Slot]] = [None] * slots

    # ---------- запити ----------
    @property
    def slot_count(self) -> int:
        return len(self._slots)

    @property
    def slots(self) -> List[Optional[Slot]]:
        return list(self._slots)

    def free_slots(self) -> int:
        return sum(1 for s in self._slots if s is None)

    def total_items(self) -> int:
        return sum(s.count for s in self._slots if s is not None)

    def count(self, name: str) -> int:
        return sum(s.count for s in self._slots if s and s.item.name == name)

    def aggregate(self) -> Dict[str, Tuple[object, int]]:
        """name -> (item, загальна кількість)."""
        result: Dict[str, Tuple[object, int]] = {}
        for s in self._slots:
            if s is None:
                continue
            item, total = result.get(s.item.name, (s.item, 0))
            result[s.item.name] = (item, total + s.count)
        return result

    def capacity_for(self, item) -> int:
        """Скільки штук цього предмета ще можна покласти."""
        try:
            free = 0
            for s in self._slots:
                if s is None:
                    free += self.stack_size
                elif s.item.name == item.name:
                    free += self.stack_size - s.count
            return free
        except AttributeError as err:
            raise ValueError("Предмет не має поля name") from err

    # ---------- зміни ----------
    def add(self, item, amount: int = 1) -> None:
        try:
            if amount <= 0:
                raise ValueError("Кількість має бути > 0")
            if self.capacity_for(item) < amount:
                raise InventoryFullError(
                    f"{self.title}: немає місця для «{item.name}» x{amount}")
            remaining = amount
            for s in self._slots:  # спочатку добиваємо існуючі стаки
                if remaining == 0:
                    break
                if s and s.item.name == item.name and s.count < self.stack_size:
                    put = min(self.stack_size - s.count, remaining)
                    s.count += put
                    remaining -= put
            for i, s in enumerate(self._slots):  # потім порожні слоти
                if remaining == 0:
                    break
                if s is None:
                    put = min(self.stack_size, remaining)
                    self._slots[i] = Slot(item, put)
                    remaining -= put
        except TypeError as err:
            raise ValueError(f"Некоректна кількість: {err}") from err

    def remove(self, name: str, amount: int = 1) -> None:
        try:
            if amount <= 0:
                raise ValueError("Кількість має бути > 0")
            if self.count(name) < amount:
                raise ItemNotFoundError(f"«{name}»: потрібно {amount}, є {self.count(name)}")
            remaining = amount
            for i in range(len(self._slots) - 1, -1, -1):
                s = self._slots[i]
                if remaining == 0:
                    break
                if s and s.item.name == name:
                    take = min(s.count, remaining)
                    s.count -= take
                    remaining -= take
                    if s.count == 0:
                        self._slots[i] = None
        except TypeError as err:
            raise ValueError(f"Некоректна кількість: {err}") from err

    def take_slot(self, index: int) -> Slot:
        """Забрати весь слот (для продажу). index з 0."""
        try:
            slot = self._slots[index]
            if slot is None:
                raise ItemNotFoundError("Цей слот порожній")
            self._slots[index] = None
            return slot
        except (IndexError, TypeError) as err:
            raise ItemNotFoundError("Такого слота не існує") from err
