from flask import Flask, jsonify, request
from pathlib import Path

from app.services.qiii_parser import parse_qiii
from app.services.orcamento_builder import montar_orcamento

app = Flask(__name__)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@app.route("/upload/xlsx", methods=["POST"])
def upload_xlsx():
    # =========================
    # Arquivo
    # =========================
    if "file" not in request.files:
        return jsonify({"error": "Arquivo não enviado"}), 400

    file = request.files["file"]

    if not file.filename.lower().endswith(".xlsx"):
        return jsonify({"error": "Arquivo deve ser .xlsx"}), 400

    # =========================
    # CUB (vem do usuário)
    # =========================
    cub_raw = request.form.get("cub")

    if not cub_raw:
        return jsonify({"error": "CUB não informado"}), 400

    try:
        cub = float(cub_raw.replace(".", "").replace(",", "."))
    except ValueError:
        return jsonify({"error": "CUB inválido"}), 400

    # Validação mínima
    if cub < 500 or cub > 10000:
        return jsonify({"error": "CUB fora do intervalo esperado"}), 400

    # =========================
    # Salvar arquivo
    # =========================
    path = UPLOAD_DIR / file.filename
    file.save(path)

    # =========================
    # Parser Q-III
    # =========================
    qiii_data = parse_qiii(path, cub)
    print(qiii_data)

    return jsonify(qiii_data)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
