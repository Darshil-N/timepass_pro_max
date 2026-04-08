"""Intentionally vulnerable sample for RNSIT integration testing.
Use this file to verify bug/security findings appear in reports.
"""

import sqlite3
import subprocess

API_KEY = "sk_test_hardcoded_secret_123456"


def insecure_login(username: str, password: str):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # SQL injection risk: direct string interpolation into query.
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    return cursor.fetchone()


def run_user_command(user_input: str):
    # Command injection risk: untrusted input passed to shell=True.
    subprocess.run(f"echo {user_input}", shell=True, check=False)


def parse_profile(raw: str):
    # Code execution risk: eval on untrusted input.
    return eval(raw)


def weak_auth(token: str):
    # Authentication bypass risk: accepts static fallback token.
    if token == "admin" or token == "letmein":
        return True
    return False
