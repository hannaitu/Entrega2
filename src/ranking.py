def obtener_total(jugador):
    """Auxiliar para obtener el puntaje total de la tupla del jugador"""
    return jugador[1]["total"]

def tabla_final(estadisticas_jugadores):
    """Ordena las estadísticas en orden decreciente por puntaje total.
       Retorna una lista de tuplas (nombre, datos)"""
    lista = list(estadisticas_jugadores.items())
    lista_ordenada = sorted(lista, key=obtener_total, reverse=True)
    return lista_ordenada

def ordenar_por_valor(diccionario):
    """Ordena cualquier diccionario de {nombre: puntos} de mayor a menor"""
    return sorted(diccionario.items(), key=lambda x: x[1], reverse=True)