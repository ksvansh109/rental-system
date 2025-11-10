# backend/booking_ops.py
from db_connection import get_connection

def rent_vehicle(user_id, vehicle_id, start_date, end_date, payment_mode):
    conn = get_connection()
    if not conn:
        return False, "DB connection failed", None
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT status, price_per_day FROM vehicles WHERE vehicle_id=%s", (vehicle_id,))
        vehicle = cursor.fetchone()
        if not vehicle:
            return False, "Vehicle not found", None
        if vehicle[0] != "available":
            return False, "Vehicle not available", None
        from datetime import datetime
        d1 = datetime.strptime(start_date,"%Y-%m-%d")
        d2 = datetime.strptime(end_date,"%Y-%m-%d")
        days = max((d2-d1).days,1)
        total_price = days * vehicle[1]
        cursor.execute("""
            INSERT INTO bookings (vehicle_id,user_id,start_date,end_date,total_price,payment_mode,booking_status)
            VALUES (%s,%s,%s,%s,%s,%s,'booked')
        """,(vehicle_id,user_id,start_date,end_date,total_price,payment_mode))
        cursor.execute("UPDATE vehicles SET status='booked' WHERE vehicle_id=%s",(vehicle_id,))
        conn.commit()
        return True, f"Booked successfully. Total: {total_price}", cursor.lastrowid
    except Exception as e:
        print(e)
        return False,str(e),None
    finally:
        conn.close()

def view_bookings(user_id):
    conn = get_connection()
    if not conn:
        return []
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT b.booking_id, v.name, v.model, b.start_date, b.end_date, b.total_price, b.payment_mode, b.booking_status
            FROM bookings b
            JOIN vehicles v ON b.vehicle_id = v.vehicle_id
            WHERE b.user_id=%s
        """,(user_id,))
        return cursor.fetchall()
    finally:
        conn.close()

def view_all_bookings():
    conn = get_connection()
    if not conn:
        return []
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT b.booking_id, u.name as user_name, v.name as vehicle_name, v.model,
                   b.start_date, b.end_date, b.total_price, b.payment_mode, b.booking_status
            FROM bookings b
            JOIN vehicles v ON b.vehicle_id = v.vehicle_id
            JOIN users u ON b.user_id = u.user_id
        """)
        return cursor.fetchall()
    finally:
        conn.close()
