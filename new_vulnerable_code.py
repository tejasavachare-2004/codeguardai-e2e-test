import sqlite3
import subprocess

API_KEY = "sk_test_123456789"

def get_user(username):
    conn = sqlite3.connect("users.db")
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    return conn.execute(query).fetchall()

def run_command(user_input):
    subprocess.call(user_input, shell=True)

def process(data):
    return eval(data)