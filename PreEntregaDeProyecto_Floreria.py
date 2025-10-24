"""
Estoy haciendo mi mejor esfuerzo para no incurrir en plagio.
Flores -> [titulo, género, precio]
"""
### INICIALIZACION DE FLORES
# Cada flor esta representado por una lista
flower_1 = ['Rosa','Flor de jardín',3000]
flower_2 = ['Tulipán', 'Flor de jardín',2800]
flower_3 = ['Orquídea','Tropical',4000]
flower_4 = ['Lirio','Tropical',3500]
flower_5 = ['Margarita','Silvestre',4560]
flower_6 = ['Cactus','Suculenta',3000]
flower_7 = ["Caja con Rosas y Chocolates", "Regalo", 30000]
flower_8 = ["Cactus Decorativo", "Planta", 5000]
flower_9 = ["Ramo de Rosa", "Flores", 10000]
flower_10 = ["Ramo de Tulipanes", "Flores", 14000]
# flower [Tipo de flores, género, precio]

#Listado de flores
flower = [
    flower_1,flower_2,flower_3,flower_4,flower_5,
    flower_6,flower_7,flower_8,flower_9,flower_10
]


#Flower = [] # Inicializacion con lista vacia
generos = ('Flor de jardín', 'Tropical', 'Silvestre', 'Suculenta', 'Regalo', 'Planta', 'Flores')
menu = """
    ***** Menú de opciones *****
    1. Agregar una flor.
    2. Mostrar todas las flores.
    3. Buscar una flor.
    4. Eliminar una flor
    5. Salir.
    ****************************
"""

#ALGORITMO PRINCIPAL
print("\nBienvenidos al sistema de gestión de flores.")
while True:
    print(menu)
    option = input("Seleccione una opcion (1-5): ")
    match option:
        case '1':
            #Codigo para agregar un flor
            print("\nAgregando una nueva flor...")
            title = input("Ingrese un tipo de flor: ").title().strip()
            #BUSCAR QUE EL TITLE NO EXISTA EN LA LISTA DE FLORES
            #SI EXISTE NO LO DEJO AGREGAR
            #Validación del titulo
            while not title:
                print("El titulo no puede ser vacio. Intente nuevamente")
                title = input("Ingrese titulo: ").title().strip()

            #GESTIONAR LA SELECCION DE GENEROS
            # 1. Mostrar los elementos de la tupla de generos
            # 2. Permitir ingresar el genero al usuario (Ingrese un indice o el valor)
            # 3. Validar que el ingreso pertenece a la tupla
            # 4. Si no pertenece solicitar ingreso nuevamente.
            generos = input("Ingrese un género: ").title().strip()

            while not generos:
                print("El género no puede ser vacio. Intente nuevamente")
                generos = input("Ingrese género: ").title().strip()

            price = int(input("Ingrese precio: "))
            #Creo nuevo tipo
            # new_flower = [title, generos, price]
            flower.append([title, generos, price])
            print(f"El tipo de flor '{title}' agregado exitosamente")
        case '2':
            if len(flower) > 0:
                #Codigo para mostrar todos las flores -> Representacion Tabular
                print(f"\nFlores en la florería {len(flower)}:")
                print(f"{'Titulo':^30}|{'Genero':<20}|{'Precio':<10}")
                print("-"*65)
                for flor in flower:
                    print(f"{flor[0]:^30}|{flor[1]:<20}|{flor[2]:<10}")

            else:
                print('La lista de flores esta vacia')
        case '3':
            #Codigo para buscar flores por titulo
            if len(flower) > 0:
                # print("\nBuscando flores...")
                # search_title = input('Ingrese el titulo a buscar: ')

                print("\nBuscando flores...")
                search_title = input('Ingrese el titulo a buscar: ').lower()
                encontrados = []

                for flor in flower:
                    if search_title in flor[0].lower():
                        encontrados.append(flor)

                if len(encontrados) > 0:
                    print("\nFlores encontradas:")
                    for i in range(len(encontrados)):
                        print(f"{i + 1}. Nombre: {encontrados[i][0]} | Categoría: {encontrados[i][1]} | Precio: ${encontrados[i][2]}")
                else:
                    print("No se encontraron flores con ese nombre.")

            else:
                print('La lista de flores esta vacia')
        case '4':
            #Codigo para mostrar eliminar una flor
            if not flower:
                print('Lista de flores esta vacia')
                continue

            print("\nEliminando una flor...")
            #Mostrar los flores con un indice
            for index, flor in enumerate(flower):
                print(f"{index}- Titulo:{flor[0]}")
            #Solicitarle al usuario el indice a eliminar
            pos = int(input("Ingrese posición a eliminar: "))
            #Validar el indice ingresado
            if 0 <= pos < len(flower):
                #Pop permite extraer el elemento de la posición a una variable aux
                deleted_flower = flower.pop(pos)
                print(f"La Flor {deleted_flower[0]} ha sido eliminada")
            else:
                print("Error, seleccionó una posición no valida")

        case '5':
            #SALIR
            print("\nSaliendo del programa...")
            break
        case _: #Si ingresa cualquier otra cosa
            print("\nOpción incorrecta, intente nuevamente.")


print("\nGracias por usar el sistema de gestión")
