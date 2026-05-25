import mysql.connector

def connect_db():
    """Establishes connection to the XAMPP MySQL database."""
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",      # Default XAMPP username
            password="",      # Default XAMPP password is empty
            database="heliocalc_db"
        )
        return conn
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None

def register_user(name, email, password):
    """Saves a new user to the database."""
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        query = "INSERT INTO users (full_name, email, password_hash) VALUES (%s, %s, %s)"
        cursor.execute(query, (name, email, password))
        conn.commit()
        cursor.close()
        conn.close()
        print("User registered successfully!")

def check_login(email, password):
    """Verifies user credentials."""
    conn = connect_db()
    if conn:
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM users WHERE email=%s AND password_hash=%s"
        cursor.execute(query, (email, password))
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        return user
    return None

def get_all_logs():
    conn = connect_db()
    if conn:
        cursor = conn.cursor(dictionary=True)
        # Make sure you have a table named 'solar_logs' in phpMyAdmin
        cursor.execute("SELECT * FROM solar_logs")
        logs = cursor.fetchall()
        cursor.close()
        conn.close()
        return logs
    return []
def save_solar_quote(name, email, phone, city, roof_type, monthly_bill):
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        query = """
        INSERT INTO solar_quotes 
        (full_name, email, phone, city, roof_type, monthly_bill)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (name, email, phone, city, roof_type, monthly_bill))
        conn.commit()
        cursor.close()
        conn.close()
def save_order(name, email, phone, package, price):
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        query = """
        INSERT INTO solar_orders
        (full_name, email, phone, package_name, price)
        VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(query, (name, email, phone, package, price))
        conn.commit()
        cursor.close()
        conn.close()
