import pandas as pd


def test_pandas() -> None:
    df = pd.DataFrame({"Предмет": ["Математика", "Програмування"], "Оцінка": [11, 12]})
    print(f"[Pandas] Створено DataFrame з розміром: {df.shape}")