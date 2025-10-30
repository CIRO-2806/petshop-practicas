import sys

productos = [
    {"id": 1, "nombre": "Alimento para perro", "categoria": "Alimentos", "precio_costo": 10.00, "ganancia": 50, "precio_final": 15.00},
    {"id": 2, "nombre": "Juguete para gato", "categoria": "Juguetes", "precio_costo": 5.00, "ganancia": 100, "precio_final": 10.00},
]

facturas = [
    {"id": 1001, "id_cajero": 1, "total": 30.00, "estado": "CERRADA", "items": [{"producto_id": 1, "cantidad": 2}]},
]

ventas_abiertas = {}

proveedores = [
    {"id": 1, "nombre": "Proveedor A"},
    {"id": 2, "nombre": "Proveedor B"},
]

pedidos_proveedores = []

def calcular_precio_final(precio_costo, ganancia):
    return round(precio_costo * (1 + ganancia / 100), 2)

def confirmar_accion(mensaje):
    while True:
        confirm = input(mensaje + " (s/n): ").strip().lower()
        if confirm in ("s", "n"):
            return confirm == "s"
        print("Respuesta inválida. Por favor ingrese 's' o 'n'.")

def pedir_numero(mensaje, tipo=int, minimo=None, maximo=None):
    while True:
        valor = input(mensaje)
        try:
            if tipo == int:
                num = int(valor)
            elif tipo == float:
                num = float(valor)
            else:
                print("Tipo de dato no soportado.")
                return None
            if minimo is not None and num < minimo:
                print(f"El valor debe ser mayor o igual a {minimo}.")
                continue
            if maximo is not None and num > maximo:
                print(f"El valor debe ser menor o igual a {maximo}.")
                continue
            return num
        except ValueError:
            print("Entrada inválida. Por favor ingrese un número válido.")

def buscar_producto_por_id(producto_id):
    for prod in productos:
        if prod["id"] == producto_id:
            return prod
    return None

def mostrar_productos():
    print("\nLista de productos:")
    for prod in productos:
        print(f"ID: {prod['id']} | {prod['nombre']} | Categoria: {prod['categoria']} | Precio Costo: ${prod['precio_costo']:.2f} | Ganancia: {prod['ganancia']}% | Precio Final: ${prod['precio_final']:.2f}")

