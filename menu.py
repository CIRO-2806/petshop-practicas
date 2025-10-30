from menuGerente import menu_gerente
from menuEmpleados import menu_empleados

def mostrar_menu():
    print("=== MENÚ PRINCIPAL ===")
    print("1. Gerente")
    print("2. Empleados")
    print("0. Salir")

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            menu_gerente()
        elif opcion == "2":
            menu_empleados()
        elif opcion == "0":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Por favor, intente de nuevo.\n")

if __name__ == "__main__":
    main()
