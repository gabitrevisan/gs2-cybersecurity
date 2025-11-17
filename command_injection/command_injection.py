# command_injection.py
import os
import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/diagnostico/ping', methods=['POST'])
def ping_host():
    """
    ENDPOINT VULNERÁVEL:
    O usuário deve enviar um JSON: {"host": "google.com"}
    
    Um atacante pode enviar: 
    {"host": "google.com; cat /etc/passwd"}
    
    O comando executado no shell será:
    "ping -c 3 google.com; cat /etc/passwd"
    E o output do /etc/passwd será retornado.
    """
    dados = request.get_json()
    hostname = dados.get('host')

    if not hostname:
        return jsonify({"error": "Host é obrigatório"}), 400

    # Vulnerabilidade: Execução de shell com entrada do usuário
    # os.system(f"ping -c 3 {hostname}") # outra forma vulnerável
    
    # essa forma com shell=True é vulnerável
    resultado = subprocess.run(
        f"ping -c 3 {hostname}", 
        shell=True, 
        capture_output=True, 
        text=True
    )

    return jsonify({"output": resultado.stdout, "error": resultado.stderr})

if __name__ == '__main__':
    app.run(debug=True, port=5005)