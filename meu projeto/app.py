from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

@app.route('/')
def formulario():
    return render_template('index.html')

@app.route('/enviar', methods=['POST'])
def enviar():
    nome = request.form['nome']
    email = request.form['email']

    # Conexão com o banco de dados MySQL
    conexao = mysql.connector.connect(
        host="localhost",
        user="root",            # Substitua se o seu usuário for diferente
        password="123456",      # Substitua pela sua senha do MySQL
        database="formulario_db" # Substitua pelo nome do banco que você criou
    )

    cursor = conexao.cursor()

    # Cria a tabela se não existir
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(100),
            email VARCHAR(100)
        )
    ''')

    # Insere os dados
    cursor.execute('INSERT INTO usuarios (nome, email) VALUES (%s, %s)', (nome, email))

    conexao.commit()
    cursor.close()
    conexao.close()

    return f'Dados enviados com sucesso! Nome: {nome}, Email: {email}'

if __name__ == '__main__':
    app.run(debug=True)

