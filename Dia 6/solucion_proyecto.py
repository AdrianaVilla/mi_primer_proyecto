import os
from pathlib import Path
from os import system
mi_ruta = Path(Path.home(), "Desktop", "Python", "Recetas")

def contar_recetas(ruta):
    contador = 0
    for txt in Path(ruta).glob("**/*.txt"):
        contador += 1
    return contador

def inicio():
    system("cls")
    print("*" *50)
    print("Bievenido al administrador de recetas")
    print("*" * 50)
    print("\n")
    print(f"Las recetas se encuentran en {mi_ruta}")
    print(f"Total de las recetas: {contar_recetas(mi_ruta)}")

    eleccion_menu = "x"
    while not eleccion_menu.isnumeric() or int(eleccion_menu) not in range(1,7):
        print("Elige una opción: ")
        print("""
        1. Leer receta
        2. Crear receta nueva
        3. Crear categoria nueva
        4. Eliminar receta
        5. Eliminar categoría
        6. Salir del programa""")
        eleccion_menu  = input()
    return eleccion_menu

def mostrar_categoria(ruta):
    print("Categorías:")
    ruta_categorias = Path(ruta)
    lista_categoria = []
    contador = 1

    for carpeta in ruta_categorias.iterdir():
        carpeta_str = str(carpeta.name)
        print(f"[{contador}] - {carpeta_str}")
        lista_categoria.append(carpeta)
        contador +=1
    return lista_categoria

def elegir_categoria(lista):
    eleccion_correcta = "x"
    while not   eleccion_correcta.isnumeric() or int(eleccion_correcta) not in range(1, len(lista) + 1):
        eleccion_correcta = input("Elige una categoria: ")
    return  lista[int(eleccion_correcta) - 1]

def mostrar_recetas(ruta):
    print("Estas son las recetas:")
    ruta_recetas = Path(ruta)
    lista_recetas = []
    contador = 1
    for receta in ruta_recetas.glob("*.txt"):
        receta_str = str(receta.name)
        print(f"[{contador}] - {receta_str}")
        lista_recetas.append(receta)
        contador +1
    return lista_recetas

def elegir_recetas(lista):
    eleccion_recetas = "X"
    while not eleccion_recetas.isnumeric() or int(eleccion_recetas) not in range(1, len(lista) + 1):
        eleccion_recetas = input("Elige una receta")
    return lista[int(eleccion_recetas) - 1]

def leer_receta(receta):
    print(Path.read_text(receta))

def crear_receta(ruta):
    existe = False
    while not existe:
        print("Escribel el nombre de tu receta: ")
        nombre_receta = input() + ".txt"
        print("Escribe tu nueva receta: ")
        contenido_receta = input()
        ruta_nueva = Path(ruta, nombre_receta)

        if not os.path.exists(ruta_nueva):
            Path.write_text(ruta_nueva, contenido_receta)
            print(f"Tu receta {nombre_receta} ha sido creada")
            existe = True
        else:
            print("Lo siento, esa receta ya existe")

def crear_categoria(ruta):
    existe = False
    while not existe:
        print("Escribel el nombre de la nueva categoria: ")
        nombre_categoria = input()
        ruta_nueva = Path(ruta, nombre_categoria)

        if not os.path.exists(ruta_nueva):
            Path.mkdir(ruta_nueva)
            print(f"Tu nueva categoría {nombre_categoria} ha sido creada")
            existe = True
        else:
            print("Lo siento, esa categoria ya existe")

def eliminar_receta(receta):
    Path(receta).unlink()
    print(f"La receta {receta.na} ha sido eliminada")

def eliminar_categoria(categoria):
    Path(categoria).rmdir()
    print(f"La categoria {categoria.name} ha sido eliminada")

def volver_inicio():
    eleccio_regresar = "X"
    while eleccio_regresar.lower() != "v":
        eleccio_regresar = input("Presiones V para volver al menú")

finalizar_programa = False

while not finalizar_programa:
    menu = inicio()

    if menu == "1":
        mis_categorías = mostrar_categoria(mi_ruta)
        mi_categoría = elegir_categoria(mis_categorías)
        mis_recetas = mostrar_recetas(mi_categoría)
        mi_receta = elegir_recetas(mis_recetas)
        leer_receta(mi_receta)
        volver_inicio()

        pass
    elif menu == "2":
        mis_categorías = mostrar_categoria(mi_ruta)
        mi_categoría = elegir_categoria(mis_categorías)
        crear_receta(mi_categoría)
        volver_inicio()
        pass

    elif menu == "3":
        crear_categoria(mi_ruta)
        volver_inicio()

    elif menu == "4":
        mis_categorías = mostrar_categoria(mi_ruta)
        mi_categoría = elegir_categoria(mis_categorías)
        mis_recetas = mostrar_recetas(mi_categoría)
        mi_receta = elegir_recetas(mis_recetas)
        eliminar_receta(mi_receta)
        volver_inicio()

    elif menu == "5":
        mis_categorías = mostrar_categoria(mi_ruta)
        mi_categoría = elegir_categoria(mis_categorías)
        eliminar_categoria(mi_categoría)
        volver_inicio()
    elif menu == "6":
        finalizar_programa = True





