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
# ORDENAMIENTO
# =========================

def obtener_clave(producto, criterio, categorias):
    if criterio == "precio":
        return producto["precio"]
    elif criterio == "cantidad":
        return producto["cantidad"]
    elif criterio == "nombre":
        return producto["nombre"].lower()
    elif criterio == "categoria":
        return categorias.index(producto["categoria"])
    
def ordenar_lista(lista, criterio, categorias, reverso=False):
    n = len(lista)

    for i in range(n):
        for j in range(0, n - 1 - i):

            a = obtener_clave(lista[j], criterio, categorias)
            b = obtener_clave(lista[j + 1], criterio, categorias)

            if (a > b and not reverso) or (a < b and reverso):
                lista[j], lista[j + 1] = lista[j + 1], lista[j]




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

# =========================
# TOTAL
# =========================

def calcular_total(lista):
    return sum(p["precio"] * p["cantidad"] for p in lista)

def aplicar_descuento(total):
    opcion = pedir_opcion(
        "\n¿Aplicar descuento?\n1. Sí\n2. No\n--> ",
        [1, 2]
    )

    if opcion == 1:
        descuento = pedir_numero_positivo("Ingrese % de descuento: ", float)
        total = total * (1 - descuento / 100)
        print(f"Total con descuento: ${total:.2f}")

    return total

def comparar_sueldo(total):
    opcion = pedir_opcion(
        "\n¿Desea comparar con sueldo?\n1. Sí\n2. No\n--> ",
        [1, 2]
    )

    if opcion == 1:
        sueldo = pedir_numero_positivo("Ingrese su sueldo: ", float)

        if sueldo >= total:
            print(f"Te alcanza. Vuelto: ${sueldo - total:.2f}")
        else:
            print(f"No alcanza. Falta: ${total - sueldo:.2f}")

def mostrar_total(lista):
    if not lista:
        print("Lista vacía")
        return

    total = calcular_total(lista)

    print(f"\nTotal sin descuento: ${total:.2f}")

    total = aplicar_descuento(total)

    comparar_sueldo(total)


# =========================
# BUSQUEDA
# =========================

def buscar_productos(lista, categorias):
    if not lista:
        print("Lista vacía")
        return

    print("\n--- BUSCAR ---")
    print("1. Nombre")
    print("2. Precio")
    print("3. Cantidad")
    print("4. Categoría")

    opcion = pedir_opcion("Seleccione criterio: ", [1, 2, 3, 4])

    resultados = []

    if opcion == 1:
        texto = input("Ingrese nombre o parte: ").lower()
        resultados = [p for p in lista if texto in p["nombre"].lower()]

    elif opcion == 2:
        precio = pedir_numero_positivo("Precio exacto: ", float)
        resultados = [p for p in lista if p["precio"] == precio]

    elif opcion == 3:
        cantidad = pedir_numero_positivo("Cantidad exacta: ", int)
        resultados = [p for p in lista if p["cantidad"] == cantidad]

    elif opcion == 4:
        categoria = seleccionar_categoria(categorias)
        resultados = [p for p in lista if p["categoria"] == categoria]

    print(f"\nResultados encontrados: {len(resultados)}")

    if resultados:
        for i, p in enumerate(resultados, 1):
            print(
                f"{i}. {p['nombre']} | "
                f"${p['precio']} | "
                f"Cantidad: {p['cantidad']} | "
                f"Categoría: {p['categoria']}"
            )
    else:
        print("No se encontraron coincidencias")


# =========================
# MENÚS
# =========================

def menu_principal():
    return pedir_opcion(
        "\n1. Modificar lista\n2. Ver total\n3. Ordenar\n4. Buscar\n5. Salir\n--> ",
        [1, 2, 3, 4, 5]
    )


def menu_modificar():
    return pedir_opcion(
        "\n1. Agregar producto\n2. Eliminar producto\n3. Volver\n--> ",
        [1, 2, 3]
    )

def menu_ordenar():
    print("\n--- ORDENAR ---")
    print("1. Precio")
    print("2. Cantidad")
    print("3. Nombre")
    print("4. Categoría")

    opcion = pedir_opcion("Seleccione criterio: ", [1, 2, 3, 4])

    criterios = {
        1: "precio",
        2: "cantidad",
        3: "nombre",
        4: "categoria"
    }

    orden = pedir_opcion(
        "1. Ascendente\n2. Descendente\n--> ",
        [1, 2]
    )

    if orden == 2:
        reverso = True
    else:
        reverso = False


    return criterios[opcion], reverso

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

        if accion == 5:
            print("Saliendo del sistema...")
            break
    
        elif accion == 4:
            buscar_productos(lista, categorias)
            pausar()

        elif accion == 3:
            if not lista:
                print("Lista vacía")
            else:
                criterio, reverso = menu_ordenar()
                ordenar_lista(lista, criterio, categorias, reverso)
                print("\nLista ordenada correctamente")
            pausar()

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

                elif accion_mod == 2:
                    eliminar_producto(lista)
                    pausar()

                elif accion_mod == 1:
                    agregar_producto(lista, categorias)
                    pausar()


main()