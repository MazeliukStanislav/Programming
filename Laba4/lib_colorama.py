from colorama import Fore, init


def test_colorama() -> None:
    init(autoreset=True)
    print(Fore.GREEN + "[Colorama] Текст зеленим кольором виведено успішно!")