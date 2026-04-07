def cifrar_mensaje(mensaje, desplazamiento):
    cifrado = ""

    for char in mensaje:
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            nueva_letra = chr((ord(char) - base + desplazamiento) % 26 + base)
            cifrado += nueva_letra
        else:
            cifrado += char
    return cifrado

def descifrar_mensaje(cifrado, desplazamiento):
    descifrado = ""

    for char in cifrado:
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            nueva_letra = chr((ord(char) - base - desplazamiento) % 26 + base)
            descifrado += nueva_letra
        else:
            descifrado += char
    return descifrado
