import socket
import ssl

HOST = '192.168.10.23'
PORT = 4001

contexto = ssl.create_default_context(ssl.Purpose.SERVER_AUTH, cafile='certificado.crt')

try:
    with socket.create_connection((HOST, PORT)) as conexion:
        with contexto.wrap_socket(
            conexion,
            server_hostname=HOST
        ) as cliente:
            print('Conexión realizada con servidor TLS')
            mensaje = 'Conexion segura....'
            cliente.sendall(mensaje.encode('utf-8'))
        
            print('Mensaje enviado al servidor TLS')
except Exception as e:
    print('Error al conectar con el servidor TLS:', e)