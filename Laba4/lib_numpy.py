import numpy as np


def test_numpy() -> None:
    arr = np.array([2, 4, 6, 8, 10])
    print(f"[NumPy] Середнє значення масиву: {arr.mean()}")