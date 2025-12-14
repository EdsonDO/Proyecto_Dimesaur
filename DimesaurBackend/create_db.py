import MySQLdb

try:
    print("Conectando a MySQL...")
    db = MySQLdb.connect(host="localhost", user="root", passwd="")
    cursor = db.cursor()
    print("Creando base de datos 'dimesaur_db'...")
    cursor.execute("CREATE DATABASE IF NOT EXISTS dimesaur_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
    print("¡Éxito! Base de datos creada o ya existente.")
    db.close()
except Exception as e:
    print(f"Error: {e}")
