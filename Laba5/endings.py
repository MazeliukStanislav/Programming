"""Кінцівки гри та щоденна оренда."""
from dataclasses import dataclass

from config import DAILY_RENT, MAX_DAYS, WIN_GOLD
from exceptions import RentNotPaidError


@dataclass
class Ending:
    victory: bool
    title: str
    text: str


def pay_rent(player) -> int:
    try:
        if player.gold < DAILY_RENT:
            raise RentNotPaidError(f"Потрібно {DAILY_RENT} золота, є {player.gold}")
        player.gold -= DAILY_RENT
        return DAILY_RENT
    except TypeError as err:
        raise RentNotPaidError(f"Помилка розрахунку оренди: {err}") from err


def check_victory(player):
    if player.gold >= WIN_GOLD:
        return Ending(True, "ПЕРЕМОГА: Королівський алхімік",
                      f"За {player.day} дн. ти накопичив {player.gold} золота. "
                      "Про твої зілля дізнався сам король і призначив тебе "
                      "придворним алхіміком. Лабораторія в палаці - твоя!")
    return None


def eviction_ending(player) -> Ending:
    return Ending(False, "ПОРАЗКА: Виселення",
                  f"На {player.day}-й день у тебе не знайшлося {DAILY_RENT} золота на оренду. "
                  "Господар викинув казани на вулицю, а ти став мандрівним травником.")


def timeout_ending(player) -> Ending:
    return Ending(False, "ПОРАЗКА: Забутий алхімік",
                  f"Минуло {MAX_DAYS} днів, але з {player.gold} золота (потрібно {WIN_GOLD}) "
                  "ти так і не здобув слави. Король обрав іншого алхіміка.")
