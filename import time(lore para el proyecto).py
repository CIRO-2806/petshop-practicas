import time

# ==============================================================================
#                      SIMULACIÓN DE BASE DE DATOS Y ESTADO GLOBAL
# ==============================================================================

# Datos mínimos para simular el acceso y el estado de las facturas
SIMULACION_CREDENCIALES = {
    "cajero1": {"clave": "passcaja", "id": 100, "nombre": "Cajero Principal", "turno": "Tarde"}, 
    "vendedor1": {"clave": "passventa", "id": 200, "nombre": "Vendedor Especialista"}
}

# ==============================================================================
#                       1. FUNCIONES DEL CAJERO
# ==============================================================================

# --- Ventas ---
GLOBAL_FACTURAS = {}
ID_FACTURA_BASE = 1000 

def cajero_registrar_nueva_venta(id_empleado: int):
    """Ventas: Registra el inicio de una nueva transacción de venta."""
    global ID_FACTURA_BASE
    ID_FACTURA_BASE += 1
    
    # Simulación de registro de factura abierta con un valor inicial
    GLOBAL_FACTURAS[ID_FACTURA_BASE] = {
        "id_empleado": id_empleado,
        "total": 500.00,  # Total inicial simulado
        "estado": "ABIERTA",
        "items": []
    }
    print(f"\n[VENTAS] Iniciando Venta N° {ID_FACTURA_BASE} (Empleado ID: {id_empleado}). Total inicial: ${GLOBAL_FACTURAS[ID_FACTURA_BASE]['total']:.2f}")
    return ID_FACTURA_BASE

def cajero_aplicar_descuento(id_factura: int, porcentaje: float):
    """Ventas: Aplica un porcentaje de descuento a una venta en curso."""
    if id_factura in GLOBAL_FACTURAS:
        if GLOBAL_FACTURAS[id_factura]['estado'] == 'CERRADA':
            print(f"[ERROR] La Venta N° {id_factura} ya está cerrada. No se puede aplicar descuento.")
            return

        total_actual = GLOBAL_FACTURAS[id_factura]['total']
        total_final = total_actual * (1 - porcentaje / 100)
        GLOBAL_FACTURAS[id_factura]['total'] = round(total_final, 2)
        
        print(f"[VENTAS] Descuento de {porcentaje}% aplicado a Venta N° {id_factura}.")
        print(f"         Nuevo Total: ${GLOBAL_FACTURAS[id_factura]['total']:.2f}")
    else:
        print(f"[ERROR] Venta N° {id_factura} no encontrada.")

# --- Facturación ---

def cajero_emitir_facturacion(id_factura: int):
    """Facturación: Cierra la venta y emite el documento final (factura)."""
    if id_factura in GLOBAL_FACTURAS and GLOBAL_FACTURAS[id_factura]['estado'] == 'ABIERTA':
        GLOBAL_FACTURAS[id_factura]["estado"] = "CERRADA"
        print(f"\n[FACTURACIÓN] Factura emitida y Venta N° {id_factura} CERRADA.")
    elif id_factura in GLOBAL_FACTURAS and GLOBAL_FACTURAS[id_factura]['estado'] == 'CERRADA':
        print(f"[ERROR] Venta N° {id_factura} ya estaba cerrada.")
    else:
        print(f"[ERROR] No se puede emitir. Venta N° {id_factura} no encontrada.")

def cajero_consultar_facturas_propias(id_empleado: int):
    """Facturación: Muestra un listado de las facturas realizadas por este cajero."""
    facturas_propias = {k: v for k, v in GLOBAL_FACTURAS.items() if v["id_empleado"] == id_empleado}
    
    print(f"\n[FACTURACIÓN] Facturas registradas por Empleado ID {id_empleado}:")
    if facturas_propias:
        for id_fac, data in facturas_propias.items():
            print(f"  -> N° {id_fac} | Total: ${data['total']:.2f} | Estado: {data['estado']}")
    else:
        print("  (Aún no se han registrado facturas propias.)")

# --- Caja ---

def cajero_cierre_de_caja(id_empleado: int, turno: str):
    """Caja: Calcula el total de ventas y cierra la caja en base a el turno."""
    print(f"\n[CAJA] Realizando Cierre de Caja para el Turno: {turno} (Empleado ID: {id_empleado}).")
    # Simulación de valor obtenido de la BD/facturas cerradas en el turno
    total_turno = 1850.75 
    print(f"  El total recaudado en este turno es: ${total_turno:.2f}.")
    print("  Cierre de caja registrado.")





# ==============================================================================
#                       3. MENÚ DE CONSOLA INTEGRADO
# ==============================================================================

