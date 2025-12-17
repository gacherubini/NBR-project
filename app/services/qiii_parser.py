import unicodedata
from openpyxl import load_workbook
from decimal import Decimal, ROUND_HALF_UP


def num(v):
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        try:
            return float(v.replace(".", "").replace(",", "."))
        except:
            return None
    return None


def round2(x):
    return float(Decimal(str(x)).quantize(Decimal("0.01"), ROUND_HALF_UP))


def find_row(ws, code, max_row=400, max_col=30):
    for r in range(1, max_row + 1):
        for c in range(1, max_col + 1):
            if ws.cell(r, c).value == code:
                return r
    return None


def last_number(ws, r, max_col=200):
    for c in range(max_col, 0, -1):
        v = num(ws.cell(r, c).value)
        if v is not None:
            return v
    return None

def find_row_46(ws, max_row=400, max_col=30):
    for r in range(1, max_row + 1):
        for c in range(1, max_col + 1):
            v = ws.cell(r, c).value
            if isinstance(v, str) and v.strip().startswith("4.6"):
                return r
    return None


def extract_area_from_row(ws, r_start, max_row=400, max_col=40):
    """
    Extrai a Área Equivalente Global associada à unidade M2
    """
    for r in range(r_start, min(r_start + 10, max_row)):
        for c in range(1, max_col):
            v = num(ws.cell(r, c).value)
            u = ws.cell(r, c + 1).value

            if v is not None and isinstance(u, str):
                ut = u.strip().lower()
                if ut in ("m2", "m²"):
                    return v
    return None





def parse_qiii(file, cub_usuario):
    """
    cub_usuario: float -> CUB (R$/m²) informado pelo usuário
    """
    wb = load_workbook(file, data_only=True)

    res = {
        "cub": cub_usuario,                 # vem do usuário
        "area_equivalente_global": None,    # vem do Q-III
        "custo_basico_global": None,        # calculado
        "parcelas_adicionais": {}
    }

    mapa_6 = {
        "6.1.1": "fundacoes",
        "6.1.2": "elevadores",
        "6.1.3": "bombas_recalque",
        "6.1.5": "ventilacao_exaustao",
        "6.2.1": "urbanizacao",
        "6.2.2": "recreacao",
        "6.2.3": "ajardinamento",
        "6.2.4": "instalacao_condominio",
    }

    for ws in wb.worksheets:
        # =========================
        # ITEM 4.6 — Área Equivalente Global (MERGE-SAFE)
        # =========================
        if res["area_equivalente_global"] is None:
            r46 = find_row_46(ws)
            if r46:
                res["area_equivalente_global"] = extract_area_from_row(ws, r46)



        # =========================
        # ITEM 6 — Parcelas adicionais
        # =========================
        for code, key in mapa_6.items():
            r = find_row(ws, code)
            if r:
                v = last_number(ws, r)
                if v is not None:
                    res["parcelas_adicionais"][key] = v

        # =========================
        # ITEM 5 — Cálculo obrigatório NBR 12721
        # =========================
        if res["cub"] and res["area_equivalente_global"]:
            res["custo_basico_global"] = round2(
                res["cub"] * res["area_equivalente_global"]
            )

    return res
