def ganador_ronda(puntajes_ronda):
    """Retorna el nombre y el puntaje del ganador de la ronda"""

    ganador = max(puntajes_ronda, key=puntajes_ronda.get)
    puntaje = puntajes_ronda[ganador]

    return ganador, puntaje