def iniciar_sesion(rol: str):
    """Maneja el inicio de sesión y devuelve los datos del empleado si es exitoso."""
    print("\n" + "-"*40)
    print(f"INICIO DE SESIÓN - ROL: {rol.upper()}")
    print("-" * 40)
    usuario = input("Usuario: ")
    clave = input("Contraseña: ")
    
    # Busca la credencial y el rol simulado
    if usuario in SIMULACION_CREDENCIALES and SIMULACION_CREDENCIALES[usuario]['clave'] == clave:
        datos = SIMULACION_CREDENCIALES[usuario]
        print(f"¡Bienvenido/a, {datos['nombre']}!")
        return datos
    else:
        print("Error: Credenciales inválidas.")
        return None

def menu_cajero(datos_empleado: dict):
    """Muestra el menú principal del CAJERO y gestiona sus submenús."""
    while True:
        print("\n" + "="*40)
        print(f"CAJERO: {datos_empleado['nombre']} | TURNO: {datos_empleado['turno']}")
        print("="*40)
        print("1. Ventas")
        print("2. Facturacion")
        print("3. Caja")
        print("4. Volver (Cerrar Sesion)")
        print("-" * 40)
        
        opcion = input("Seleccione una opcion: ")

        if opcion == '1':
            menu_cajero_ventas(datos_empleado)
        elif opcion == '2':
            menu_cajero_facturacion(datos_empleado)
        elif opcion == '3':
            menu_cajero_caja(datos_empleado)
        elif opcion == '4':
            print("INFO: Sesion de Cajero cerrada.")
            break
        else:
            print("Error: Opcion no valida.")



# --- Submenús del Cajero ---

def menu_cajero_ventas(datos_empleado: dict):
    """Menú para las funciones de Ventas."""
    while True:
        print("\n--- VENTAS ---")
        print("1. Registrar Nueva Venta")
        print("2. Aplicar Descuento")
        print("3. Volver")
        opcion = input("Seleccione una opcion: ")
        
        if opcion == '1':
            cajero_registrar_nueva_venta(datos_empleado['id'])
        elif opcion == '2':
            try:
                id_fac = int(input("N° de Factura: "))
                desc = float(input("Porcentaje de descuento (e.g., 10): "))
                cajero_aplicar_descuento(id_fac, desc)
            except ValueError:
                print("Error: Ingrese un numero valido para Factura y Descuento.")
        elif opcion == '3':
            break
        else:
            print("Error: Opcion no valida.")

def menu_cajero_facturacion(datos_empleado: dict):
    """Menú para las funciones de Facturación."""
    while True:
        print("\n--- FACTURACION ---")
        print("1. Emitir Facturacion (Cerrar Venta)")
        print("2. Consultar Facturas Propias")
        print("3. Volver")
        opcion = input("Seleccione una opcion: ")
        
        if opcion == '1':
            try:
                id_fac = int(input("N° de Factura a emitir/cerrar: "))
                cajero_emitir_facturacion(id_fac)
            except ValueError:
                print("Error: Ingrese un numero valido para la Factura.")
        elif opcion == '2':
            cajero_consultar_facturas_propias(datos_empleado['id'])
        elif opcion == '3':
            break
        else:
            print("Error: Opcion no valida.")

def menu_cajero_caja(datos_empleado: dict):
    """Menú para las funciones de Caja."""
    while True:
        print("\n--- CAJA ---")
        print("1. Cierre de Caja (segun el turno)")
        print("2. Volver")
        opcion = input("Seleccione una opcion: ")
        
        if opcion == '1':
            cajero_cierre_de_caja(datos_empleado['id'], datos_empleado['turno'])
        elif opcion == '2':
            break
        else:
            print("Error: Opcion no valida.")

# --- Submenús del Vendedor ---



# ==============================================================================
#                       FLUJO PRINCIPAL DE EJECUCIÓN
# ==============================================================================

def main():
    """Función principal para iniciar la aplicación."""
    while True:
        print("\n" + "="*40)
        print("PET SHOP - INICIO")
        print("="*40)
        print("1. Ingresar como CAJERO")
        print("2. Ingresar como VENDEDOR")
        print("3. Salir del Sistema")
        print("-" * 40)
        
        opcion = input("Seleccione una opcion (1-3): ")

        if opcion == '1':
            datos_cajero = iniciar_sesion("cajero")
            if datos_cajero:
                menu_cajero(datos_cajero)
        elif opcion == '2':
            datos_vendedor = iniciar_sesion("vendedor")
            if datos_vendedor:
                menu_vendedor(datos_vendedor)
        elif opcion == '3':
            print("Saliendo del sistema. ¡Hasta pronto!")
            break
        else:
            print("Error: Opcion no valida.")

if __name__ == "__main__":
    main()