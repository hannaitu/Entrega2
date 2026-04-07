import random

def realizar_sorteo(entrada):
    nombres = [nombre.strip() for nombre in entrada.split(",") if nombre.strip()]

    #validaciones
    if len(nombres) < 3:
        print("Tiene que haber al menos 3 participantes ")
    else:
        #convertimos a minúsculas para validar duplicados sin importar las mayúsculas
        nombres_unicos = [n.lower() for n in nombres]

        if len(nombres_unicos) != len(set(nombres_unicos)):
            print("no puede haber nombres duplicados")
        else:
            #mezclo la lista
            asignados = nombres.copy()
            random.shuffle(asignados)

            #repito la mezcla mientras alguien se tenga a sí mismo
            while any(nombres[i] == asignados[i] for i in range(len(nombres))):
                random.shuffle(asignados)

            #imprimo resultados
            print("\nSorteo amigo invisible")
            for i in range(len(nombres)):
                print(f"{nombres[i]} -> {asignados[i]}")