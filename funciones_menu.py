# 1)panel general
import conexion as conex
import mysql.connector
import re
import datetime
from collections import Counter

def resumen_ventas():
    print("\n--RESUMEN DE VENTAS--")
    print("Ventas hoy: 12")
    print("Total ingresos: $45.800\n")

def resumen_stock():
    print("\n--RESUMEN DE STOCK--")
    print("Total productos en stock: 235")
    print("Productos con bajo stock: 5\n")

def resumen_caja():
    print("\n--RESUMEN DE CAJA--")
    print("Dinero actual en caja: $45.800")
    print("Último cierre: 2025-09-28\n")

# reportes por periodos

def reporte_dia():
    print("\n-- REPORTE DEL DÍA --")
    print("Ventas: 12")
    print("Ingresos: $45.800")
    print("Top productos: Alimento balanceado, Juguete para perro\n")

def reporte_semana():
    print("\n-- REPORTE DE LA SEMANA --")
    print("Ventas: 79")
    print("Ingresos: $286.500")
    print("Top productos: Pipeta antipulgas, Juguete gato, Alimento premium\n")

def reporte_mes():
    print("\n-- REPORTE DEL MES --")
    print("Ventas: 322")
    print("Ingresos: $1.218.500")
    print("Top productos: Arena sanitaria, Correa retráctil, Collar LED\n")

#2) registrar empleados

def alta_empleado():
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
""" 
def alta_empleado():
    print("\n--- ALTA DE EMPLEADO ---")

    # Datos personales
    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    edad = input("Edad: ")
    fecha_nacimiento = input("Fecha de nacimiento (YYYY-MM-DD): ")
    dni = input("DNI: ")
    domicilio = input("Domicilio: ")
    email = input("Email: ")

    # Asignar rol con validación
    while True:
        print("\nSeleccione el rol del empleado:")
        print("1. Cajero")
        print("2. Vendedor")
        rol_opcion = input("Rol: ")

        if rol_opcion == "1":
            rol = "Cajero"
            break
        elif rol_opcion == "2":
            rol = "Vendedor"
            break
        else:
            print("Rol inválido. Intente nuevamente.")

    # Asignar turno con validación
    while True:
        print("\nSeleccione el turno del empleado:")
        print("1. Mañana (8 a 14)")
        print("2. Tarde (14 a 20)")
        turno_opcion = input("Turno: ")

        if turno_opcion == "1":
            turno = "Mañana (8 a 14)"
            break
        elif turno_opcion == "2":
            turno = "Tarde (14 a 20)"
            break
        else:
            print("Turno inválido. Intente nuevamente.")

    # Usuario y contraseña
    usuario = input("\nAsignar nombre de usuario: ")
    contraseña = input("Asignar contraseña: ")

    # Resumen final antes de confirmar
    print("\n--- RESUMEN DE DATOS INGRESADOS ---")
    print(f"Nombre completo : {nombre} {apellido}")
    print(f"Edad            : {edad}")
    print(f"Fecha nacimiento: {fecha_nacimiento}")
    print(f"DNI             : {dni}")
    print(f"Domicilio       : {domicilio}")
    print(f"Email           : {email}")
    print(f"Rol asignado    : {rol}")
    print(f"Turno asignado  : {turno}")
    print(f"Usuario         : {usuario}")

    confirmar = input("\n¿Desea confirmar el alta del empleado? (s/n): ").lower()

    if confirmar == "s":
        print(f"\n Empleado {nombre} {apellido} registrado correctamente.\n")
        # (Futuro: aquí se podría guardar en base de datos o archivo)
    else:
        print("\n Alta de empleado cancelada por el usuario.\n")
"""
def baja_empleado():
    print("\n--- BAJA DE EMPLEADO ---")
    dni = input("Ingrese el DNI del empleado a eliminar: ")

    confirmar = input(f"¿Está seguro que desea eliminar al empleado con DNI {dni}? (s/n): ").lower()

    if confirmar == "s":
        print(f"\n Empleado con DNI {dni} eliminado correctamente.\n")
        # (Futuro: eliminar de la base de datos o lista)
    else:
        print("\n Operación cancelada.\n")


def editar_empleado():
    print("\n--- EDICIÓN DE DATOS DE EMPLEADO ---")
    dni = input("Ingrese el DNI del empleado a editar: ")

    while True:
        print("\nSeleccione qué dato desea editar:")
        print("1. Nombre")
        print("2. Apellido")
        print("3. Edad")
        print("4. Fecha de nacimiento")
        print("5. Domicilio")
        print("6. Email")
        print("7. Contraseña")
        print("0. Finalizar edición")

        opcion = input("Opción: ")

        if opcion == "1":
            nuevo = input("Nuevo nombre: ")
            print("Nombre actualizado.")
        elif opcion == "2":
            nuevo = input("Nuevo apellido: ")
            print("Apellido actualizado.")
        elif opcion == "3":
            nuevo = input("Nueva edad: ")
            print("Edad actualizada.")
        elif opcion == "4":
            nuevo = input("Nueva fecha de nacimiento (DD-MM-YYYY): ")
            print("Fecha de nacimiento actualizada.")
        elif opcion == "5":
            nuevo = input("Nuevo domicilio: ")
            print("Domicilio actualizado.")
        elif opcion == "6":
            nuevo = input("Nuevo email: ")
            print("Email actualizado.")
        elif opcion == "7":
            nuevo = input("Nueva contraseña: ")
            print("Contraseña actualizada.")
        elif opcion == "0":
            print("Finalizando edición...\n")
            break
        else:
            print("Opción inválida. Intente nuevamente.")


def ver_asistencia():
    print("\n--- REGISTRO DE ASISTENCIA ---")
    print("1. Ver asistencia por DNI")
    print("2. Ver asistencia por fecha")
    print("0. Volver")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        dni = input("Ingrese el DNI del empleado: ")
        print(f"\nAsistencia del empleado DNI {dni}:")
        print("2025-09-26 - Presente")
        print("2025-09-27 - Presente")
        print("2025-09-28 - Ausente\n")
    elif opcion == "2":
        fecha = input("Ingrese la fecha (YYYY-MM-DD): ")
        print(f"\nAsistencia del día {fecha}:")
        print("DNI 30111222 - Presente")
        print("DNI 32455678 - Ausente")
        print("DNI 33669888 - Presente\n")
    elif opcion == "0":
        print("Volviendo al menú anterior...\n")
    else:
        print("Opción inválida. Intente nuevamente.\n")

#3) productos

# Lista simulada de productos (por ahora)
productos = [
    {
        "nombre": "Alimento perro 10kg",
        "categoria": "Alimentos",
        "stock": 20,
        "stock_minimo": 5,
        "precio_costo": 8000,
        "ganancia": 30,
        "precio_final": 10400
    },
    {
        "nombre": "Shampoo para gato",
        "categoria": "Higiene",
        "stock": 3,
        "stock_minimo": 4,
        "precio_costo": 2000,
        "ganancia": 25,
        "precio_final": 2500
    },
    {
        "nombre": "Juguete con sonido",
        "categoria": "Accesorios",
        "stock": 10,
        "stock_minimo": 3,
        "precio_costo": 1000,
        "ganancia": 40,
        "precio_final": 1400
    }
]

def listar_productos():
    print("\n LISTA DE PRODUCTOS:")
    if not productos:
        print("No hay productos cargados.")
        return
    for i, p in enumerate(productos, 1):
        print(f"{i}. {p['nombre']} | Cat: {p['categoria']} | Stock: {p['stock']}")
        print(f"   Precio Costo: ${p['precio_costo']} | Ganancia: {p['ganancia']}% | Precio Final: ${p['precio_final']}")
    print("")


