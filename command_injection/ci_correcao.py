# ci_correcao.py
import subprocess
from flask import Flask, request, jsonify
import re # para sanitização

app = Flask(__name__)

# Defesa: sanitização rigorosa da entrada
def is_safe_hostname(hostname):
    # Permite apenas caracteres alfanuméricos, hífens e pontos.
    # Impede caracteres como ; & | ` $ ( )
    if re.match(r'^[a-zA-Z0-9.-]+$', hostname):
        return True
    return False

@app.route('/diagnostico/ping', methods=['POST'])
def ping_host():
    """
    ENDPOINT CORRIGIDO:
    1. A entrada é rigorosamente sanitizada.
    2. Usamos subprocess.run() SEM shell=True, passando os
       argumentos como uma LISTA.
    
    Se um atacante enviar "google.com; cat /etc/passwd", 
    a sanitização falha (Passo 1).
    
    Se a sanitização fosse mais fraca, o Passo 2 trataria 
    "google.com; cat /etc/passwd" como UM ÚNICO NOME de host 
    inválido, e o comando 'ping' falharia com segurança.
    """
    dados = request.get_json()
    hostname = dados.get('host')

    if not hostname:
        return jsonify({"error": "Host é obrigatório"}), 400

    # Defesa 1: Sanitizar entradas rigorosamente 
    if not is_safe_hostname(hostname):
        return jsonify({"error": "Formato de host inválido"}), 400

    # Defesa 2: Evitar shell=True e usar lista de argumentos
    try:
        resultado = subprocess.run(
            ["ping", "-c", "3", hostname],  # Argumentos como lista
            shell=False,                    # shell=False é o padrão
            capture_output=True, 
            text=True,
            check=True                      # Lança exceção se o ping falhar
        )
        return jsonify({"output": resultado.stdout})
    
    except subprocess.CalledProcessError as e:
        return jsonify({"error": f"Comando falhou: {e.stderr}"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5006)