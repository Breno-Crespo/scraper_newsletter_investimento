from flask import Flask, jsonify
import json
import os

app = Flask(__name__)

# Caminho para o arquivo JSON
CAMINHO_ARQUIVO = "dados_investimentos_analisados.json"

@app.route("/investimentos", methods=["GET"])
def listar_investimentos():
    try:
        # Verifica se o arquivo existe
        if not os.path.exists(CAMINHO_ARQUIVO):
            return jsonify({"erro": "Arquivo de dados não encontrado."}), 404

        # Abre e lê o arquivo JSON
        with open(CAMINHO_ARQUIVO, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        # Retorna os dados como JSON
        return jsonify(dados)

    except Exception as e:
        return jsonify({"erro": str(e)}), 500


if __name__ == "__main__":
    # Executa o servidor Flask
    app.run(debug=True)

