# backend/vehicle_ops.py
from db_connection import get_connection

def list_vehicles(vehicle_type="", location=""):
    conn = get_connection()
    if not conn:
        return []
    try:
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM vehicles WHERE status='available'"
        params = []
        if vehicle_type:
            query += " AND type=%s"
            params.append(vehicle_type)
        if location:
            query += " AND location=%s"
            params.append(location)
        cursor.execute(query, tuple(params))
        return cursor.fetchall()
    except:
        return []
    finally:
        conn.close()
