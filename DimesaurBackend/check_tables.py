import MySQLdb

try:
    print("🔌 Conectando a MySQL (dimesaur_db)...")
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="dimesaur_db")
    cursor = db.cursor()
    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()
    print("\n📋 Tablas encontradas en MySQL:")
    for table in tables:
        print(f" - {table[0]}")
    db.close()
except Exception as e:
    print(f"❌ Error: {e}")
