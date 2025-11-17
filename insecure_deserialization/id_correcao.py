# id_correcao.py
import json # usar JSON em vez de pickle
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/preferencias/carregar', methods=['POST'])
def carregar_prefs():
    """
    ENDPOINT CORRIGIDO:
    Usamos JSON, um formato de dados seguro.
    O 'request.get_json()' já desserializa o JSON de forma
    segura usando o módulo 'json' do Python.
    
    O 'json.loads()' apenas analisa dados (strings, números,
    listas, dicionários) e não pode executar funções ou
    instanciar classes complexas.
    """
    try:
        # Defesa: usar JSON (que o Flask já faz por padrão com get_json())
        dados = request.get_json() 

        if not dados or "preferencias" not in dados:
            return jsonify({"error": "Formato JSON inválido"}), 400

        # Processar os dados seguros
        preferencias = dados.get("preferencias")
        print(f"Preferências carregadas com segurança: {preferencias}")
        
        return jsonify({"status": "Preferências carregadas", "dados": preferencias})
        
    except Exception as e:
        return jsonify({"error": f"Erro ao carregar: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5008)