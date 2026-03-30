def cifrado_cesar(texto, desplazamiento):
    resultado = ""
    for char in texto:
        if char.isalpha():
            # Determinar el punto de inicio (A o a)
            start = ord('A') if char.isupper() else ord('a')
            # Aplicar el despazamiento y mantener dentro del alfabeto
            resultado  += chr((ord(char) - start + desplazamiento) % 26 )
        else:
            resultado += char # No modificar caracteres no alfábeticos
    return resultado