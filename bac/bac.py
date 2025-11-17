# bac.py
from flask import Flask, request, jsonify

app = Flask(__name__)

# Banco de dados simulado de perfis de usuário
PERFIS_DB = {
    "1": {"user_id": 1, "nome": "Gabi", "email": "gabi@email.com"},
    "2": {"user_id": 2, "nome": "Edu", "email": "edu@email.com"}
}

# Função simulada para "verificar o token de login"
def get_user_logado(request):
    # Em um app real, isso validaria um JWT ou SESSÃO
    # Aqui, simulamos que o usuário "Gabi" (ID 1) está logado
    return {"user_id": 1, "role": "user"} 

@app.route('/perfil/<perfil_id>', methods=['GET'])
def get_perfil(perfil_id):
    """
    ENDPOINT VULNERÁVEL:
    O usuário logado é o ID 1 (Gabi).
    Se ele tentar acessar /perfil/1, funciona.
    Se ele tentar acessar /perfil/2 (do Edu), O CÓDIGO NÃO IMPEDE.
    """
    
    # 1. Verifica se o usuário está autenticado (OK)
    usuario_logado = get_user_logado(request)
    if not usuario_logado:
        return jsonify({"error": "Não autenticado"}), 401

    # 2. Vulnerabilidade: Busca o recurso direto pelo ID...
    perfil = PERFIS_DB.get(perfil_id)
    
    # 3. ...e não verifica se o usuário logado é o DONO do recurso.
    if perfil:
        return jsonify(perfil)
    else:
        return jsonify({"error": "Perfil não encontrado"}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5003)