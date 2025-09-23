from flask import Flask, request, jsonify, session, redirect
import pymysql
from flask_bcrypt import Bcrypt
from flask_cors import CORS

app = Flask(__name__)
app.secret_key = "2b6a22aab4b6d099175da1f2ed03a25b"  # Your secret key
bcrypt = Bcrypt(app)
CORS(app)  # Allow frontend (Streamlit) to access Flask API

# Connect to MySQL database
db = pymysql.connect(
    host="localhost",
    user="root",
    password=b"2005",
    database="chatbot_auth"
)
cursor = db.cursor()

# User Registration
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data['username']
    email = data['email']
    password = bcrypt.generate_password_hash(data['password']).decode('utf-8')

    try:
        query = "INSERT INTO users (username, email, password_hash) VALUES (%s, %s, %s)"
        cursor.execute(query, (username, email, password))
        db.commit()
        return jsonify({"message": "Registration successful"}), 201
    except pymysql.err.IntegrityError:
        return jsonify({"message": "Username or email already exists"}), 409

# User Login
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data['username']
    password = data['password']

    query = "SELECT username, password_hash FROM users WHERE username=%s"
    cursor.execute(query, (username,))
    user = cursor.fetchone()

    if user and bcrypt.check_password_hash(user[1], password):
        session['user'] = user[0]
        return jsonify({"message": "Login successful", "username": user[0]}), 200
    return jsonify({"message": "Invalid credentials"}), 401

# Logout
@app.route('/logout', methods=['GET'])
def logout():
    session.pop('user', None)
    return jsonify({"message": "Logged out"}), 200

# Redirect to Chatbot After Login
@app.route('/chatbot', methods=['GET'])
def chatbot():
    if 'user' in session:
        return redirect("http://localhost:8501")  # Redirect to Streamlit chatbot
    return jsonify({"message": "Unauthorized"}), 401

if __name__ == '__main__':
    app.run(debug=True)
