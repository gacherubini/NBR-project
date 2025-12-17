from openpyxl import load_workbook
import unicodedata

wb = load_workbook(
    r"C:\Users\Administrator\Downloads\Cópia de BP Hotel Varig Vive 120525.xlsx",
    data_only=True
)
for ws in wb.worksheets:
    print("\n=== ABA:", ws.title, "===\n")

    for r in range(1, 200):
        for c in range(1, 15):
            v = ws.cell(r, c).value

            if v is None:
                continue

            txt = str(v)
            t = unicodedata.normalize("NFKD", txt).lower()

            if "4.6" in t or "area" in t or txt == 4.6:
                print(f"Linha {r} Col {c} -> {repr(v)}")
