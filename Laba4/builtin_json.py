import json


def test_json() -> None:
    data = {"student": "Станіслав", "group": "22-ІСТ"}
    json_str = json.dumps(data, ensure_ascii=False)
    print(f"[JSON] Дані у форматі JSON: {json_str}")