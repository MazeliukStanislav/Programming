import random


def test_random() -> None:
    num = random.randint(1, 100)
    print(f"[Random] Випадкове число: {num}")