"""
WARNING: This code contains intentional security vulnerabilities for testing purposes
DO NOT use in production
"""

from flask import Flask, request, render_template_string
import os
import pickle
import hashlib
import random
import subprocess
import yaml
import sqlite3

app = Flask(__name__)

# Vulnerability 1: Hardcoded credentials (CRITICAL - CVSS 9.1)
API_KEY = "sk-prod-1234567890abcdefghijklmnop"
DATABASE_PASSWORD = "admin123"
SECRET_TOKEN = "supersecrettoken12345"

# Vulnerability 2: SQL Injection (CRITICAL - CVSS 9.8)
@app.route('/user/<user_id>')
def get_user(user_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE id = '{user_id}'"
    cursor.execute(query)
    result = cursor.fetchall()
    return str(result)

# Vulnerability 3: Command Injection (CRITICAL - CVSS 9.8)
@app.route('/run')
def run_command():
    filename = request.args.get('file')
    output = os.system(f"cat {filename}")
    return f"Command executed: {output}"

# Vulnerability 4: Insecure Deserialization (CRITICAL - CVSS 9.8)
@app.route('/load', methods=['POST'])
def load_data():
    data = request.data
    obj = pickle.loads(data)
    return f"Loaded: {obj}"

# Vulnerability 5: XSS Vulnerability (HIGH - CVSS 7.5)
@app.route('/comment')
def display_comment():
    user_comment = request.args.get('comment')
    template = f"<html><body><h1>Comment: {user_comment}</h1></body></html>"
    return render_template_string(template)

# Vulnerability 6: Path Traversal (HIGH - CVSS 7.5)
@app.route('/read')
def read_file():
    filepath = request.args.get('path')
    with open(filepath, 'r') as f:
        content = f.read()
    return content

# Vulnerability 7: Weak MD5 Hashing (MEDIUM - CVSS 5.3)
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

# Vulnerability 8: Insecure Random (MEDIUM - CVSS 5.3)
@app.route('/token')
def generate_token():
    token = random.random()
    return {'token': str(token)}

# Vulnerability 9: eval() usage (CRITICAL - CVSS 9.8)
@app.route('/calculate', methods=['POST'])
def calculate():
    expression = request.json.get('expression')
    result = eval(expression)
    return {'result': result}

# Vulnerability 10: YAML Deserialization (CRITICAL - CVSS 9.8)
@app.route('/config', methods=['POST'])
def load_config():
    config_data = request.data
    config = yaml.load(config_data)
    return {'config': config}

# Vulnerability 11: Assert in production (LOW - CVSS 3.1)
@app.route('/validate')
def validate_input():
    user_input = request.args.get('data')
    assert user_input is not None, "Input required"
    return f"Valid: {user_input}"

# Vulnerability 12: Missing error handling (LOW - CVSS 3.1)
@app.route('/process')
def process_data():
    try:
        risky_operation()
    except Exception:
        pass  # Empty except - swallows all errors
    return "Processed"

# Vulnerability 13: subprocess with shell=True (CRITICAL - CVSS 9.8)
@app.route('/execute')
def execute_command():
    cmd = request.args.get('cmd')
    result = subprocess.run(cmd, shell=True, capture_output=True)
    return result.stdout.decode()

# Vulnerability 14: Weak encryption algorithm (MEDIUM - CVSS 5.3)
def encrypt_data(data):
    # Using deprecated and weak DES algorithm
    from Crypto.Cipher import DES
    key = b'8bytekey'
    cipher = DES.new(key, DES.MODE_ECB)
    return cipher.encrypt(data.encode().ljust(8))

# Helper function for demonstration
def risky_operation():
    x = undefined_variable  # Undefined variable reference
    return x * 2

# Database connection with hardcoded credentials
def connect_db():
    import mysql.connector
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=DATABASE_PASSWORD,
        database="testdb"
    )

if __name__ == '__main__':
    # Running Flask in debug mode is a security risk
    app.run(debug=True, host='0.0.0.0', port=5000)