def ver_stock_minimo():
    print("\n PRODUCTOS CON STOCK MÍNIMO:")
    encontrados = False
    for p in productos:
        if p['stock'] <= p['stock_minimo']:
            print(f"- {p['nombre']} | Stock: {p['stock']} (Mínimo: {p['stock_minimo']})")
            encontrados = True
    if not encontrados:
        print("Todos los productos tienen stock suficiente.")
    print("")


def baja_producto():
    print("\n=== DAR DE BAJA PRODUCTO ===")
    if not productos:
        print("No hay productos cargados.")
        return

    print("\nProductos disponibles:")
    for i, p in enumerate(productos, 1):
        print(f"{i}. {p['nombre']} - ${p['precio_final']}")

    try:
        seleccion = int(input("Seleccione el número del producto a eliminar: "))
        if 1 <= seleccion <= len(productos):
            producto = productos[seleccion - 1]
            confirmacion = input(f"¿Está seguro que desea eliminar '{producto['nombre']}'? (s/n): ").lower()
            if confirmacion == "s":
                productos.remove(producto)
                print(f"Producto '{producto['nombre']}' eliminado correctamente.\n")
            else:
                print("Baja cancelada.\n")
        else:
            print("Selección inválida.\n")
    except ValueError:
        print("Entrada no válida. Por favor ingrese un número.\n")


#4) consultas

#lista simulada de empleados

empleados = [
    {
        "nombre": "Juan",
        "apellido": "Pérez",
        "dni": "30111222",
        "rol": "Cajero",
        "turno": "Mañana (8 a 14)"
    },
    {
        "nombre": "Lucía",
        "apellido": "Gómez",
        "dni": "32455678",
        "rol": "Vendedor",
        "turno": "Tarde (14 a 20)"
    }
]
def listar_empleados():
    print("\n--- LISTA DE EMPLEADOS ---")
    if not empleados:
        print("No hay empleados registrados.\n")
        return
    for e in empleados:
        print(f"{e['nombre']} {e['apellido']} | DNI: {e['dni']} | Rol: {e['rol']} | Turno: {e['turno']}")
    print("")

#lista de productos simulados

productos = [
    {
        "nombre": "Alimento perro 10kg",
        "categoria": "Alimentos",
        "proveedor": "Distribuidora Mascotitas",
        "stock": 20,
        "stock_minimo": 5,
        "precio_costo": 8000,
        "ganancia": 30,
        "precio_final": 10400
    },
    {
        "nombre": "Shampoo para gato",
        "categoria": "Higiene",
        "proveedor": "PetClean Argentina",
        "stock": 3,
        "stock_minimo": 4,
        "precio_costo": 2000,
        "ganancia": 25,
        "precio_final": 2500
    },
    {
        "nombre": "Juguete con sonido",
        "categoria": "Accesorios",
        "proveedor": "PetToys S.A.",
        "stock": 10,
        "stock_minimo": 3,
        "precio_costo": 1000,
        "ganancia": 40,
        "precio_final": 1400
    }
]

def buscar_por_categoria():
    categorias = {
        "1": "Alimentos",
        "2": "Higiene",
        "3": "Accesorios"
    }

    print("\nSeleccione una categoría:")
    for clave, nombre in categorias.items():
        print(f"{clave}. {nombre}")

    opcion = input("Opción: ").strip()

    categoria = categorias.get(opcion)
    if not categoria:
        print("Opción inválida.\n")
        return

    print(f"\nProductos en la categoría '{categoria}':")
    encontrados = False

    for p in productos:
        if p["categoria"].lower() == categoria.lower():
            print(f"- {p['nombre']} | Stock: {p['stock']} | Precio: ${p['precio_final']}")
            encontrados = True

    if not encontrados:
        print("No se encontraron productos en esta categoría.\n")
    else:
        print("")

#lista de proveedores simulados

proveedores = [
    {"nombre": "Distribuidora Mascotitas", "email": "contacto@mascotitas.com", "telefono": "1122334455"},
    {"nombre": "PetClean Argentina", "email": "ventas@petclean.com.ar", "telefono": "1144556677"},
    {"nombre": "PetToys S.A.", "email": "info@pettoys.com", "telefono": "1133221100"}
]
def listar_proveedores():
    print("\n--- LISTA DE PROVEEDORES ---")
    if not proveedores:
        print("No hay proveedores cargados.\n")
        return
    for p in proveedores:
        print(f"- {p['nombre']} | Tel: {p['telefono']} | Email: {p['email']}")
    print("")

def buscar_por_proveedor():
    # Obtener lista única de proveedores desde los productos
    proveedores_unicos = list(set([p["proveedor"] for p in productos]))

    if not proveedores_unicos:
        print("No hay proveedores registrados en los productos.")
        return

    while True:
        print("\nSeleccione un proveedor:")
        for i, prov in enumerate(proveedores_unicos, 1):
            print(f"{i}. {prov}")
        print("0. Volver al menú anterior")

        opcion = input("Opción: ").strip()

        if opcion == "0":
            print("Volviendo al menú anterior...\n")
            break

        if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > len(proveedores_unicos):
            print("Opción inválida. Intente nuevamente.\n")
            continue

        proveedor_seleccionado = proveedores_unicos[int(opcion) - 1]

        print(f"\nProductos del proveedor '{proveedor_seleccionado}':")
        encontrados = False

        for p in productos:
            if p["proveedor"].lower() == proveedor_seleccionado.lower():
                print(f"- {p['nombre']} | Stock: {p['stock']} | Precio: ${p['precio_final']}")
                encontrados = True

        if not encontrados:
            print("No se encontraron productos de este proveedor.")

        # Preguntar si desea hacer otra búsqueda
        print("\n¿Desea buscar otro proveedor?")
        print("1. Sí")
        print("0. No (Volver al menú anterior)")
        repetir = input("Opción: ").strip()

        if repetir != "1":
            print("Volviendo al menú anterior...\n")
            break

#5) facturacion

# lista de facturas simuladas

facturas = [
    {
        "nro": 1001,
        "fecha": "2025-09-25",
        "empleado": "Juan Pérez",
        "turno": "Mañana",
        "productos": [{"nombre": "Alimento perro 10kg", "cantidad": 1, "precio_unitario": 10400}],
        "metodo_pago": "Efectivo",
        "descuento": 10,
        "total": 9360
    },
    {
        "nro": 1002,
        "fecha": "2025-09-25",
        "empleado": "Lucía Gómez",
        "turno": "Tarde",
        "productos": [{"nombre": "Juguete con sonido", "cantidad": 2, "precio_unitario": 1400}],
        "metodo_pago": "Tarjeta",
        "descuento": 0,
        "total": 2800
    },
    {
        "nro": 1003,
        "fecha": "2025-09-25",
        "empleado": "Carlos Díaz",
        "turno": "Mañana",
        "productos": [{"nombre": "Shampoo para gato", "cantidad": 1, "precio_unitario": 2500}],
        "metodo_pago": "Mercado Pago",
        "descuento": 0,
        "total": 2500
    },
    {
        "nro": 1004,
        "fecha": "2025-09-26",
        "empleado": "Juan Pérez",
        "turno": "Tarde",
        "productos": [{"nombre": "Alimento perro 10kg", "cantidad": 2, "precio_unitario": 10400}],
        "metodo_pago": "Efectivo",
        "descuento": 0,
        "total": 20800
    }
]

# lista de métodos de pago simulados

