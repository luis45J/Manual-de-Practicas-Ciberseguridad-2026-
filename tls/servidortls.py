import socket
import ssl
import sys

# '0.0.0.0' permite que el servidor escuche las peticiones desde cualquier interfaz de red local
HOST = '192.168.10.22'  
PORT = 4001

contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
contexto.load_cert_chain('certificado.crt', 'llave.key')

print(f'Iniciando servidor TLS en el puerto {PORT}...')
print('Presiona Ctrl + C para detener el servidor en cualquier momento.')

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor_base:
        servidor_base.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor_base.bind((HOST, PORT))
        servidor_base.listen(1)
        
        with contexto.wrap_socket(servidor_base, server_side=True) as servidor_tls:
            while True:
                print('\nEsperando conexiones seguras del cliente TLS...')
                
                # Acepta la conexión del cliente
                conexion_tls, direccion = servidor_tls.accept()
                
                with conexion_tls:
                    print(f'¡Conexión segura establecida con éxito desde el cliente: {direccion}!')
                    print(f'Protocolo TLS utilizado: {conexion_tls.version()}')
                    
                    # Recibir la información enviada por el cliente
                    with conexion_tls.makefile('rb') as entrada:
                        mensaje = entrada.readline().decode('utf-8').strip()
                    
                    print('Mensaje recibido del cliente:', mensaje)

except KeyboardInterrupt:
    print('\n[!] Servidor detenido manualmente con Ctrl + C. Saliendo de forma segura...')
    sys.exit(0)
except Exception as e:
    print(f'\n[X] Ocurrió un error en el servidor: {e}')