def menu_cajero(datos_empleado):
    while True:
        print("\n--- MENÚ CAJERO ---")
        print("1. Ventas")
        print("2. Facturación")
        print("3. Caja")
        print("4. Productos")
        print("5. Crear pedidos a proveedores")
        print("0. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            menu_cajero_ventas(datos_empleado)
        elif opcion == "2":
            menu_cajero_facturacion(datos_empleado)
        elif opcion == "3":
            menu_cajero_caja(datos_empleado)
        elif opcion == "4":
            menu_cajero_productos()
        elif opcion == "5":
            menu_cajero_pedidos()
        elif opcion == "0":
            print("Saliendo del menú cajero.")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

def menu_cajero_ventas(datos_empleado):
    while True:
        print("\n--- VENTAS ---")
        print("1. Registrar nueva venta")
        print("2. Aplicar descuento")
        print("0. Volver")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_nueva_venta(datos_empleado["id"])
        elif opcion == "2":
            aplicar_descuento()
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intente nuevamente.")

def registrar_nueva_venta(id_cajero):
    global facturas, ventas_abiertas
    nueva_id = (max([f["id"] for f in facturas]) + 1) if facturas else 1000
    print(f"\nRegistrando nueva venta. ID: {nueva_id}")

    items = []
    while True:
        mostrar_productos()
        prod_id = pedir_numero("Ingrese ID del producto a vender (0 para terminar): ", int, 0)
        if prod_id == 0:
            if not items:
                print("No se agregó ningún producto. Venta cancelada.")
                return
            else:
                break
        producto = buscar_producto_por_id(prod_id)
        if producto is None:
            print("Producto no encontrado. Intente nuevamente.")
            continue
        cantidad = pedir_numero("Ingrese cantidad: ", int, 1)
        items.append({"producto_id": prod_id, "cantidad": cantidad})
        print("Producto agregado a la venta.")

    total = 0
    for item in items:
        prod = buscar_producto_por_id(item["producto_id"])
        total += prod["precio_final"] * item["cantidad"]
    total = round(total, 2)

    factura = {
        "id": nueva_id,
        "id_cajero": id_cajero,
        "total": total,
        "estado": "ABIERTA",
        "items": items,
    }
    facturas.append(factura)
    ventas_abiertas[nueva_id] = factura

    print(f"Venta registrada con ID {nueva_id}. Total: ${total:.2f}")

def aplicar_descuento():
    global facturas
    id_factura = pedir_numero("Ingrese el número de factura para aplicar descuento: ", int)
    factura = next((f for f in facturas if f["id"] == id_factura), None)
    if factura is None:
        print("Factura no encontrada.")
        return
    if factura["estado"] == "CERRADA":
        print("La factura ya está cerrada. No se puede aplicar descuento.")
        return
    descuento = pedir_numero("Ingrese el porcentaje de descuento (0-100): ", float, 0, 100)
    total_actual = factura["total"]
    nuevo_total = round(total_actual * (1 - descuento / 100), 2)
    if confirmar_accion(f"¿Confirma aplicar un descuento del {descuento}%? Nuevo total: ${nuevo_total:.2f}"):
        factura["total"] = nuevo_total
        print("Descuento aplicado.")
    else:
        print("Descuento cancelado.")

def menu_cajero_facturacion(datos_empleado):
    while True:
        print("\n--- FACTURACIÓN ---")
        print("1. Emitir factura (cerrar venta)")
        print("2. Consultar facturas propias")
        print("0. Volver")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            emitir_factura()
        elif opcion == "2":
            consultar_facturas_propias(datos_empleado["id"])
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intente nuevamente.")

def emitir_factura():
    global facturas
    id_factura = pedir_numero("Ingrese el número de factura a emitir/cerrar: ", int)
    factura = next((f for f in facturas if f["id"] == id_factura), None)
    if factura is None:
        print("Factura no encontrada.")
        return
    if factura["estado"] == "CERRADA":
        print("La factura ya está cerrada.")
        return
    if confirmar_accion(f"¿Confirma cerrar y emitir la factura N° {id_factura}?"):
        factura["estado"] = "CERRADA"
        ventas_abiertas.pop(id_factura, None)
        print("Factura emitida y venta cerrada.")
    else:
        print("Acción cancelada.")

def consultar_facturas_propias(id_cajero):
    print("\nFacturas propias:")
    propias = [f for f in facturas if f["id_cajero"] == id_cajero]
    if not propias:
        print("No hay facturas registradas.")
        return
    for f in propias:
        print(f"ID: {f['id']} | Total: ${f['total']:.2f} | Estado: {f['estado']}")

def menu_cajero_caja(datos_empleado):
    while True:
        print("\n--- CAJA ---")
        print("1. Cierre de caja (según turno)")
        print("0. Volver")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            cierre_de_caja(datos_empleado)
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intente nuevamente.")

def cierre_de_caja(datos_empleado):
    id_cajero = datos_empleado["id"]
    turno = datos_empleado.get("turno", "Indefinido")
    print(f"\nCierre de caja para Cajero ID {id_cajero}, Turno: {turno}")

    # Suma totales de facturas cerradas del cajero en turno
    total_turno = sum(f["total"] for f in facturas if f["id_cajero"] == id_cajero and f["estado"] == "CERRADA")
    print(f"Total recaudado en este turno: ${total_turno:.2f}")
    print("Cierre de caja registrado.")

def menu_cajero_productos():
    while True:
        print("\n--- PRODUCTOS ---")
        print("1. Lista de productos")
        print("2. Agregar producto")
        print("3. Editar producto")
        print("4. Categorizar producto")
        print("5. Colocar precios (costo, ganancia, precio final)")
        print("0. Volver")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_productos()
        elif opcion == "2":
            agregar_producto()
        elif opcion == "3":
            editar_producto()
        elif opcion == "4":
            categorizar_producto()
        elif opcion == "5":
            colocar_precios()
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intente nuevamente.")

def agregar_producto():
    global productos
    print("\nAgregar nuevo producto.")
    while True:
        nombre = input("Nombre del producto: ").strip()
        if not nombre:
            print("El nombre no puede estar vacío.")
            continue
        break
    while True:
        categoria = input("Categoría del producto: ").strip()
        if not categoria:
            print("La categoría no puede estar vacía.")
            continue
        break
    precio_costo = pedir_numero("Precio de costo: ", float, 0)
    ganancia = pedir_numero("Porcentaje de ganancia: ", float, 0)

    precio_final = calcular_precio_final(precio_costo, ganancia)
    nuevo_id = max([p["id"] for p in productos]) + 1 if productos else 1

    producto = {
        "id": nuevo_id,
        "nombre": nombre,
        "categoria": categoria,
        "precio_costo": precio_costo,
        "ganancia": ganancia,
        "precio_final": precio_final,
    }
    productos.append(producto)
    print(f"Producto '{nombre}' agregado con ID {nuevo_id} y precio final ${precio_final:.2f}.")

def editar_producto():
    global productos
    while True:
        mostrar_productos()
        prod_id = pedir_numero("Ingrese ID del producto a editar (0 para salir): ", int, 0)
        if prod_id == 0:
            break
        producto = buscar_producto_por_id(prod_id)
        if producto is None:
            print("Producto no encontrado.")
            continue

        print(f"Editando producto ID {prod_id} - {producto['nombre']}")
        while True:
            print("Campos editables:")
            print("1. Nombre")
            print("2. Categoría")
            print("3. Precio de costo")
            print("4. Ganancia (%)")
            print("5. Volver")
            opcion = input("Seleccione campo a editar: ").strip()
            if opcion == "1":
                nuevo_nombre = input("Nuevo nombre: ").strip()
                if nuevo_nombre:
                    if confirmar_accion(f"¿Confirma cambiar nombre a '{nuevo_nombre}'?"):
                        producto["nombre"] = nuevo_nombre
                        print("Nombre actualizado.")
                else:
                    print("Nombre vacío. No se actualizó.")
            elif opcion == "2":
                nueva_categoria = input("Nueva categoría: ").strip()
                if nueva_categoria:
                    if confirmar_accion(f"¿Confirma cambiar categoría a '{nueva_categoria}'?"):
                        producto["categoria"] = nueva_categoria
                        print("Categoría actualizada.")
                else:
                    print("Categoría vacía. No se actualizó.")
            elif opcion == "3":
                nuevo_precio_costo = pedir_numero("Nuevo precio de costo: ", float, 0)
                if confirmar_accion(f"¿Confirma cambiar precio de costo a ${nuevo_precio_costo:.2f}?"):
                    producto["precio_costo"] = nuevo_precio_costo
                    
                    producto["precio_final"] = calcular_precio_final(producto["precio_costo"], producto["ganancia"])
                    print("Precio de costo y precio final actualizados.")
            elif opcion == "4":
                nueva_ganancia = pedir_numero("Nueva ganancia (%): ", float, 0)
                if confirmar_accion(f"¿Confirma cambiar ganancia a {nueva_ganancia}%?"):
                    producto["ganancia"] = nueva_ganancia
                    
                    producto["precio_final"] = calcular_precio_final(producto["precio_costo"], producto["ganancia"])
                    print("Ganancia y precio final actualizados.")
            elif opcion == "5":
                break
            else:
                print("Opción inválida.")

            if not confirmar_accion("¿Desea seguir editando este producto?"):
                break

def categorizar_producto():
    global productos
    while True:
        mostrar_productos()
        prod_id = pedir_numero("Ingrese ID del producto para cambiar categoría (0 para salir): ", int, 0)
        if prod_id == 0:
            break
        producto = buscar_producto_por_id(prod_id)
        if producto is None:
            print("Producto no encontrado.")
            continue
        nueva_categoria = input("Nueva categoría: ").strip()
        if not nueva_categoria:
            print("Categoría vacía. No se actualizó.")
            continue
        if confirmar_accion(f"¿Confirma cambiar categoría a '{nueva_categoria}'?"):
            producto["categoria"] = nueva_categoria
            print("Categoría actualizada.")

def colocar_precios():
    global productos
    while True:
        mostrar_productos()
        prod_id = pedir_numero("Ingrese ID del producto para cambiar precios (0 para salir): ", int, 0)
        if prod_id == 0:
            break
        producto = buscar_producto_por_id(prod_id)
        if producto is None:
            print("Producto no encontrado.")
            continue
        precio_costo = pedir_numero("Nuevo precio de costo: ", float, 0)
        ganancia = pedir_numero("Nuevo porcentaje de ganancia: ", float, 0)
        if confirmar_accion(f"¿Confirma actualizar precio costo a ${precio_costo:.2f} y ganancia a {ganancia}%?"):
            producto["precio_costo"] = precio_costo
            producto["ganancia"] = ganancia
            producto["precio_final"] = calcular_precio_final(precio_costo, ganancia)
            print("Precios actualizados.")

def menu_cajero_pedidos():
    while True:
        print("\n--- PEDIDOS A PROVEEDORES ---")
        print("1. Crear nuevo pedido")
        print("2. Consultar pedidos")
        print("0. Volver")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            crear_pedido()
        elif opcion == "2":
            consultar_pedidos()
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intente nuevamente.")

def crear_pedido():
    global pedidos_proveedores
    print("\nCrear nuevo pedido a proveedor.")
    while True:
        print("Lista de proveedores:")
        for p in proveedores:
            print(f"{p['id']}. {p['nombre']}")
        id_proveedor = pedir_numero("Ingrese ID del proveedor (0 para cancelar): ", int, 0)
        if id_proveedor == 0:
            return
        proveedor = next((p for p in proveedores if p["id"] == id_proveedor), None)
        if proveedor is None:
            print("Proveedor no encontrado.")
            continue
        break

    items = []
    while True:
        mostrar_productos()
        prod_id = pedir_numero("Ingrese ID del producto para pedir (0 para terminar): ", int, 0)
        if prod_id == 0:
            if not items:
                print("No se agregó ningún producto. Pedido cancelado.")
                return
            else:
                break
        producto = buscar_producto_por_id(prod_id)
        if producto is None:
            print("Producto no encontrado.")
            continue
        cantidad = pedir_numero("Cantidad a pedir: ", int, 1)
        items.append({"producto_id": prod_id, "cantidad": cantidad})
        print("Producto agregado al pedido.")

    nuevo_id = max([p["id"] for p in pedidos_proveedores], default=100) + 1

    pedido = {
        "id": nuevo_id,
        "id_proveedor": id_proveedor,
        "items": items,
        "estado": "PENDIENTE",
    }
    pedidos_proveedores.append(pedido)
    print(f"Pedido creado con ID {nuevo_id} y estado PENDIENTE.")

def consultar_pedidos():
    print("\nPedidos a proveedores:")
    if not pedidos_proveedores:
        print("No hay pedidos registrados.")
        return
    for p in pedidos_proveedores:
        proveedor = next((prov for prov in proveedores if prov["id"] == p["id_proveedor"]), {"nombre": "Desconocido"})
        print(f"ID Pedido: {p['id']} | Proveedor: {proveedor['nombre']} | Estado: {p['estado']}")
        for item in p["items"]:
            producto = buscar_producto_por_id(item["producto_id"])
            nombre_producto = producto["nombre"] if producto else "Desconocido"
            print(f"  - {nombre_producto} x {item['cantidad']}")
