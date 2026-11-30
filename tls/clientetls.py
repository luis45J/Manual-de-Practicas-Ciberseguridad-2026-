import socket
import ssl

# Reemplaza esta IP con la dirección IP real de la máquina servidor en tu red LAN
HOST = '192.168.10.22'  
PORT = 4001

# Crear contexto de seguridad para el cliente cargando el certificado del servidor
contexto = ssl.create_default_context(ssl.Purpose.SERVER_AUTH, cafile='certificado.crt')

# Opciones para entornos de prueba locales con certificados autofirmados:
contexto.check_hostname = False
contexto.verify_mode = ssl.CERT_REQUIRED

try:
    print(f'Intentando conectar de forma segura con el servidor en {HOST}:{PORT}...')
    with socket.create_connection((HOST, PORT)) as conexion:
        with contexto.wrap_socket(conexion, server_hostname='localhost') as cliente:
            print('¡Conexión TLS establecida con el servidor!')
            
            # Información o mensaje que deseas enviar de forma cifrada
            mensaje = '¡Hola servidor, este es un mensaje seguro por TLS desde otra máquina!\n'
            cliente.sendall(mensaje.encode('utf-8'))
        
            print('Mensaje enviado al servidor TLS correctamente.')
            
except Exception as e:
    print('Error al conectar con el servidor TLS:', e)