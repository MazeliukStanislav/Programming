"""Власні винятки гри."""


class GameError(Exception):
    """Базовий виняток гри."""


class InventoryFullError(GameError):
    """У інвентарі немає місця."""


class ItemNotFoundError(GameError):
    """Предмета немає в інвентарі (або його замало)."""


class NotEnoughIngredientsError(GameError):
    """Не вистачає інгредієнтів для рецепта."""


class InvalidInputError(GameError):
    """Некоректний ввід користувача."""


class DataGenerationError(GameError):
    """Помилка при створенні пулів предметів."""


class RentNotPaidError(GameError):
    """Гравець не зміг заплатити за оренду."""
