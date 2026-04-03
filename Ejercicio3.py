# Trabajo de Felipe Nicolas Bueno Pereyra & Santino Nicolas Prini

# FUNCIONES BASICAS:

#Agregar/Eliminar producto


# FUNCIONALIDADES:

#Buscar en la lista (Si hay uno, y cuantos hay) un producto/categoria
#Mostrar el precio total y verificar si es valido segun el presupuesto establecido (Mostrar vuelto)
#Ordenar lista segun precio (Unitario y total), cantidad, categoria, alfabeticamente de a menor a mayor o viceversa
import os

# =========================
# UTILIDADES
# =========================

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')


def pausar():
    input("\nPresione ENTER para continuar...")


# =========================
# VALIDACIONES
# =========================

def pedir_opcion(mensaje, opciones):
    while True:
        try:
            op = int(input(mensaje))
            if op in opciones:
                return op
            else:
                print("Opción inválida")
        except ValueError:
            print("Ingrese un número válido")


def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("No puede estar vacío")


def pedir_numero_positivo(mensaje, tipo=float):
    while True:
        try:
            valor = tipo(input(mensaje))
            if valor > 0:
                return valor
            else:
                print("Debe ser mayor a 0")
        except ValueError:
            print("Ingrese un número válido")


# =========================
# PRODUCTOS
# =========================

def seleccionar_categoria(categorias):
    print("\nCategorías disponibles:")
    for i, cat in enumerate(categorias):
        print(f"{i} -> {cat}")

    indice = pedir_opcion(
        "Seleccione categoría: ",
        list(range(len(categorias)))
    )
    return categorias[indice]


def crear_producto(categorias):
    print("\n--- NUEVO PRODUCTO ---")

    nombre = pedir_texto("Nombre: ")
    precio = pedir_numero_positivo("Precio: ", float)
    cantidad = pedir_numero_positivo("Cantidad: ", int)
    categoria = seleccionar_categoria(categorias)

    return {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad,
        "categoria": categoria
    }


def agregar_producto(lista, categorias):
    producto = crear_producto(categorias)
    lista.append(producto)
    print("\nProducto agregado correctamente")


def eliminar_producto(lista):
    if not lista:
        print("La lista está vacía")
        return

    indice = pedir_opcion(
        "Ingrese número a eliminar (0 para cancelar): ",
        list(range(0, len(lista) + 1))
    )

    if indice != 0:
        eliminado = lista.pop(indice - 1)
        print(f"Eliminado: {eliminado['nombre']}")


# =========================
# VISUALIZACIÓN
# =========================

def mostrar_lista(lista):
    print("\n" + "=" * 60)
    print("LISTA DE PRODUCTOS")

    if not lista:
        print(" (vacía)")
    else:
        for i, p in enumerate(lista, 1):
            print(
                f"{i}. {p['nombre']} | "
                f"${p['precio']} | "
                f"Cantidad: {p['cantidad']} | "
                f"Categoría: {p['categoria']}"
            )

    print("=" * 60)


def mostrar_total(lista):
    total = sum(p["precio"] * p["cantidad"] for p in lista)
    print(f"\nTotal de la compra: ${total:.2f}")


# =========================
# MENÚS
# =========================

def menu_principal():
    return pedir_opcion(
        "\n1. Modificar lista\n2. Ver total\n3. Salir\n--> ",
        [1, 2, 3]
    )


def menu_modificar():
    return pedir_opcion(
        "\n1. Agregar producto\n2. Eliminar producto\n3. Volver\n--> ",
        [1, 2, 3]
    )


# =========================
# PROGRAMA PRINCIPAL
# =========================

def main():
    lista = []
    categorias = ["Alimentos", "Bebidas", "Limpieza", "Higiene personal", "Electrónica", "Ropa", "Hogar", "Farmacia", "Mascotas", "Otro"]

    while True:
        limpiar_pantalla()
        mostrar_lista(lista)

        accion = menu_principal()

        if accion == 3:
            print("Saliendo del sistema...")
            break

        elif accion == 2:
            mostrar_total(lista)
            pausar()

        elif accion == 1:
            while True:
                limpiar_pantalla()
                mostrar_lista(lista)

                accion_mod = menu_modificar()

                if accion_mod == 3:
                    break

                elif accion_mod == 1:
                    agregar_producto(lista, categorias)
                    pausar()

                elif accion_mod == 2:
                    eliminar_producto(lista)
                    pausar()


# Ejecutar programa
main()