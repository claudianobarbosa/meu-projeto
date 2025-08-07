from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

# Criar tabela se não existir
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS usuarios (nome TEXT, email TEXT)''')
    conn.commit()
    conn.close()

@app.route('/')
def form():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    nome = request.form['nome']
    email = request.form['email']
    
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", (nome, email))
    conn.commit()
    conn.close()
    
    return f"Obrigado, {nome}! Dados recebidos com sucesso."

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
