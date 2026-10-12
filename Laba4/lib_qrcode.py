import qrcode


def test_qrcode() -> None:
    img = qrcode.make("https://github.com")
    print(f"[QR Code] Створено QR-код об'єкта типу: {type(img)}")