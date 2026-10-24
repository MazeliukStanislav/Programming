"""Головний ігровий цикл."""
import random

import alchemy
import endings
import shop
import ui
from config import DAILY_RENT
from data_pool import build_ingredient_pool, build_potion_pool
from exceptions import (GameError, InventoryFullError, ItemNotFoundError,
                        NotEnoughIngredientsError, RentNotPaidError)
from player import Player


class Game:
    def __init__(self):
        self.rng = random.Random()
        self.ingredient_pool = build_ingredient_pool()
        self.potion_pool = build_potion_pool()
        self.player = Player()

    # ---------- головний цикл ----------
    def run(self) -> None:
        ui.print_intro()
        ending = None
        while ending is None:
            self.start_day()
            self.day_menu()
            ending = self.end_day()
        print("\n" + "=" * 56)
        print(ending.title)
        print(ending.text)
        print("=" * 56)

    def start_day(self) -> None:
        received, lost = self.player.receive_daily_ingredients(self.ingredient_pool, self.rng)
        print(f"\n===== ДЕНЬ {self.player.day} =====")
        print("Сьогодні ти отримав:")
        for ing in received:
            print(f"  + {ing.name}")
        for ing in lost:
            print(f"  ! Немає місця, втрачено: {ing.name}")

    def day_menu(self) -> None:
        while True:
            try:
                ui.print_status(self.player)
                print("1. Мої інградієнти\n2. Мої зілля\n3. Книга рецептів\n"
                      "4. Варити зілля\n5. Завершити день (продаж + оренда)")
                choice = ui.ask_int("Ваш вибір: ", 1, 5)
                if choice == 1:
                    ui.print_ingredients(self.player.ingredients)
                elif choice == 2:
                    ui.print_potions(self.player.potions)
                elif choice == 3:
                    ui.print_recipe_book(self.potion_pool)
                elif choice == 4:
                    self.brew_menu()
                else:
                    return
            except GameError as err:
                print(f"Помилка: {err}")

    # ---------- варіння ----------
    def brew_menu(self) -> None:
        try:
            craftable = [p for p in self.potion_pool if alchemy.can_craft(self.player, p)]
            if not craftable:
                print("З поточних інгредієнтів нічого зварити не можна( "
                      "(або інвентар зілля повний).")
                return
            print("\nМожна зварити:")
            for i, p in enumerate(craftable, 1):
                print(f"  {i:>2}. {p.name} ({ui.format_recipe(p)})")
            print("   0. Назад")
            idx = ui.ask_int("Яке зілля бажаєте? ", 0, len(craftable))
            if idx == 0:
                return
            potion = craftable[idx - 1]
            amount = ui.ask_int("Скільки (1-10)? ", 1, 10)
            made = 0
            for _ in range(amount):
                try:
                    alchemy.craft_potion(self.player, potion)
                    made += 1
                except (NotEnoughIngredientsError, InventoryFullError) as err:
                    print(f"Зупинено: {err}")
                    break
            print(f"Зварено: {made} x {potion.name}")
        except GameError as err:
            print(f"Помилка варіння: {err}")

    # ---------- кінець дня ----------
    def sale_phase(self) -> None:
        try:
            market = shop.roll_market(self.potion_pool, self.rng)
            print("\n--- ВЕЧІР: ринок ---")
            while True:
                if self.player.potions.total_items() == 0:
                    print("Немає зілля на продаж(.")
                    return
                ui.print_potions(self.player.potions, market)
                print("1. Продати все\n2. Продати слот\n0. Завершити продаж")
                choice = ui.ask_int("Ваш вибір: ", 0, 2)
                if choice == 0:
                    return
                try:
                    if choice == 1:
                        print(f"Виручка: {shop.sell_all(self.player, market)} золота")
                    else:
                        n = ui.ask_int("Номер слота: ", 1, self.player.potions.slot_count)
                        print(f"Виручка: {shop.sell_slot(self.player, n - 1, market)} золота")
                except ItemNotFoundError as err:
                    print(f"Не вдалося продати: {err}")
        except GameError as err:
            print(f"Помилка ринку: {err}")

    def end_day(self):
        p = self.player
        self.sale_phase()
        victory = endings.check_victory(p)
        if victory:
            return victory
        try:
            paid = endings.pay_rent(p)
            print(f"Оренда сплачена: -{paid} золота. Залишилось: {p.gold}")
        except RentNotPaidError:
            return endings.eviction_ending(p)
        if p.day >= endings.MAX_DAYS:
            return endings.timeout_ending(p)
        p.day += 1
        return None
