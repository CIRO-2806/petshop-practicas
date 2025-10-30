import mysql.connector
import mysql
import menuVendedor as vendedor
import menuGerente as gerente
import menuCajero as cajero
import conexion as conex

     
def main():
    while True:
        print("Bienvenido al inicio de sesión en su petshop")
        login()
     

def login():

    while True:
        print("Login")
        nombreUsuario = input("Ingrese el nombre de usuario: ")
        if nombreUsuario == "0":
             return
        contraseña = input("Ingrese la contraseña: ")
        
        conn = conex.conexion()
        if not conn:
            print("No se pudo conectar a la base de datos")
            return
         
        try:
             cursor = conn.cursor(dictionary=True)
             query = "SELECT * FROM usuario WHERE username = %s AND contraseña = %s"
             cursor.execute(query,(nombreUsuario,contraseña))
             result = cursor.fetchone()
            
             if result:
                 idRol = result['idRol']
                 if idRol == 1:
                     gerente.menu_gerente()
                 elif idRol == 2:
                     vendedor.menu_vendedor(result)
                 elif idRol == 3:
                    cajero.menu_cajero(result)
                 else:
                     print("Rol desconocido")
             else:
                 print("Usuario o contraseña incorrectos")
                 
        except mysql.connector.Error as e:
            print("Error durante el login;",e)
        finally:
            cursor.close()
            conn.close()
         


         
def registrarEmpleado():
        try:
            conn = conex.conexion()
            while True:
                print("Registrar Empleado")
                nombreUsuario = input("Ingrese el nombre de usuario del empleado (o 0 para volver al menú principal): ")
                if nombreUsuario == "0":
                    return False
                contraseña = input("Ingrese la contraseña del empleado: ")
                
                if not conn:
                    print("No se pudo conectar a la base de datos")
                    
                try:
                    cursor = conn.cursor()
                    
                    query = "SELECT COUNT(*) FROM usuario where username = %s"
                    cursor.execute(query,(nombreUsuario,))
                    (count,) = cursor.fetchone()
                    if count > 0:
                        print("Error, ese nombre de usuario ya existe")
                        cursor.close()
                        conn.close()
                        return True                  
                    nombre = input("Ingrese el nombre del usuario: ")
                    apellido = input("Ingrese el apellido del usuario: ")
                    dni = input("Ingrese el dni del usuario: ")
                    tel = input("Ingrese el telefono del usuario: ")
                    turno = input("Ingrese el turno del usuario (M/T): ")
                    email = input("Ingrese el email del usuario: ")
                    rol = int(input("Ingrese el rol del usuario (1 - gerente / 2 - empleado): "))
                    
                    query_usu = "INSERT INTO usuario (username,contraseña,idRol) VALUES (%s,%s,%s)"
                    cursor.execute(query_usu,(nombreUsuario,contraseña,rol))
                    
                    usuario_id = cursor.lastrowid
                    
                    query_empleado = ("INSERT INTO empleado  "
                                      "(nombre,apellido,dni,telefono,turno,email,idUsuario) "
                                      "VALUES (%s,%s,%s,%s,%s,%s,%s)")
                    cursor.execute(query_empleado,(nombre,apellido,dni,tel,turno,email,usuario_id))
                    
                    conn.commit()
                    print("Empleado registrado con éxito en la base de datos ")
                    
                except mysql.connector.Error as err:
                    print("Error al registrar el empleado:", err)
                    conn.rollback()
                finally:
                    cursor.close()
                    conn.close()       
        except ValueError:
            print("Error, ingrese un campo válido")
            return
        

if __name__ == "__main__":
     main()