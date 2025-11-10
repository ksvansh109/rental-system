# backend/user_ops.py
from db_connection import get_connection
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(name, email, contact, password, id_verification, address):
    conn = get_connection()
    if not conn:
        return False, "DB connection failed"
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email=%s OR contact=%s", (email, contact))
        if cursor.fetchone():
            return False, "User already exists"
        pwd_hash = hash_password(password)
        cursor.execute("""
            INSERT INTO users (name,email,contact,password,id_verification,address)
            VALUES (%s,%s,%s,%s,%s,%s)
        """, (name,email,contact,pwd_hash,id_verification,address))
        conn.commit()
        return True, "Registered successfully"
    except Exception as e:
        print(e)
        return False, str(e)
    finally:
        conn.close()

def authenticate(identifier, password):
    conn = get_connection()
    if not conn:
        return None
    try:
        cursor = conn.cursor()
        pwd_hash = hash_password(password)
        cursor.execute("""
            SELECT user_id, name FROM users 
            WHERE (email=%s OR contact=%s) AND password=%s
        """, (identifier,identifier,pwd_hash))
        return cursor.fetchone()
    except Exception as e:
        print(e)
        return None
    finally:
        conn.close()
