import mysql.connector

def conexion():
     try:
         conn = mysql.connector.connect(
             host="localhost",
             user="root",
             password="",
             database="petshop"
         )
         print("Conexión exitosa a la base de datos")
         return conn
     except mysql.connector.Error as e:
         print(f"Error al conectar a la base de datos: {e}")
         return None