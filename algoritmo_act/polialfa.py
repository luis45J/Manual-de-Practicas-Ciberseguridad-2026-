# funcion de encriptamietno 
def encriptar(texto, clave):
    resultado = ""
    clave_repetida = (clave * (len(texto) // len(clave) + 1))[:len(texto)]

    for i in range(len(texto)):
        if texto[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if texto[i].isupper():
                resultado += chr((ord(texto[i]) - ord('A') + desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(texto[i]) - ord('a') + desplazamiento) % 26 + ord('a'))
        else:
            resultado += texto[i]
    return resultado
# funcion de desencriptammieto
def desencriptar(texto_encriptado, clave):
    resultado = ""
    clave_repetida = (clave * (len(texto_encriptado) // len(clave) + 1))[:len(texto_encriptado)]
    
    for i in range(len(texto_encriptado)):
        if texto_encriptado[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if texto_encriptado[i].isupper():
                resultado += chr((ord(texto_encriptado[i]) - ord('A') - desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(texto_encriptado[i]) - ord('a') - desplazamiento) % 26 + ord('a'))
        else:
            resultado += texto_encriptado[i]
    return resultado

if __name__ == "__main__":
    #Agregar un meunu de 1> encriptar - 2> desencriptar - 3> salir 
    while True:
        print("\nMENÚ")
        print("1> Encriptar")
        print("2> Desencriptar")
        print("3> Salir")
        
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            mensaje = input("Dame el mensaje a encriptar: ")
            clave = input("Dame la clave de encriptamiento: ")
            mensaje_encriptado = encriptar(mensaje, clave)
            print("Mensaje encriptado:", mensaje_encriptado)
            
        elif opcion == "2":
            mensaje_encriptado = input("Dame el mensaje a desencriptar: ")
            clave = input("Dame la clave de desencriptamiento: ")
            mensaje_desencriptado = desencriptar(mensaje_encriptado, clave)
            print("Mensaje desencriptado:", mensaje_desencriptado)
            
        elif opcion == "3":
            print("Saliendo del programa...")
            break
            
        else:
            print("Opción no válida. Intenta de nuevo.")