metodos_de_pago = ["Efectivo", "Tarjeta", "Mercado Pago"]

descuentos_disponibles = {
    "Descuento general": 10,
    "Descuento por cliente frecuente": 15
}

def ver_todas_las_facturas():
    print("\n--- TODAS LAS FACTURAS ---")
    if not facturas:
        print("No hay facturas registradas.")
        return

    for f in facturas:
        print(f"Factura Nº: {f['nro']} | Fecha: {f['fecha']} | Empleado: {f['empleado']} | Total: ${f['total']}")
    print("")

def buscar_factura_por_numero():
    try:
        nro = int(input("Ingrese el número de factura: "))
    except ValueError:
        print("Número inválido.")
        return

    for f in facturas:
        if f["nro"] == nro:
            print(f"\n--- DETALLE DE FACTURA Nº {f['nro']} ---")
            print(f"Fecha: {f['fecha']}")
            print(f"Empleado: {f['empleado']} (Turno {f['turno']})")
            print(f"Método de pago: {f['metodo_pago']}")
            print("Productos:")
            for p in f["productos"]:
                print(f" - {p['nombre']} x{p['cantidad']} = ${p['precio_unitario'] * p['cantidad']}")
            print(f"Descuento aplicado: {f['descuento']}%")
            print(f"Total final: ${f['total']}\n")
            return

    print("Factura no encontrada.\n")

def buscar_facturas_por_fecha():
    fecha = input("Ingrese la fecha (YYYY-MM-DD): ")
    encontrados = False
    print(f"\nFacturas del día {fecha}:")
    for f in facturas:
        if f["fecha"] == fecha:
            print(f"- Factura Nº {f['nro']} | Empleado: {f['empleado']} | Total: ${f['total']}")
            encontrados = True
    if not encontrados:
        print("No se encontraron facturas para esa fecha.\n")

def buscar_facturas_por_empleado():
    while True:
        empleados = list({f["empleado"] for f in facturas})
        empleados.sort()

        print("Seleccione un empleado para ver sus facturas:")
        for idx, nombre in enumerate(empleados, 1):
            print(f"{idx}. {nombre}")

        try:
            opcion = int(input("\nIngrese el número correspondiente al empleado: "))
            if opcion < 1 or opcion > len(empleados):
                print("Opción inválida.\n")
                continue
        except ValueError:
            print("Entrada no válida.\n")
            continue

        empleado_seleccionado = empleados[opcion - 1]
        encontrados = False

        print(f"\nFacturas registradas por '{empleado_seleccionado}':")
        for f in facturas:
            if f["empleado"] == empleado_seleccionado:
                print(f"- Factura Nº {f['nro']} | Fecha: {f['fecha']} | Total: ${f['total']}")
                encontrados = True

        if not encontrados:
            print("No se encontraron facturas de ese empleado.\n")

        repetir = input("\n¿Desea realizar otra búsqueda? (s/n): ").lower()
        if repetir != "s":
            break

def buscar_facturas_por_metodo_pago():
    print("\nSeleccione el método de pago:")
    for i, metodo in enumerate(metodos_de_pago, 1):
        print(f"{i}. {metodo}")
    
    opcion = input("Opción: ")
    try:
        metodo = metodos_de_pago[int(opcion) - 1]
    except (ValueError, IndexError):
        print("Opción inválida.")
        return

    encontrados = False
    print(f"\nFacturas pagadas con {metodo}:")
    for f in facturas:
        if f["metodo_pago"].lower() == metodo.lower():
            print(f"- Factura Nº {f['nro']} | Fecha: {f['fecha']} | Total: ${f['total']}")
            encontrados = True
    if not encontrados:
        print("No se encontraron facturas con ese método de pago.\n")

def ver_facturas_con_descuentos():
    print("\nFacturas con descuentos aplicados:")
    encontrados = False
    for f in facturas:
        if f["descuento"] > 0:
            print(f"- Factura Nº {f['nro']} | Descuento: {f['descuento']}% | Total: ${f['total']}")
            encontrados = True
    if not encontrados:
        print("No hay facturas con descuentos aplicados.\n")

def ver_total_facturado_por_dia():
    fecha = input("Ingrese la fecha (YYYY-MM-DD): ")
    total = 0
    for f in facturas:
        if f["fecha"] == fecha:
            total += f["total"]
    print(f"Total facturado el {fecha}: ${total}\n")

def anular_factura():
    try:
        nro = int(input("Ingrese el número de factura a anular: "))
    except ValueError:
        print("Número inválido.")
        return

    for i, f in enumerate(facturas):
        if f["nro"] == nro:
            confirmacion = input(f"¿Está seguro que desea anular la factura Nº {nro}? (s/n): ").lower()
            if confirmacion == "s":
                facturas.pop(i)
                print(f"Factura Nº {nro} anulada correctamente.\n")
            else:
                print("Anulación cancelada.\n")
            return

    print("Factura no encontrada.\n")

def sub_menu_consultar_factura():
    while True:
        print("\n--- CONSULTAR FACTURA ---")
        print("1. Buscar por número")
        print("2. Buscar por fecha")
        print("3. Buscar por empleado")
        print("4. Buscar por método de pago")
        print("0. Volver")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            buscar_factura_por_numero()
        elif opcion == "2":
            buscar_facturas_por_fecha()
        elif opcion == "3":
            buscar_facturas_por_empleado()
        elif opcion == "4":
            buscar_facturas_por_metodo_pago()
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intente nuevamente.")

#6) cajas

def cierre_caja_por_turno():
    print("\n=== CIERRE DE CAJA POR TURNO ===")
    fecha = input("Ingrese la fecha (YYYY-MM-DD): ").strip()

    while True:
        print("\nSeleccione el turno:")
        turnos = ["Mañana", "Tarde"]
        for i, t in enumerate(turnos, 1):
            print(f"{i}. {t}")
        print("0. Volver")

        try:
            opcion = int(input("Opción: "))
            if opcion == 0:
                print("Volviendo al menú anterior...\n")
                break
            elif opcion in [1, 2]:
                turno = turnos[opcion - 1]
                total = sum(
                    f["total"] for f in facturas
                    if f["fecha"] == fecha and f["turno"].lower() == turno.lower()
                )
                print(f"\nTotal facturado en el turno {turno} del {fecha}: ${total}")

                # Preguntar si desea realizar otra consulta
                repetir = input("\n¿Desea realizar otra consulta? (s/n): ").strip().lower()
                if repetir != 's':
                    print("Saliendo del cierre de caja por turno...\n")
                    break
            else:
                print("Opción inválida.")
        except ValueError:
            print("Entrada no válida. Ingrese un número.")

def cierre_caja_diario():
    print("\n=== CIERRE DE CAJA DIARIO ===")
    fecha = input("Ingrese la fecha (YYYY-MM-DD): ").strip()

    total = sum(f["total"] for f in facturas if f["fecha"] == fecha)

    print(f"\nTotal facturado en el día {fecha}: ${total}")

#7) proveedores

# Listas simuladas de proveedores y pedidos

