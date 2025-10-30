from subMenu import *# Import de la funciónes del submenú

def mostrar_menu_gerente():
    print("\n=== MENÚ DE GERENTE ===")
    print("1. Panel General")
    print("2. Registrar Empleado")
    print("3. Productos")
    print("4. Consultas")
    print("5. Facturacion")
    print("6. Caja")
    print("7. Proveedores")
    print("8. Ventas")
    print("9. Medios de Pago")
    print("10. Configuración")
    print("0. Volver al menú principal")

def menu_gerente():
    while True:
        mostrar_menu_gerente()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            menu_panel_general()
        elif opcion == "2":
            menu_registrar_empleado()
        elif opcion == "3":
            menu_productos_gerente()
        elif opcion == "4":
            menu_consultas()
        elif opcion == "5":
            menu_facturacion()
        elif opcion == "6":
            menu_caja()
        elif opcion == "7":
            menu_proveedores()
        elif opcion == "8":
            menu_ventas()
        elif opcion == "9":
            menu_medios_de_pago()
        elif opcion == "10":
            menu_configuracion()
        elif opcion == "0":
            print("Volviendo al menú principal...\n")
            break
        else:
            print("Opción inválida. Intente de nuevo.\n")

