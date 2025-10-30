import funciones_vendedor as fV
import conexion as conex

def menu_vendedor_productos(datos_empleado: dict):
    """Menú para las funciones de Productos."""
    while True:
        print("\n--- PRODUCTOS ---")
        print("1. Consultar Stock (General)")
        print("2. Buscar Producto por Categoria")
        print("3. Buscar Producto por Proveedor")
        print("4. Volver")
        opcion = input("Seleccione una opcion: ")
        
        if opcion == '1':
            fV.vendedor_consultar_stock()
        elif opcion == '2':
            cat = input("Categoria a buscar: ")
            fV.vendedor_buscar_producto_por_categoria(cat)
        elif opcion == '3':
            try:
                id_prov = int(input("ID Proveedor: "))
                fV.vendedor_buscar_producto_por_proveedor(id_prov)
            except ValueError:
                print("Error: Ingrese un numero valido para el ID del Proveedor.")
        elif opcion == '4':
            break
        else:
            print("Error: Opcion no valida.")

def menu_vendedor_envios(datos_empleado: dict):
    """Menú para las funciones de Envíos."""
    while True:
        print("\n--- ENVIOS ---")
        print("1. Registrar Envio a Domicilio")
        print("2. Volver")
        opcion = input("Seleccione una opcion: ")
        
        if opcion == '1':
            try:
                id_fac = int(input("N° de Factura: "))
                direccion = input("Direccion de envio: ")
                fV.vendedor_registrar_envio_a_domicilio(id_fac, direccion)
            except ValueError:
                print("Error: Ingrese un numero valido para la Factura.")
        elif opcion == '2':
            break
        else:
            print("Error: Opcion no valida.")

def menu_vendedor(datos_empleado):
    conn = conex.conexion()
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM empleado WHERE idUsuario = %s"
    cursor.execute(query,(datos_empleado['id'],))
    result = cursor.fetchone()

    """Muestra el menú principal del VENDEDOR y gestiona sus submenús."""
    while True:
        print("\n" + "="*40)
        print(f"VENDEDOR {result['nombre']}")
        print("="*40)
        print("1. Productos")
        print("2. Envios")
        print("3. Servicio")
        print("4. Volver (Cerrar Sesion)")
        print("-" * 40)
        
        opcion = input("Seleccione una opcion: ")

        if opcion == '1':
            menu_vendedor_productos(datos_empleado)
        elif opcion == '2':
            menu_vendedor_envios(datos_empleado)
        elif opcion == '3':
            id_cliente = input("ID Cliente: ")
            tipo_servicio = input("Tipo de servicio (Peluqueria/Veterinario): ")
            fV.vendedor_registrar_servicio(id_cliente, tipo_servicio)
        elif opcion == '4':
            print("INFO: Sesion de Vendedor cerrada.")
            break
        else:
            print("Error: Opcion no valida.")