proveedores = [
    {
        "id": 1,
        "nombre": "Proveedor Alimascotas",
        "telefono": "1144556677",
        "direccion": "Av. Corrientes 1234",
        "email": "alimascotas@proveedores.com",
        "categoria": "Alimentos",
        "cuit": "30-12345678-1",
        "productos": ["Alimento perro 10kg", "Alimento gato 3kg", "Galletas para perro"],
        "activo": True
    },
    {
        "id": 2,
        "nombre": "Distribuidora HigieVet",
        "telefono": "1155667788",
        "direccion": "Calle Pasteur 567",
        "email": "higievet@distribuidores.com",
        "categoria": "Higiene",
        "cuit": "30-23456789-2",
        "productos": ["Shampoo para perro", "Shampoo para gato", "Desinfectante de jaulas"],
        "activo": True
    },
    {
        "id": 3,
        "nombre": "Accesopet Proveedores",
        "telefono": "1166778899",
        "direccion": "Boulevard Mascotas 999",
        "email": "ventas@accesopet.com",
        "categoria": "Accesorios",
        "cuit": "30-34567890-3",
        "productos": ["Collar regulable", "Juguete sonoro", "Cama para perro"],
        "activo": True
    },
    {
        "id": 4,
        "nombre": "Proveedor Inactivo SA",
        "telefono": "1177889900",
        "direccion": "Av. Cerrito 333",
        "email": "inactivo@proveedores.com",
        "categoria": "Alimentos",
        "cuit": "30-00000000-4",
        "productos": ["Alimento premium gato", "Snack dental perro"],
        "activo": False
    }
]

pedidos = []

def registrar_nuevo_proveedor():
    print("\n=== REGISTRAR NUEVO PROVEEDOR ===")

    nuevo_proveedor = {}

    nuevo_proveedor["nombre de Proveedor"] = input("Nombre del proveedor: ").strip()
    nuevo_proveedor["dueño"] = input("Nombre y apellido del dueño: ").strip()
    nuevo_proveedor["fecha_nacimiento"] = input("Fecha de nacimiento (YYYY-MM-DD): ").strip()
    nuevo_proveedor["dni"] = input("DNI del dueño: ").strip()
    nuevo_proveedor["direccion"] = input("Domicilio: ").strip()
    nuevo_proveedor["cuit"] = input("CUIT: ").strip()
    nuevo_proveedor["telefono"] = input("Teléfono: ").strip()

    categorias = {
        "1": "Accesorios",
        "2": "Higiene",
        "3": "Alimentos"
    }

    while True:
        print("\nSeleccione la categoría del proveedor:")
        for key, value in categorias.items():
            print(f"{key}. {value}")
        opcion = input("Opción: ").strip()
        if opcion in categorias:
            nuevo_proveedor["categoria"] = categorias[opcion]
            break
        else:
            print("Opción inválida. Intente de nuevo.")

    nuevo_proveedor["productos"] = []
    nuevo_proveedor["activo"] = True

    while True:
        print("\n--- DATOS INGRESADOS ---")
        for clave, valor in nuevo_proveedor.items():
            if clave != "productos":
                print(f"{clave.capitalize().replace('_', ' ')}: {valor}")

        editar = input("\n¿Desea editar algún dato? (s/n): ").lower()
        if editar == "s":
            print("\nCampos disponibles para editar:")
            campos = [k for k in nuevo_proveedor.keys() if k not in ["productos", "activo"]]
            for i, campo in enumerate(campos, 1):
                print(f"{i}. {campo.replace('_', ' ').capitalize()}")

            try:
                seleccion = int(input("Seleccione el número del campo a editar: "))
                if 1 <= seleccion <= len(campos):
                    clave = campos[seleccion - 1]
                    nuevo_valor = input(f"Nuevo valor para {clave.replace('_', ' ')}: ").strip()
                    nuevo_proveedor[clave] = nuevo_valor
                else:
                    print("Selección inválida.")
            except ValueError:
                print("Entrada no válida.")
        else:
            break

    confirmar = input("\n¿Desea confirmar el registro del proveedor? (s/n): ").lower()
    if confirmar == "s":
        nuevo_id = max([p["id"] for p in proveedores], default=0) + 1
        nuevo_proveedor["id"] = nuevo_id
        proveedores.append(nuevo_proveedor)
        print(f"\nProveedor '{nuevo_proveedor['nombre']}' registrado correctamente con ID {nuevo_id}.")
    else:
        print("\nRegistro cancelado.")

def registrar_nuevo_pedido():
    print("\n=== REGISTRAR NUEVO PEDIDO A PROVEEDOR ===")
    proveedores_activos = [p for p in proveedores if p["activo"]]

    if not proveedores_activos:
        print("No hay proveedores activos.")
        return

    print("\nSeleccione un proveedor:")
    for p in proveedores_activos:
        print(f"{p['id']}. {p['nombre']} ({p['categoria']})")

    try:
        id_prov = int(input("ID del proveedor: "))
    except ValueError:
        print("Entrada inválida.")
        return

    proveedor = next((p for p in proveedores_activos if p["id"] == id_prov), None)
    if not proveedor:
        print("Proveedor no encontrado.")
        return

    print(f"\nProveedor seleccionado: {proveedor['nombre']}")
    
    productos_pedido = []

    while True:
        print("\nSeleccione un producto para agregar al pedido:")
        for i, producto in enumerate(proveedor["productos"], 1):
            print(f"{i}. {producto}")
        print("0. Finalizar pedido")

        try:
            opcion = int(input("Opción: "))
            if opcion == 0:
                break
            elif 1 <= opcion <= len(proveedor["productos"]):
                producto_seleccionado = proveedor["productos"][opcion - 1]
                try:
                    cantidad = int(input(f"Ingrese cantidad de '{producto_seleccionado}': "))
                    if cantidad > 0:
                        productos_pedido.append({
                            "producto": producto_seleccionado,
                            "cantidad": cantidad
                        })
                        print(f"Producto '{producto_seleccionado}' agregado al pedido.")
                    else:
                        print("La cantidad debe ser mayor a cero.")
                except ValueError:
                    print("Cantidad inválida.")
            else:
                print("Opción fuera de rango.")
        except ValueError:
            print("Entrada inválida.")

    if not productos_pedido:
        print("No se agregó ningún producto. Pedido cancelado.")
        return

    nuevo_id = max([p["id"] for p in pedidos], default=0) + 1
    fecha = input("Ingrese la fecha del pedido (YYYY-MM-DD): ").strip()

    pedido = {
        "id": nuevo_id,
        "proveedor": proveedor["nombre"],
        "fecha": fecha,
        "productos": productos_pedido
    }

    pedidos.append(pedido)
    print(f"\nPedido registrado correctamente para el proveedor '{proveedor['nombre']}'.")

def consultar_pedidos_proveedores():
    print("\n=== CONSULTAR PEDIDOS A PROVEEDORES ===")
    if not pedidos:
        print("No hay pedidos registrados.")
        return

    for pedido in pedidos:
        print(f"ID: {pedido['id']} | Proveedor: {pedido['proveedor']} | Fecha: {pedido['fecha']} | Productos: {pedido['productos']}")

def cancelar_pedido_proveedor():
    print("\n=== CANCELAR PEDIDO A PROVEEDOR ===")
    if not pedidos:
        print("No hay pedidos registrados.")
        return

    for pedido in pedidos:
        print(f"ID: {pedido['id']} | Proveedor: {pedido['proveedor']} | Fecha: {pedido['fecha']} | Productos: {pedido['productos']}")

    try:
        id_cancelar = int(input("Ingrese el ID del pedido que desea cancelar: "))
    except ValueError:
        print("Entrada inválida.")
        return

    for i, pedido in enumerate(pedidos):
        if pedido["id"] == id_cancelar:
            confirmacion = input(f"¿Está seguro que desea cancelar el pedido {id_cancelar}? (s/n): ").strip().lower()
            if confirmacion == 's':
                pedidos.pop(i)
                print(f"Pedido ID {id_cancelar} cancelado correctamente.")
            else:
                print("Cancelación abortada.")
            return

    print("Pedido no encontrado.")

