#programa para contar frecuencias en palabras de texto
import matplotlib.pyplot as plt

def leer_archivo(nombre_archivo):
    with open(nombre_archivo, "r") as archivo :
        contenido = archivo.read()

    contenido_limpio = contenido.lower()
    contenido_limpio = contenido.lstrip()
    contenido_limpio = contenido_limpio.replace(" ", "")
    contenido_limpio = contenido_limpio.replace("\n", "")
    contenido_limpio = contenido_limpio.replace("\t", "")
    contenido_limpio = contenido_limpio.replace("é", "e")
    contenido_limpio = contenido_limpio.replace("á", "a")
    contenido_limpio = contenido_limpio.replace("í", "i")
    contenido_limpio = contenido_limpio.replace("ó", "o")
    contenido_limpio = contenido_limpio.replace("ú", "u")
    return contenido_limpio

def contar_letras(contenido_limpio):
    diccionario = {}
    if contenido_limpio is None:
        return None
    for letra in contenido_limpio:
        if letra in diccionario:
            diccionario[letra] += 1
        else:
            diccionario[letra] = 1
    return diccionario

def graficar_frecuencias(frecuencias):
    if frecuencias is None:
        print("No hay frecuencias para graficar.")
        return

    caracteres = list(frecuencias.keys())
    valores = list(frecuencias.values())
    plt.bar(caracteres, valores)
    plt.xlabel("Caracteres")
    plt.ylabel("Frecuencia")
    plt.title("Frecuencia de caracteres en el archivo")
    plt.show()

def identifica_moda(frecuencias):
   max_frecuencia = max(frecuencias.values())
   moda = [letra for letra, frecuencia in frecuencias.items() if frecuencia == max_frecuencia]
   return moda
    
# Obtener la llave / obtencion de dos posibles valores numericos
def encriptar():
    mensaje = input("Ingresa el mensaje: ")
    llave = input("Ingresa la lleve: ")
    tex_ecriptado = ""
    for letra in mensaje:
        cod_letra = ord(letra)
        new_letra = cod_letra + int(llave)
        tex_ecriptado += chr(new_letra)
    print (tex_ecriptado)
    return tex_ecriptado

def descriptado():
    mensaje = input("Ingresa el mensaje: ")
    llave = int(input("Ingresa la llave: "))
    llave = llave*(-1)
    tex_desencriptado = ""
    for letra in mensaje:
        cod_letra = ord(letra)
        new_letra = cod_letra + llave
        tex_desencriptado += chr(new_letra)
    print(tex_desencriptado)
    return tex_desencriptado

# ---------------------------------------------------------
# NUEVO: cálculo de posibles llaves con las vocales e, a, o
# ---------------------------------------------------------
def calcular_posible_llave(letra_cifrada):
    vocales_referencia = ['e', 'a', 'o']
    posibles_llaves = {}
    
    for vocal in vocales_referencia:
        llave = ord(letra_cifrada) - ord(vocal)
        posibles_llaves[vocal] = llave
        
    return posibles_llaves

# ---------------------------------------------------------
# NUEVO: desencriptado automático
# ---------------------------------------------------------
def desencriptar_automatico(texto_cifrado, llave):
    llave_inversa = llave * (-1)
    tex_desencriptado = ""
    for letra in texto_cifrado:
        cod_letra = ord(letra)
        new_letra = cod_letra + llave_inversa
        tex_desencriptado += chr(new_letra)
    return tex_desencriptado

if __name__ == "__main__":
    nombre_archivo = input("Ingrese el nombre del archivo: ")
    
    # NUEVO: Leer y guardar el texto original antes de limpiarlo
    with open(nombre_archivo, "r") as archivo_original:
        texto_original = archivo_original.read()

    archivo = leer_archivo(nombre_archivo)
    frecuencias = contar_letras(archivo)
    graficar_frecuencias(frecuencias)
    
    moda = identifica_moda(frecuencias)
    
    print("\nFrecuencias de letras: ", frecuencias)
    
    # ---------------------------------------------------------
    # NUEVO: Análisis probando hipótesis con 'e', 'a', y 'o'
    # ---------------------------------------------------------
    if moda:
        print(f"\nLetra(s) con mayor frecuencia encontrada(s): {', '.join(moda)}")
        
        for letra_frecuente in moda:
            # Obtenemos un diccionario con las llaves estimadas para 'e', 'a' y 'o'
            llaves_dic = calcular_posible_llave(letra_frecuente)
            
            print(f"\n==================================================")
            print(f" Analizando la letra más frecuente: '{letra_frecuente}'")
            print(f"==================================================")
            
            for vocal, posible_llave in llaves_dic.items():
                print(f"\n---> Hipótesis: Asumiendo que '{letra_frecuente}' corresponde a la vocal '{vocal}'")
                print(f"Posible llave calculada: {posible_llave}")
                
                texto_legible = desencriptar_automatico(texto_original, posible_llave)
                
                print("Texto desencriptado:")
                print(texto_legible)
                print("-" * 50)
    else:
        print("\nNo se encontraron caracteres para analizar.")