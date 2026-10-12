from PIL import Image


def test_pillow() -> None:
    img = Image.new("RGB", (100, 100), color="blue")
    print(f"[Pillow] Створено зображення розміром: {img.size}")