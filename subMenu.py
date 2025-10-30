from funciones_menu import *

# 1) panel general

def menu_panel_general():
    while True:
        print("\n--- PANEL GENERAL ---")
        print("1. Ver resumen")
        print("2. Ver reportes por período")
        print("0. Volver al menú de gerente")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            while True:
                print("\n--- RESUMEN ---")
                print("1. Resumen de ventas")
                print("2. Resumen de stock")
                print("3. Resumen de caja")
                print("0. Volver")

                sub_opcion = input("Seleccione una opción: ")

                if sub_opcion == "1":
                    resumen_ventas()
                elif sub_opcion == "2":
                    resumen_stock()
                elif sub_opcion == "3":
                    resumen_caja()
                elif sub_opcion == "0":
                    break
                else:
                    print("Opción inválida. Intente de nuevo.\n")

        elif opcion == "2":
            while True:
                print("\n--- REPORTES POR PERÍODO ---")
                print("1. Reporte del día")
                print("2. Reporte de la semana")
                print("3. Reporte del mes")
                print("0. Volver")

                sub_opcion = input("Seleccione una opción: ")

                if sub_opcion == "1":
                    reporte_dia()
                elif sub_opcion == "2":
                    reporte_semana()
                elif sub_opcion == "3":
                    reporte_mes()
                elif sub_opcion == "0":
                    break
                else:
                    print("Opción inválida. Intente de nuevo.\n")

        elif opcion == "0":
            print("Volviendo al menú de gerente...\n")
            break
        else:
            print("Opción inválida. Intente de nuevo.\n")

#2) registrar empleado

def menu_registrar_empleado():
    while True:
        print("\n=== GESTIÓN DE EMPLEADOS ===")
        print("1. Alta de empleado")
        print("2. Baja de empleado")
        print("3. Edición de datos de empleado")
        print("4. Ver registro de asistencia")
        print("0. Volver al menú anterior")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            alta_empleado()
        elif opcion == "2":
            baja_empleado()
        elif opcion == "3":
            editar_empleado()
        elif opcion == "4":
            ver_asistencia()
        elif opcion == "0":
            print("Volviendo al menú anterior...\n")
            break
        else:
            print("Opción inválida. Intente de nuevo.\n")

#3) productos

def menu_productos_gerente():
    while True:
        print("\n=== GESTIÓN DE PRODUCTOS ===")
        print("1. Ver lista completa de productos")
        print("2. Ver productos con stock mínimo")
        print("3. Dar de baja un producto")
        print("0. Volver al menú anterior")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            listar_productos()
        elif opcion == "2":
            ver_stock_minimo()
        elif opcion == "3":
            baja_producto()
        elif opcion == "0":
            print("Volviendo al menú del gerente...\n")
            break
        else:
            print("Opción inválida. Intente nuevamente.\n")

#4) consultas

def menu_consultas():
    while True:
        print("\n=== CONSULTAS DEL GERENTE ===")
        print("1. Lista de empleados")
        print("2. Lista de proveedores")
        print("3. Lista de productos")
        print("4. Buscar productos por categoría")
        print("5. Buscar productos por proveedor")
        print("0. Volver al menú anterior")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            listar_empleados()
        elif opcion == "2":
            listar_proveedores()
        elif opcion == "3":
            listar_productos()
        elif opcion == "4":
            buscar_por_categoria()
        elif opcion == "5":
            buscar_por_proveedor()
        elif opcion == "0":
            print("Volviendo al menú anterior...\n")
            break
        else:
            print("Opción inválida. Intente nuevamente.\n")

#5) facturacion

def menu_facturacion():
    while True:
        print("\n=== MENÚ DE FACTURACIÓN ===")
        print("1. Ver todas las facturas")
        print("2. Ver total facturado por día")
        print("3. Consultar factura")
        print("4. Ver facturas con descuentos aplicados")
        print("5. Anular factura")
        print("0. Volver al menú anterior")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ver_todas_las_facturas()
        elif opcion == "2":
            ver_total_facturado_por_dia()
        elif opcion == "3":
            sub_menu_consultar_factura()
        elif opcion == "4":
            ver_facturas_con_descuentos()
        elif opcion == "5":
            anular_factura()
        elif opcion == "0":
            print("Volviendo al menú anterior...\n")
            break
        else:
            print("Opción inválida. Intente nuevamente.\n")

#6) cajas

from funciones_menu import cierre_caja_por_turno, cierre_caja_diario

def menu_caja():
    while True:
        print("\n=== MENÚ DE CAJA ===")
        print("1. Cierre de caja por turno")
        print("2. Cierre de caja diario")
        print("0. Volver al menú anterior")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            cierre_caja_por_turno()
        elif opcion == "2":
            cierre_caja_diario()
        elif opcion == "0":
            print("Volviendo al menú anterior...\n")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

#7) proveedores

def menu_proveedores():
    while True:
        print("\n=== MENÚ DE PROVEEDORES ===")
        print("1. Registrar nuevo proveedor")
        print("2. Registrar nuevo pedido a proveedor")
        print("3. Consultar pedidos a proveedores")
        print("4. Cancelar un pedido a proveedor")
        print("5. Dar de baja a un proveedor")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == '1':
            registrar_nuevo_proveedor()
        elif opcion == '2':
            registrar_nuevo_pedido()
        elif opcion == '3':
            consultar_pedidos_proveedores()
        elif opcion == '4':
            cancelar_pedido_proveedor()
        elif opcion == '5':
            dar_de_baja_proveedor()
        elif opcion == '0':
            print("Volviendo al menú principal...\n")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

#8) ventas

def menu_ventas():
    while True:
        print("\n=== CONSULTAR VENTAS ===")
        print("1. Ver ventas por día")
        print("2. Ver ventas por turno")
        print("3. Ver ventas por empleado")
        print("4. Ver productos más vendidos")
        print("5. Ver productos menos vendidos")
        print("0. Volver")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ver_ventas_por_dia()
        elif opcion == "2":
            ver_ventas_por_turno()
        elif opcion == "3":
            ver_ventas_por_empleado()
        elif opcion == "4":
            ver_productos_mas_vendidos()
        elif opcion == "5":
            ver_productos_menos_vendidos()
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intente nuevamente.\n")

#9) medios de pago

def menu_medios_de_pago():
    while True:
        print("\n====== MENÚ DE MEDIOS DE PAGO ======")
        print("1. Gestionar medios de pago")
        print("2. Gestionar descuentos")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            gestionar_medios_de_pago()
        elif opcion == "2":
            gestionar_descuentos()
        elif opcion == "0":
            break
        else:
            print("Opción inválida.")

#10) configuracion

def menu_configuracion():
    while True:
        print("\n====== MENÚ DE CONFIGURACIÓN ======")
        print("1. Datos de la tienda")
        print("2. Parámetros del sistema")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            datos_de_la_tienda()
        elif opcion == "2":
            parametros_del_sistema()
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intente nuevamente.")





