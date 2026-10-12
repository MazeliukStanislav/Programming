"""Головний модуль (точка входу) для запуску всіх демонстрацій бібліотек."""

from builtin_datetime import test_datetime
from builtin_json import test_json
from builtin_math import test_math
from builtin_os import test_os
from builtin_random import test_random
from lib_bs4 import test_bs4
from lib_colorama import test_colorama
from lib_matplotlib import test_matplotlib
from lib_numpy import test_numpy
from lib_openpyxl import test_openpyxl
from lib_pandas import test_pandas
from lib_pillow import test_pillow
from lib_qrcode import test_qrcode
from lib_requests import test_requests
from lib_sympy import test_sympy


def main() -> None:
    """Викликає функції перевірки для кожної бібліотеки."""
    print("=== ЗАПУСК ЛАБОРАТОРНОЇ РОБОТИ №4 ===")

    print("\n--- Зовнішні бібліотеки ---")
    test_requests()
    test_colorama()
    test_bs4()
    test_pillow()
    test_pandas()
    test_numpy()
    test_openpyxl()
    test_matplotlib()
    test_sympy()
    test_qrcode()

    print("\n--- Вбудовані бібліотеки ---")
    test_math()
    test_random()
    test_datetime()
    test_json()
    test_os()

    print("\n=== Усі тести успішно виконано! ===")


if __name__ == "__main__":
    main()