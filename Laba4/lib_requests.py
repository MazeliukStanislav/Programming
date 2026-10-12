import requests


def test_requests() -> None:
    response = requests.get("https://httpbin.org/get", timeout=5)
    print(f"[Requests] Статус відповіді сервера: {response.status_code}")