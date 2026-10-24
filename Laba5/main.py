"""Точка входу: python main.py"""
from exceptions import GameError
from game import Game


def main() -> None:
    try:
        Game().run()
    except KeyboardInterrupt:
        print("\nГру перервано гравцем.")
    except EOFError:
        print("\nВвід завершено. Вихід із гри.")
    except GameError as err:
        print(f"Критична помилка гри: {err}")
    except Exception as err:  # останній рубіж, щоб гра не падала зі стеком
        print(f"Непередбачена помилка: {err}")
    finally:
        print("Дякуємо за гру!")


if __name__ == "__main__":
    main()
