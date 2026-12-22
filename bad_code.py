
import os
import sqlite3
import subprocess
import pickle
import hashlib
import requests

# SECURITY: Hardcoded credentials
API_KEY = "sk_test_123456789abcdef"
DB_PASSWORD = "admin123"
SECRET_TOKEN = "my_super_secret_token"


# SECURITY: SQL Injection
def get_user(user_id):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE id = " + user_id
    cursor.execute(query)

    return cursor.fetchall()


# SECURITY: Command Injection
def execute_command(user_input):
    subprocess.call(user_input, shell=True)


# SECURITY: Unsafe deserialization
def load_data(data):
    return pickle.loads(data)


# SECURITY: Weak hashing algorithm
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


# SECURITY: Server-side request forgery potential
def fetch_url(url):
    return requests.get(url).text


# CODE QUALITY: No validation, no exception handling
# ARCHITECTURE: Database, business logic and external operations
# all mixed in one module.

def process_user(user_id, command, url, data):

    user = get_user(user_id)

    execute_command(command)

    result = load_data(data)

    response = fetch_url(url)

    password_hash = hash_password("password123")

    print("User:", user)
    print("Data:", result)
    print("Response:", response)
    print("Hash:", password_hash)

    return user


# CODE QUALITY: Global mutable state
users = []


def add_user(name):
    users.append(name)
    return users


# CODE QUALITY: Poor naming and unnecessary complexity
def calculate(x):
    a = 0
    for i in range(len(x)):
        if x[i] != None:
            a = a + x[i]
    return a


# SECURITY: Dangerous dynamic execution
def run_code(code):
    exec(code)


# CODE QUALITY: No input validation
def divide(a, b):
    return a / b


if __name__ == "__main__":
    print("Starting application...")