def dar_de_baja_proveedor():
    print("\n=== DAR DE BAJA A UN PROVEEDOR ===")
    if not proveedores:
        print("No hay proveedores registrados.")
        return

    for p in proveedores:
        estado = "Activo" if p["activo"] else "Inactivo"
        print(f"{p['id']}. {p['nombre']} ({estado})")

    try:
        id_baja = int(input("Ingrese el ID del proveedor a dar de baja: "))
    except ValueError:
        print("Entrada inválida.")
        return

    for p in proveedores:
        if p["id"] == id_baja:
            if not p["activo"]:
                print("El proveedor ya está dado de baja.")
            else:
                p["activo"] = False
                print(f"Proveedor '{p['nombre']}' dado de baja correctamente.")
            return

    print("Proveedor no encontrado.")

#8) ventas

def ver_ventas_por_dia():
    fecha = input("Ingrese la fecha (YYYY-MM-DD): ").strip()
    facturas_dia = [f for f in facturas if f["fecha"] == fecha]

    if not facturas_dia:
        print(f"\nNo hay ventas registradas para la fecha {fecha}.\n")
        return

    conteo = Counter()
    for f in facturas_dia:
        for p in f["productos"]:
            conteo[p["nombre"]] += p["cantidad"]

    print(f"\nProductos vendidos el {fecha}:")
    for nombre, cantidad in conteo.items():
        print(f"- {nombre}: {cantidad} unidades")
    print("")

def ver_ventas_por_turno():
    print("\n=== VER VENTAS POR TURNO ===")
    fecha = input("Ingrese la fecha a consultar (YYYY-MM-DD): ").strip()

    turnos_disponibles = ["Mañana", "Tarde"]
    print("\nSeleccione un turno:")
    for i, turno in enumerate(turnos_disponibles, 1):
        print(f"{i}. {turno}")

    try:
        opcion = int(input("Opción: "))
        if opcion < 1 or opcion > len(turnos_disponibles):
            print("Opción de turno inválida.")
            return
    except ValueError:
        print("Entrada no válida.")
        return

    turno_seleccionado = turnos_disponibles[opcion - 1]
    productos_vendidos = []

    for f in facturas:
        if f["fecha"] == fecha and f["turno"].lower() == turno_seleccionado.lower():
            for p in f["productos"]:
                productos_vendidos.append((p["nombre"], p["cantidad"]))

    if not productos_vendidos:
        print(f"\nNo se encontraron ventas en el turno '{turno_seleccionado}' del {fecha}.")
        return

    print(f"\nProductos vendidos en el turno '{turno_seleccionado}' del {fecha}:")
    resumen = {}
    for nombre, cantidad in productos_vendidos:
        resumen[nombre] = resumen.get(nombre, 0) + cantidad

    for producto, total in resumen.items():
        print(f"- {producto}: {total} unidades")

def ver_ventas_por_empleado():
    print("\n=== VER VENTAS POR EMPLEADO ===")

    if not empleados:
        print("No hay empleados registrados.")
        return

    # Mostrar listado de empleados con índice
    print("\nSeleccione un empleado:")
    for i, emp in enumerate(empleados, 1):
        print(f"{i}. {emp['nombre']} {emp['apellido']} | DNI: {emp['dni']}")

    try:
        opcion = int(input("Número del empleado: "))
        if opcion < 1 or opcion > len(empleados):
            print("Opción inválida.")
            return
    except ValueError:
        print("Entrada no válida.")
        return

    empleado = empleados[opcion - 1]
    nombre_empleado = f"{empleado['nombre']} {empleado['apellido']}"

    # Solicitar fecha a consultar
    fecha = input("Ingrese la fecha a consultar (YYYY-MM-DD): ").strip()

    productos_vendidos = []

    for f in facturas:
        if f["empleado"].lower() == nombre_empleado.lower() and f["fecha"] == fecha:
            for p in f["productos"]:
                productos_vendidos.append((p["nombre"], p["cantidad"]))

    if not productos_vendidos:
        print(f"\nNo se encontraron ventas de '{nombre_empleado}' en la fecha {fecha}.")
        return

    print(f"\nProductos vendidos por '{nombre_empleado}' en la fecha {fecha}:")
    resumen = {}
    for nombre, cantidad in productos_vendidos:
        resumen[nombre] = resumen.get(nombre, 0) + cantidad

    for producto, total in resumen.items():
        print(f"- {producto}: {total} unidades")

def ver_productos_mas_vendidos():
    if not facturas:
        print("No hay ventas registradas.")
        return

    conteo = Counter()
    for f in facturas:
        for p in f["productos"]:
            conteo[p["nombre"]] += p["cantidad"]

    if not conteo:
        print("No hay productos vendidos.")
        return

    productos_ordenados = conteo.most_common()

    print("\n=== PRODUCTOS MÁS VENDIDOS ===")
    for nombre, cantidad in productos_ordenados[:10]:  # Top 10
        print(f"- {nombre}: {cantidad} unidades")
    print("")

    mas_vendidos = conteo.most_common(5)
    print("\n=== PRODUCTOS MÁS VENDIDOS ===")
    for nombre, cantidad in mas_vendidos:
        print(f"- {nombre}: {cantidad} unidades")
    print("")

def ver_productos_menos_vendidos():
    if not facturas:
        print("No hay ventas registradas.")
        return

    conteo = Counter()
    for f in facturas:
        for p in f["productos"]:
            conteo[p["nombre"]] += p["cantidad"]

    if not conteo:
        print("No hay productos vendidos.")
        return

    productos_ordenados = sorted(conteo.items(), key=lambda x: x[1])

    print("\n=== PRODUCTOS MENOS VENDIDOS ===")
    for nombre, cantidad in productos_ordenados[:10]:  # Bottom 10
        print(f"- {nombre}: {cantidad} unidades")
    print("")

#9)medios de pago
medios_de_pago = ["Efectivo", "Tarjeta", "Mercado Pago"]

descuentos_bancarios = {
    "Tarjeta": {
        "Banco Nación": 10,
        "Banco Galicia": 15
    },
    "Mercado Pago": {
        "Banco BBVA": 5
    }
}

