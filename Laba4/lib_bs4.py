from bs4 import BeautifulSoup


def test_bs4() -> None:
    html_doc = "<html><body><h1>Привіт, Світ!</h1></body></html>"
    soup = BeautifulSoup(html_doc, "html.parser")
    print(f"[BeautifulSoup] Знайдено заголовок: {soup.h1.string}")