from datetime import datetime


def test_datetime() -> None:
    now = datetime.now()
    print(f"[Datetime] Поточний час: {now.strftime('%Y-%m-%d %H:%M')}")