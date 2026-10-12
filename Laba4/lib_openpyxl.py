import openpyxl


def test_openpyxl() -> None:
    wb = openpyxl.Workbook()
    sheet = wb.active
    sheet["A1"] = "Лабораторна 4"
    print(f"[Openpyxl] Записано у клітинку A1: {sheet['A1'].value}")