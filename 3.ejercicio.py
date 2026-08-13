'''

3. Gestion de inventario de una tienda.
Crea un programa que gestione el inventario de una tienda. Deberia incluir funciones para agregar, eliminar y buscar productos, ademas de mostrar el inventario completo. (opcional: agregar stock)

Producto = Nombre, Cantidad, Precio
'''

#diccionario
inventario = {}

def agregar_producto(nombre, cantidad, precio):
    if nombre in inventario:
        print(f"El producto '{nombre}' ya existe")
        return
    inventario[nombre] = {'cantidad': cantidad, 'precio': precio}
    print(f"Producto '{nombre}' agregado correctamente")

#agregar stock
def agregar_stock(nombre, cantidad):
    if nombre not in inventario:
        print(f"El producto '{nombre}' no existe")
        return

    inventario[nombre]['cantidad'] += cantidad
    print(f"Se agregaron {cantidad} unidades de '{nombre}'")

def eliminar_producto(nombre):
    if nombre in inventario:
        #inventario.pop(nombre)
        del inventario[nombre]
        print(f"Producto '{nombre}' eliminado correctamente'")
    else:
        print(f"Producto '{nombre}' no encontrado en el inventario")

def buscar_producto(nombre):
    if nombre not in inventario:
        print(f"Producto '{nombre}' no encontrado en el inventario")
    else:
        print(f"Producto encontrado: '{nombre}' - Cantidad: {inventario[nombre]['cantidad']}, Precio: {inventario[nombre]['precio']:.2f}")

def mostrar_inventario():
    if inventario:
        print("\nInventario:")
        for nombre, detalle in inventario.items():
            print(f"Nombre: {nombre} - Cantidad: {detalle['cantidad']}, Precio: {detalle['precio']:.2f}")
    else:
        print("El inventario esta vacio.")

def menu():
    while True:
        print("""
            \n--- GESTION DE INVENTARIO DE UNA TIENDA
            1. Agregar producto
            2. Agregar stock
            3. Eliminar producto
            4. Buscar producto
            5. Mostrar inventario
            6. Salir
        """)
        opcion = int(input("Elije una opcion: "))

        match opcion:
            case 1:
                nombre = input("Nombre del producto: ").strip()
                cantidad = int(input("Cantidad: ").strip())
                precio = float(input("Precio: ").strip())
                agregar_producto(nombre, cantidad, precio)
            case 2:
                nombre = input("Nombre del producto: ").strip()
                cantidad = int(input("Cantidad: ").strip())
                agregar_stock(nombre, cantidad)
            case 3:
                nombre = input("Nombre del producto: ").strip()
                eliminar_producto(nombre)
            case 4:
                nombre = input("Nombre del producto: ").strip()
                buscar_producto(nombre)
            case 5:
                mostrar_inventario()
            case 6:
                print("Gracias por usar el sistema!")
                break
            case _:
                print("Opcion no valida")

menu()
