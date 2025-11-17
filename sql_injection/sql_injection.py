# sql_injection.py
import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)

# configuração simples de um banco de dados em memória para o exemplo
def init_db():
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE usuarios (
        id INTEGER PRIMARY KEY, 
        nome TEXT NOT NULL, 
        email TEXT NOT NULL, 
        role TEXT NOT NULL
    )
    ''')
    cursor.execute("INSERT INTO usuarios (id, nome, email, role) VALUES (1, 'Gabi', 'gabi@email.com', 'admin')")
    cursor.execute("INSERT INTO usuarios (id, nome, email, role) VALUES (2, 'Edu', 'edu@email.com', 'user')")
    conn.commit()
    return conn

db_conn = init_db()

@app.route('/usuarios/<user_id>', methods=['GET'])
def get_user(user_id):
    """
    ENDPOINT VULNERÁVEL:
    Um atacante pode passar um ID como: '2 OR 1=1'
    A query se tornaria: "SELECT * FROM usuarios WHERE id = 2 OR 1=1"
    Isso retornaria TODOS os usuários do banco.
    """
    cursor = db_conn.cursor()
    
    # Vulnerabilidade: query construída por concatenação de string (f-string)
    query = f"SELECT id, nome, email, role FROM usuarios WHERE id = {user_id}"
    
    try:
        cursor.execute(query)
        user = cursor.fetchone()
        
        if user:
            return jsonify({"id": user[0], "nome": user[1], "email": user[2], "role": user[3]})
        else:
            return jsonify({"error": "Usuário não encontrado"}), 404
    except Exception as e:
        return jsonify({"error": f"Erro na query: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001)