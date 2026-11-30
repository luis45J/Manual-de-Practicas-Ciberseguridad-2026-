import socket
import ssl

HOST = '192.168.10.22'
PORT = 4001

contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
contexto.load_cert_chain('certificado.crt', 'llave.key')

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor_base:
    servidor_base.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor_base.bind((HOST, PORT))
    servidor_base.listen(1)
    
    with contexto.wrap_socket(servidor_base, server_side=True) as servidor_tls:
        print('Esperando conexiones seguras del cliente TLS...')
        
        conexion_tls, direccion = servidor_tls.accept()
        
        with conexion_tls:
            print(f'Conexión segura establecida con {direccion} usando {conexion_tls.version()}')
            
            # Leemos directamente los datos del socket TLS de manera segura
            data = conexion_tls.recv(1024)
            mensaje = data.decode('utf-8').strip()
            
            print('Mensaje recibido del cliente:', mensaje)