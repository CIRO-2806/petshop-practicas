from menuCajero import menu_cajero
#from menuVendedor import menu_vendedor

def menu_empleados():
    while True:
        print("\n=== MENÚ EMPLEADOS ===")
        print("1. Cajero")
        print("2. Vendedor")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            print("\nHas seleccionado la opción CAJERO.\n")
            menu_cajero()
        elif opcion == "2":
            print("\nHas seleccionado la opción VENDEDOR.\n")
            menu_vendedor()
        elif opcion == "0":
            print("Volviendo al menú principal...")
            break
        else:
            print("Opción inválida. Por favor, intente de nuevo.")
