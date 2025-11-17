# bac_correcao.py
from flask import Flask, request, jsonify

app = Flask(__name__)

PERFIS_DB = {
    "1": {"user_id": 1, "nome": "Gabi", "email": "gabi@email.com"},
    "2": {"user_id": 2, "nome": "Edu", "email": "edu@email.com"}
}

def get_user_logado(request):
    return {"user_id": 1, "role": "user"} # Simulando Gabi (ID 1) logada

@app.route('/perfil/<perfil_id>', methods=['GET'])
def get_perfil(perfil_id):
    """
    ENDPOINT CORRIGIDO:
    Verificamos se o 'user_id' do usuário logado é o mesmo
    'user_id' do recurso que ele está tentando acessar.
    """
    
    # 1. Verifica se o usuário está autenticado
    usuario_logado = get_user_logado(request)
    if not usuario_logado:
        return jsonify({"error": "Não autenticado"}), 401

    # 2. Busca o recurso
    perfil = PERFIS_DB.get(perfil_id)
    
    if not perfil:
        return jsonify({"error": "Perfil não encontrado"}), 404

    # 3. Defesa: Verificação de posse (Controle de Acesso)
    # O usuário logado só pode ver o perfil se o ID bater OU se for admin
    if perfil["user_id"] != usuario_logado["user_id"] and usuario_logado["role"] != "admin":
        return jsonify({"error": "Acesso negado"}), 403 # 403 Forbidden

    # Se a verificação passar, retorna o perfil
    return jsonify(perfil)

if __name__ == '__main__':
    app.run(debug=True, port=5004)