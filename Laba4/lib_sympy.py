import sympy as sp


def test_sympy() -> None:
    x = sp.Symbol("x")
    expr = x**2 - 9
    factored = sp.factor(expr)
    print(f"[SymPy] Розкладання виразу на множники: {factored}")