def gestionar_medios_de_pago():
    while True:
        print("\n--- GESTIÓN DE MEDIOS DE PAGO ---")
        print("1. Agregar medio de pago")
        print("2. Eliminar medio de pago")
        print("0. Volver al menú anterior")

        opcion = input("Opción: ").strip()

        if opcion == "1":
            while True:
                nuevo = input("Ingrese el nombre del nuevo medio de pago: ").strip()
                if not nuevo:
                    print("Nombre inválido. Intentar nuevamente.")
                    continue
                if nuevo in medios_de_pago:
                    print("Ese medio de pago ya existe.")
                    break

                if nuevo.lower() == "efectivo":
                    while True:
                        try:
                            descuento = float(input("Descuento en % (sin %): ").strip())
                            if descuento < 0 or descuento > 100:
                                print("El descuento debe estar entre 0 y 100. Intentar nuevamente.")
                                continue
                        except ValueError:
                            print("Descuento inválido. Intentar nuevamente.")
                            continue
                        break  # sale solo si el descuento es válido

                    while True:
                        confirmar = input(f"¿Confirmar agregar 'Efectivo' con {descuento}% de descuento? (s/n): ").strip().lower()
                        if confirmar == "s":
                            if nuevo not in medios_de_pago:
                                medios_de_pago.append(nuevo)
                            if nuevo not in descuentos_bancarios:
                                descuentos_bancarios[nuevo] = []
                            descuentos_bancarios[nuevo].append(descuento)
                            print(f"Descuento del {descuento}% agregado a 'Efectivo'.")
                            break
                        elif confirmar == "n":
                            print("Operación cancelada.")
                            break
                        else:
                            print("Entrada inválida. Intente nuevamente.")
                else:
                    while True:
                        confirmar = input(f"¿Confirmar agregar '{nuevo}'? (s/n): ").strip().lower()
                        if confirmar == "s":
                            medios_de_pago.append(nuevo)
                            print(f"Medio de pago '{nuevo}' agregado correctamente.")
                            break
                        elif confirmar == "n":
                            print("Operación cancelada.")
                            break
                        else:
                            print("Entrada inválida. Intente nuevamente.")
                break

        elif opcion == "2":
            if not medios_de_pago:
                print("No hay medios de pago registrados.")
                continue

            while True:
                print("\nSeleccione el medio de pago a eliminar:")
                for idx, mp in enumerate(medios_de_pago, start=1):
                    print(f"{idx}. {mp}")
                try:
                    seleccion = int(input("Número del medio a eliminar: "))
                    if 1 <= seleccion <= len(medios_de_pago):
                        elegido = medios_de_pago[seleccion - 1]

                        if elegido.lower() == "efectivo" and elegido in descuentos_bancarios:
                            descuentos = descuentos_bancarios[elegido]
                            if isinstance(descuentos, list) and len(descuentos) > 1:
                                print(f"\nDescuentos registrados para '{elegido}':")
                                for i, d in enumerate(descuentos, 1):
                                    print(f"{i}. {d}%")
                                try:
                                    cual = int(input("Seleccione el número del descuento a eliminar: "))
                                    if 1 <= cual <= len(descuentos):
                                        eliminado = descuentos.pop(cual - 1)
                                        print(f"Descuento de {eliminado}% eliminado correctamente.")
                                        if not descuentos:
                                            medios_de_pago.remove(elegido)
                                            descuentos_bancarios.pop(elegido, None)
                                            print(f"Ya no quedan descuentos. '{elegido}' eliminado.")
                                        break
                                    else:
                                        print("Selección fuera de rango. Intentar nuevamente.")
                                except ValueError:
                                    print("Entrada inválida. Intentar nuevamente.")
                            else:
                                while True:
                                    confirmar = input(f"¿Eliminar '{elegido}' y su descuento del {descuentos[0]}%? (s/n): ").strip().lower()
                                    if confirmar == "s":
                                        medios_de_pago.remove(elegido)
                                        descuentos_bancarios.pop(elegido, None)
                                        print(f"'{elegido}' eliminado correctamente.")
                                        break
                                    elif confirmar == "n":
                                        print("Operación cancelada.")
                                        break
                                    else:
                                        print("Entrada inválida. Intente nuevamente.")
                                break
                        else:
                            while True:
                                confirmar = input(f"¿Seguro que desea eliminar '{elegido}'? (s/n): ").strip().lower()
                                if confirmar == "s":
                                    medios_de_pago.remove(elegido)
                                    descuentos_bancarios.pop(elegido, None)
                                    print(f"'{elegido}' eliminado correctamente.")
                                    break
                                elif confirmar == "n":
                                    print("Operación cancelada.")
                                    break
                                else:
                                    print("Entrada inválida. Intente nuevamente.")
                            break
                    else:
                        print("Selección fuera de rango. Intentar nuevamente.")
                except ValueError:
                    print("Entrada inválida. Intentar nuevamente.")

        elif opcion == "0":
            break

        else:
            print("Opción inválida. Intentar nuevamente.")

        while True:
            repetir = input("\n¿Desea realizar otra operación en medios de pago? (s/n): ").strip().lower()
            if repetir == "s":
                break
            elif repetir == "n":
                return
            else:
                print("Entrada inválida. Intente nuevamente.")


