import os


def test_os() -> None:
    current_dir = os.getcwd()
    print(f"[OS] Назва поточної папки: {os.path.basename(current_dir)}")