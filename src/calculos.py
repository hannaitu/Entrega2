def puntos_ronda(puntaje):
    """Suma los puntajes de los 3 jueces para cada participante"""

    resultados =  {}

    for nombre, jueces in puntaje.items():
        total = sum(jueces.values())
        resultados[nombre] = total

    return resultados
