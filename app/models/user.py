import mysql.connector
from mysql.connector import Error

class UserModel:
    def __init__(self, host="localhost", user="root", password=""):
        self.host = host
        self.user = user
        self.password = password
        self.database = "school_db"
        self.initialize_db()

    def get_connection(self):
        try:
            return mysql.connector.connect(
                host=self.host, user=self.user, password=self.password, database=self.database
            )
        except Error:
            return None

    def initialize_db(self):
        try:
            conn = mysql.connector.connect(host=self.host, user=self.user, password=self.password)
            if conn.is_connected():
                cursor = conn.cursor()
                cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.database}")
                cursor.execute(f"USE {self.database}")
                
                # Dynamic Table Creation for the Enterprise SMS System
                tables = {
                    "students": "id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), email VARCHAR(255) UNIQUE, grade VARCHAR(50)",
                    "faculty": "id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), department VARCHAR(255), email VARCHAR(255) UNIQUE",
                    "staff": "id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), role VARCHAR(255), phone VARCHAR(50)",
                    "rooms": "id INT AUTO_INCREMENT PRIMARY KEY, room_number VARCHAR(50) UNIQUE, capacity VARCHAR(50), building VARCHAR(255)",
                    "classes": "id INT AUTO_INCREMENT PRIMARY KEY, class_name VARCHAR(255), subject VARCHAR(255), section VARCHAR(50)",
                    "users": "id INT AUTO_INCREMENT PRIMARY KEY, username VARCHAR(255) UNIQUE, role VARCHAR(50), status VARCHAR(50)"
                }
                
                for table, schema in tables.items():
                    cursor.execute(f"CREATE TABLE IF NOT EXISTS {table} ({schema})")
                
                conn.commit()
                cursor.close()
                conn.close()
        except Error as e:
            print(f"Error initializing DB: {e}")

    # --- Generic Enterprise CRUD Operations ---
    def create_record(self, table, data):
        conn = self.get_connection()
        if conn:
            cursor = conn.cursor()
            cols = ", ".join(data.keys())
            placeholders = ", ".join(["%s"] * len(data))
            try:
                cursor.execute(f"INSERT INTO {table} ({cols}) VALUES ({placeholders})", tuple(data.values()))
                conn.commit()
                return True, "Success"
            except Error as e:
                return False, str(e)
            finally:
                cursor.close()
                conn.close()
        return False, "DB Connection Failed"

    def read_records(self, table):
        conn = self.get_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute(f"SELECT * FROM {table}")
                return cursor.fetchall()
            except Error:
                return []
            finally:
                cursor.close()
                conn.close()
        return []

    def update_record(self, table, record_id, data):
        conn = self.get_connection()
        if conn:
            cursor = conn.cursor()
            set_clause = ", ".join([f"{k} = %s" for k in data.keys()])
            values = list(data.values())
            values.append(record_id)
            try:
                cursor.execute(f"UPDATE {table} SET {set_clause} WHERE id = %s", tuple(values))
                conn.commit()
                return True, "Success"
            except Error as e:
                return False, str(e)
            finally:
                cursor.close()
                conn.close()
        return False, "DB Connection Failed"

    def delete_record(self, table, record_id):
        conn = self.get_connection()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute(f"DELETE FROM {table} WHERE id = %s", (record_id,))
                conn.commit()
                return True, "Success"
            except Error as e:
                return False, str(e)
            finally:
                cursor.close()
                conn.close()
        return False, "DB Connection Failed"
