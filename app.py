from flask import Flask, request, render_template
import mysql.connector
import bcrypt

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password'].encode('utf-8')
    
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="login_db"
    )
    
    cursor = db.cursor()
    cursor.execute("SELECT password_hash FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    
    if result and bcrypt.checkpw(password, result[0].encode('utf-8')):
        return "Login successful!"
    else:
        return "Invalid credentials!"

if __name__ == '__main__':
    app.run(debug=True)