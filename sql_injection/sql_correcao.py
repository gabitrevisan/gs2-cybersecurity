# sql_correcao.py
import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)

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
    ENDPOINT CORRIGIDO:
    Usamos consultas parametrizadas. O '?' é um placeholder.
    O driver do banco (sqlite3) trata o valor 'user_id' como DADO, 
    e não como parte do COMANDO SQL.
    """
    cursor = db_conn.cursor()
    
    # Defesa: usar "Prepared Statements" (consultas parametrizadas)
    query = "SELECT id, nome, email, role FROM usuarios WHERE id = ?"
    
    try:
        # O ID é passado como um segundo argumento (tupla)
        cursor.execute(query, (user_id,))
        user = cursor.fetchone()
        
        if user:
            return jsonify({"id": user[0], "nome": user[1], "email": user[2], "role": user[3]})
        else:
            return jsonify({"error": "Usuário não encontrado"}), 404
    except Exception as e:
        return jsonify({"error": f"Erro na query: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5002)