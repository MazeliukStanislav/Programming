import matplotlib.pyplot as plt


def test_matplotlib() -> None:
    fig, ax = plt.subplots()
    print(f"[Matplotlib] Графік успішно ініціалізовано: {type(fig)}")