def gestionar_descuentos():
    while True:
        print("\n--- GESTIÓN DE DESCUENTOS ---")
        print("1. Ver descuentos por medio de pago")
        print("2. Agregar descuento a medio de pago")
        print("3. Eliminar descuento de medio de pago")
        print("4. Ver descuentos por banco")
        print("5. Agregar descuento a banco")
        print("6. Eliminar descuento de banco")
        print("0. Volver al menú anterior")

        opcion = input("Opción: ").strip()

        if opcion == "1":
            print("\n--- DESCUENTOS POR MEDIO DE PAGO ---")
            if not descuentos_bancarios:
                print("No hay descuentos registrados.")
            else:
                for medio, descuentos in descuentos_bancarios.items():
                    print(f"\nMedio de pago: {medio}")
                    if medio.lower() == "efectivo":
                        for i, d in enumerate(descuentos, 1):
                            print(f" - Descuento {i}: {d}%")
                    else:
                        for banco, descuento in descuentos.items():
                            print(f" - {banco}: {descuento}%")

        elif opcion == "2":
            if not medios_de_pago:
                print("No hay medios de pago disponibles.")
                continue
            print("\nSeleccione el medio de pago para agregar descuento:")
            for idx, mp in enumerate(medios_de_pago, 1):
                print(f"{idx}. {mp}")
            try:
                seleccion = int(input("Número del medio: "))
                medio = medios_de_pago[seleccion - 1]

                while True:
                    confirmar = input(f"¿Agregar descuento al medio '{medio}'? (s/n): ").strip().lower()
                    if confirmar == "s":
                        break  
                    elif confirmar == "n":
                        print("Operación cancelada.")
                        break
                    else:
                        print("Entrada inválida. Intentar nuevamente.")
                else:
                    continue

                if confirmar != "s":
                    continue

                if medio.lower() == "efectivo":
                    descuento = float(input("Descuento en % (sin %): "))
                    if not (0 < descuento <= 100):
                        print("Descuento fuera de rango. Intentar nuevamente.")
                        continue
                    if medio not in descuentos_bancarios:
                        descuentos_bancarios[medio] = []
                    descuentos_bancarios[medio].append(descuento)
                    print(f"Descuento agregado: {medio} - {descuento}%")
                else:
                    banco = input("Nombre del banco: ").strip()
                    descuento = float(input("Descuento en % (sin %): "))
                    if not (0 < descuento <= 100):
                        print("Descuento fuera de rango. Intentar nuevamente.")
                        continue
                    if medio not in descuentos_bancarios:
                        descuentos_bancarios[medio] = {}
                    descuentos_bancarios[medio][banco] = descuento
                    print(f"Descuento agregado: {medio} - {banco}: {descuento}%")

            except (ValueError, IndexError):
                print("Entrada inválida. Intentar nuevamente.")

        elif opcion == "3":
            if not descuentos_bancarios:
                print("No hay descuentos registrados.")
                continue
            print("\nSeleccione el medio de pago para eliminar descuento:")
            medios = list(descuentos_bancarios.keys())
            for idx, mp in enumerate(medios, 1):
                print(f"{idx}. {mp}")
            try:
                seleccion = int(input("Número del medio: "))
                medio = medios[seleccion - 1]

                if medio.lower() == "efectivo":
                    descuentos = descuentos_bancarios[medio]
                    if not descuentos:
                        print("No hay descuentos registrados.")
                        continue
                    print(f"\nDescuentos de '{medio}':")
                    for i, d in enumerate(descuentos, 1):
                        print(f"{i}. {d}%")
                    cual = int(input("Seleccione el número del descuento a eliminar: "))
                    if 1 <= cual <= len(descuentos):
                        eliminado = descuentos.pop(cual - 1)
                        print(f"Descuento de {eliminado}% eliminado.")
                        if not descuentos:
                            descuentos_bancarios.pop(medio)
                            print(f"Ya no quedan descuentos para '{medio}'.")
                    else:
                        print("Selección fuera de rango. Intentar nuevamente.")
                else:
                    bancos = descuentos_bancarios[medio]
                    if not bancos:
                        print("No hay bancos registrados.")
                        continue
                    bancos_list = list(bancos.items())
                    for i, (banco, d) in enumerate(bancos_list, 1):
                        print(f"{i}. {banco}: {d}%")
                    cual = int(input("Seleccione el número del descuento a eliminar: "))
                    if 1 <= cual <= len(bancos_list):
                        banco = bancos_list[cual - 1][0]
                        del descuentos_bancarios[medio][banco]
                        print(f"Descuento del banco '{banco}' eliminado.")
                        if not descuentos_bancarios[medio]:
                            del descuentos_bancarios[medio]
                            print(f"Ya no quedan descuentos para '{medio}'.")
                    else:
                        print("Selección fuera de rango. Intentar nuevamente.")

            except (ValueError, IndexError):
                print("Entrada inválida. Intentar nuevamente.")

        elif opcion == "4":
            print("\n--- DESCUENTOS POR BANCO ---")
            encontrados = False
            for medio, descuentos in descuentos_bancarios.items():
                if medio.lower() == "efectivo":
                    continue
                for banco, descuento in descuentos.items():
                    print(f"{banco} ({medio}): {descuento}%")
                    encontrados = True
            if not encontrados:
                print("No hay descuentos por banco.")

        elif opcion == "5":
            print("\n--- AGREGAR DESCUENTO A BANCO ---")
            medios_validos = ["Débito", "Tarjeta"]
            print("Seleccione el medio de pago (solo 'Débito' o 'Tarjeta'):")
            for idx, mp in enumerate(medios_validos, 1):
                print(f"{idx}. {mp}")
            try:
                seleccion = int(input("Número del medio: "))
                if 1 <= seleccion <= len(medios_validos):
                    medio = medios_validos[seleccion - 1]
                else:
                    print("Selección fuera de rango. Intentar nuevamente.")
                    continue

                banco = input("Nombre del banco: ").strip()
                descuento = float(input("Descuento %: "))
                if not (0 < descuento <= 100):
                    print("Descuento fuera de rango. Intentar nuevamente.")
                    continue

                while True:
                    confirmar = input(f"¿Agregar {descuento}% de descuento al banco '{banco}' en medio '{medio}'? (s/n): ").strip().lower()
                    if confirmar == "s":
                        if medio not in descuentos_bancarios:
                            descuentos_bancarios[medio] = {}
                        descuentos_bancarios[medio][banco] = descuento
                        print("Descuento agregado.")
                        break
                    elif confirmar == "n":
                        print("Operación cancelada.")
                        break
                    else:
                        print("Entrada inválida. Intente nuevamente.")

            except (ValueError, IndexError):
                print("Entrada inválida. Intentar nuevamente.")

        elif opcion == "6":
            print("\n--- ELIMINAR DESCUENTO DE BANCO ---")
            bancos_listados = []
            for medio, bancos in descuentos_bancarios.items():
                if medio.lower() == "efectivo":
                    continue
                for banco in bancos:
                    bancos_listados.append((medio, banco))
            if not bancos_listados:
                print("No hay descuentos registrados.")
                continue
            print("Seleccione el descuento a eliminar:")
            for idx, (medio, banco) in enumerate(bancos_listados, 1):
                print(f"{idx}. {banco} ({medio})")
            try:
                seleccion = int(input("Número: "))
                medio, banco = bancos_listados[seleccion - 1]

                while True:
                    confirmar = input(f"¿Eliminar descuento de '{banco}' en '{medio}'? (s/n): ").strip().lower()
                    if confirmar == "s":
                        del descuentos_bancarios[medio][banco]
                        if not descuentos_bancarios[medio]:
                            del descuentos_bancarios[medio]
                        print("Descuento eliminado.")
                        break
                    elif confirmar == "n":
                        print("Operación cancelada.")
                        break
                    else:
                        print("Entrada inválida. Intente nuevamente.")
            except (ValueError, IndexError):
                print("Entrada inválida. Intentar nuevamente.")

        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intentar nuevamente.")

#10) configuracion

# suponer que ya al principio de tu archivo está:
# import datetime

# Datos precargados para pruebas:
# Supuesto: import datetime al inicio del archivo principal

# Datos precargados para pruebas
datos_tienda = [
    "Tienda Ejemplo",           # Nombre del establecimiento
    "Razón Social S.A.",        # Razón social
    "Juan",                      # Nombre del dueño
    "Pérez",                     # Apellido del dueño
    "1980/01/15",                # Fecha de nacimiento
    "12345678",                  # DNI
    "Calle Falsa 123",           # Dirección
    "20345678901",               # CUIT (11 dígitos)
    "contacto@tienda.com"        # Email
]

