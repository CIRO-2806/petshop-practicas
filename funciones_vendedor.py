
# ==============================================================================
#                       2. FUNCIONES DEL VENDEDOR
# ==============================================================================

# --- Productos ---

def vendedor_consultar_stock(id_producto: int = None):
    """Productos: Muestra el stock actual de un producto o de todo el inventario."""
    if id_producto:
        print(f"\n[PRODUCTOS] Consultando stock para Producto ID {id_producto}...")
        print("  Stock actual: 45 unidades (simulado).")
    else:
        print("\n[PRODUCTOS] Mostrando resumen de stock del inventario (155 ítems).")

def vendedor_buscar_producto_por_categoria(categoria: str):
    """Productos: Busca y lista productos dentro de una categoría específica."""
    print(f"\n[PRODUCTOS] Buscando productos en la categoría: '{categoria}'")
    print("  Resultados: 3 Alimentos Secos, 1 Lata (simulado).")

def vendedor_buscar_producto_por_proveedor(id_proveedor: int):
    """Productos: Busca y lista productos asociados a un proveedor."""
    print(f"\n[PRODUCTOS] Buscando productos del Proveedor ID: {id_proveedor}")
    print("  Productos: Collar, Juguete, Shampoo (simulado).")

# --- Envíos ---

def vendedor_registrar_envio_a_domicilio(id_factura: int, direccion: str):
    """Envíos: Marca una factura como pendiente de envío y registra la dirección."""
    print(f"\n[ENVÍOS] Factura N° {id_factura} marcada para envío a domicilio.")
    print(f"  Dirección registrada: {direccion}.")

# --- Servicio (función añadida para completar el menú del vendedor) ---

def vendedor_registrar_servicio(id_cliente: str, tipo_servicio: str):
    """Servicio: Registra la programación de un servicio (e.g., peluquería, veterinario)."""
    print(f"\n[SERVICIO] Servicio '{tipo_servicio}' registrado para Cliente ID {id_cliente}.")