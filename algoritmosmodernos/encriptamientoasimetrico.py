import rsa
import hashlib

def llave_publica():
    with open("public_key1.pem", "rb") as file: 
        public_key = rsa.PublicKey.load_pkcs1(file.read())
    return public_key

def llave_privateda():
    with open("private_key1.pem", "rb") as file: 
        private_key = rsa.PrivateKey.load_pkcs1(file.read())
    return private_key

# Obteniendo hash de documentos 
def hash_documentos(documento_path):
    sha = hashlib.sha256()
    with open(documento_path, "rb") as file:
        for blokes in iter(lambda: file.read(2048), b""):
            sha.update(blokes)
        return sha.digest()

def firmar_documento(documento_path, llave_publica):
    hash_doc = hash_documentos(documento_path)
    firma = rsa.encrypt(hash_doc, llave_publica)
    with open("firma_archivo.bin", "wb") as f:
        f.write(firma)
    print("Documento firmado")

def verficar_firma(documento_path, llave_privada):
    hash_doc = hash_documentos(documento_path)
    try:
        with open("firma_archivo.bin", "rb") as file:
            firmar_documento_data = file.read()
            hash_firma_verificada = rsa.decrypt(firmar_documento_data, llave_privada)
            if hash_doc == hash_firma_verificada:
                print("La firma es valida, el documento no ha sido alterado")
            else:
                print("La firma no es vailda, el documento ha sido alterado")
    except Exception as e:
        # Se agrega la 'f' al inicio para formatear correctamente el texto de la variable e
        print(f"Error al verificar la firma: {e}")

if __name__ == "__main__":
    documento_path = "Conversor.png"
    
    # Carga de llaves
    pub_key = llave_publica()
    priv_key = llave_privateda()

    while True:
        print("\n" + "="*40)
        print("    MENÚ DE FIRMA DIGITAL (RSA)")
        print("="*40)
        print("1) Firmar documento")
        print("2) Verificar documento")
        print("3) Salir")
        print("="*40)
        
        opcion = input("Seleccione una opción (1-3): ").strip()
        
        if opcion == "1":
            # Pasar pub_key según la definición de tu función firmar_documento
            firmar_documento(documento_path, pub_key)
        elif opcion == "2":
            # Pasar priv_key según la definición de tu función verficar_firma
            verficar_firma(documento_path, priv_key)
        elif opcion == "3":
            print("\nSaliendo del programa...")
            break
        else:
            print("\n[!] Opción no válida. Intente de nuevo.")