def datos_de_la_tienda():
    campos = [
        "Nombre del establecimiento",
        "Razón social",
        "Nombre del dueño",
        "Apellido del dueño",
        "Fecha de nacimiento (YYYY/MM/DD)",
        "DNI",
        "Dirección",
        "CUIT",
        "Email"
    ]

    global datos_tienda

    while True:
        print("\n====== DATOS DE LA TIENDA ======")
        print("1. Ver datos")
        print("2. Editar dato específico")
        print("3. Eliminar dato específico")
        print("0. Volver al menú anterior")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "0":
            break

        elif opcion == "1":
            print("\n--- DATOS ACTUALES DE LA TIENDA ---")
            if not datos_tienda:
                print("No hay datos cargados.")
            else:
                for i, valor in enumerate(datos_tienda):
                    print(f"{i + 1}. {campos[i]}: {valor}")

        elif opcion == "2":
            if not datos_tienda:
                print("No hay datos cargados para editar.")
                continue

            while True:
                print("\n--- EDITAR DATO ESPECÍFICO ---")
                for i, valor in enumerate(datos_tienda):
                    print(f"{i + 1}. {campos[i]}: {valor}")
                print("0. Cancelar edición")

                seleccion = input("Ingrese el número del campo que desea editar: ").strip()
                if seleccion == "0":
                    print("Edición cancelada.")
                    break
                if not seleccion.isdigit():
                    print("Selección inválida. Ingrese un número.")
                    continue
                num = int(seleccion)
                if not (1 <= num <= len(campos)):
                    print("Selección fuera de rango. Intente nuevamente.")
                    continue

                indice = num - 1
                campo = campos[indice]
                valor_actual = datos_tienda[indice]

                # Solicitar nuevo valor con validaciones
                while True:
                    nuevo_valor = input(f"Ingrese nuevo valor para '{campo}' (actual: {valor_actual}): ").strip()
                    if not nuevo_valor:
                        print("El valor no puede estar vacío. Intente de nuevo.")
                        continue

                    if campo == "Email":
                        if "@" not in nuevo_valor or "." not in nuevo_valor:
                            print("Email inválido. Intente de nuevo.")
                            continue
                    elif campo == "CUIT":
                        cuit_sin = nuevo_valor.replace("-", "")
                        if not cuit_sin.isdigit() or len(cuit_sin) != 11:
                            print("CUIT inválido. Debe tener 11 dígitos numéricos. Intente de nuevo.")
                            continue
                    elif campo == "DNI":
                        if not nuevo_valor.isdigit():
                            print("DNI inválido. Debe contener solo números. Intente de nuevo.")
                            continue
                    elif campo == "Fecha de nacimiento (YYYY/MM/DD)":
                        try:
                            datetime.datetime.strptime(nuevo_valor, "%Y/%m/%d")
                        except ValueError:
                            print("Formato de fecha inválido. Use YYYY/MM/DD. Intente de nuevo.")
                            continue

                    # Confirmación para actualizar
                    while True:
                        confirmar = input(f"¿Desea actualizar '{campo}' con '{nuevo_valor}'? (s/n): ").strip().lower()
                        if confirmar == "s":
                            datos_tienda[indice] = nuevo_valor
                            print("Campo actualizado correctamente.")
                            break
                        elif confirmar == "n":
                            print("Operación cancelada para ese campo.")
                            break
                        else:
                            print("Entrada inválida. Ingrese 's' o 'n'.")

                    break  # salir del bucle de ingreso nuevo valor

                # Luego de editar un campo, preguntar si quieren editar otro
                while True:
                    otra = input("¿Desea editar otro campo? (s/n): ").strip().lower()
                    if otra == "s":
                        # volver al menú de edición (no al principal)
                        break
                    elif otra == "n":
                        # salir de la edición
                        break
                    else:
                        print("Entrada inválida. Ingrese 's' o 'n'.")
                if otra == "n":
                    break  # salir del bucle de edición y volver al menú principal
                # si otra == "s", continuará el bucle de edición

        elif opcion == "3":
            if not datos_tienda:
                print("No hay datos para eliminar.")
                continue

            while True:
                print("\n--- ELIMINAR DATO ESPECÍFICO ---")
                for i, valor in enumerate(datos_tienda):
                    print(f"{i + 1}. {campos[i]}: {valor}")
                print("0. Cancelar eliminación")

                seleccion = input("Ingrese el número del campo que desea eliminar: ").strip()
                if seleccion == "0":
                    print("Eliminación cancelada.")
                    break
                if not seleccion.isdigit():
                    print("Selección inválida. Ingrese un número.")
                    continue
                num = int(seleccion)
                if not (1 <= num <= len(campos)):
                    print("Selección fuera de rango. Intente nuevamente.")
                    continue

                indice = num - 1
                campo = campos[indice]
                valor_eliminar = datos_tienda[indice]

                # Confirmar la eliminación
                while True:
                    confirmar = input(f"¿Está seguro de eliminar '{campo}' (valor actual: '{valor_eliminar}')? (s/n): ").strip().lower()
                    if confirmar == "s":
                        # Eliminar ese campo: lo reemplazo por cadena vacía o None, según tu lógica
                        datos_tienda[indice] = ""
                        print(f"El dato '{campo}' ha sido eliminado.")
                        break
                    elif confirmar == "n":
                        print("Operación de eliminación cancelada para ese campo.")
                        break
                    else:
                        print("Entrada inválida. Ingrese 's' o 'n'.")

                # Después de eliminar uno, preguntar si desean eliminar otro
                while True:
                    otro = input("¿Desea eliminar otro dato? (s/n): ").strip().lower()
                    if otro == "s":
                        break  # repetir el ciclo de eliminación
                    elif otro == "n":
                        break
                    else:
                        print("Entrada inválida. Ingrese 's' o 'n'.")
                if otro == "n":
                    break  # salir del bucle de eliminación y volver al menú principal
                # si otro == "s", continúa la eliminación

        else:
            print("Opción inválida. Intente nuevamente.")


def parametros_del_sistema():
    parametros = {
        "nombre_sistema": "SISTEMA CAJA LUZ",
        "tiempo_espera": 5,
        "sonido": True,
        "ayudas": True,
        "modo_mantenimiento": False
    }

    while True:
        print("\n====== PARÁMETROS DEL SISTEMA ======")
        print("1. Ver parámetros actuales")
        print("2. Cambiar nombre del sistema")
        print("3. Cambiar tiempo de espera de sesión")
        print("4. Activar/Desactivar sonido")
        print("5. Activar/Desactivar ayudas emergentes")
        print("6. Activar/Desactivar modo mantenimiento")
        print("0. Volver al menú anterior")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            print("\n--- PARÁMETROS ACTUALES ---")
            for clave, valor in parametros.items():
                print(f"{clave.replace('_', ' ').capitalize()}: {valor}")

        elif opcion == "2":
            while True:
                nuevo_nombre = input("Ingrese el nuevo nombre del sistema: ").strip()
                if not nuevo_nombre:
                    print("Nombre inválido. Intente de nuevo.")
                    continue

                confirmar = input(f"¿Confirmar cambio a '{nuevo_nombre}'? (s/n): ").strip().lower()
                if confirmar == "s":
                    parametros["nombre_sistema"] = nuevo_nombre
                    print("Nombre del sistema actualizado.")
                    break
                elif confirmar == "n":
                    print("Operación cancelada.")
                    break
                else:
                    print("Entrada inválida. Ingrese 's' o 'n'.")

        elif opcion == "3":
            while True:
                nuevo_tiempo = input("Nuevo tiempo de espera (en minutos): ").strip()
                if not nuevo_tiempo.isdigit() or int(nuevo_tiempo) <= 0:
                    print("Debe ingresar un número entero positivo. Intente de nuevo.")
                    continue

                nuevo_tiempo = int(nuevo_tiempo)
                confirmar = input(f"¿Confirmar cambio a {nuevo_tiempo} minutos? (s/n): ").strip().lower()
                if confirmar == "s":
                    parametros["tiempo_espera"] = nuevo_tiempo
                    print("Tiempo de espera actualizado.")
                    break
                elif confirmar == "n":
                    print("Operación cancelada.")
                    break
                else:
                    print("Entrada inválida. Ingrese 's' o 'n'.")

        elif opcion == "4":
            actual = parametros["sonido"]
            nuevo = not actual
            texto = "Activar" if nuevo else "Desactivar"
            while True:
                confirmar = input(f"¿{texto} sonido? (s/n): ").strip().lower()
                if confirmar == "s":
                    parametros["sonido"] = nuevo
                    print(f"Sonido {'activado' if nuevo else 'desactivado'}.")
                    break
                elif confirmar == "n":
                    print("Operación cancelada.")
                    break
                else:
                    print("Entrada inválida. Ingrese 's' o 'n'.")

        elif opcion == "5":
            actual = parametros["ayudas"]
            nuevo = not actual
            texto = "Activar" if nuevo else "Desactivar"
            while True:
                confirmar = input(f"¿{texto} ayudas emergentes? (s/n): ").strip().lower()
                if confirmar == "s":
                    parametros["ayudas"] = nuevo
                    print(f"Ayudas emergentes {'activadas' if nuevo else 'desactivadas'}.")
                    break
                elif confirmar == "n":
                    print("Operación cancelada.")
                    break
                else:
                    print("Entrada inválida. Ingrese 's' o 'n'.")

        elif opcion == "6":
            actual = parametros["modo_mantenimiento"]
            nuevo = not actual
            texto = "Activar" if nuevo else "Desactivar"
            while True:
                confirmar = input(f"¿{texto} modo mantenimiento? (s/n): ").strip().lower()
                if confirmar == "s":
                    parametros["modo_mantenimiento"] = nuevo
                    print(f"Modo mantenimiento {'activado' if nuevo else 'desactivado'}.")
                    break
                elif confirmar == "n":
                    print("Operación cancelada.")
                    break
                else:
                    print("Entrada inválida. Ingrese 's' o 'n'.")

        elif opcion == "0":
            print("Saliendo de parámetros del sistema...")
            break

        else:
            print("Opción inválida. Intente nuevamente.")
