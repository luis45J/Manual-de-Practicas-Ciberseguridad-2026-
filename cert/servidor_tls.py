import socket
import ssl

def iniciar_servidor():
    contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    contexto.load_cert_chain(certfile="certificado.pem", keyfile="private.pem")

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0)
    server_socket.bind(('0.0.0.0', 8443))
    server_socket.listen(5)
    print("[+] Servidor TLS esperando conexiones en el puerto 8443...")

    while True:
        conexion_cliente, direccion = server_socket.accept()
        print(f"[+] Conexión establecida con {direccion}")
        
        with contexto.wrap_socket(conexion_cliente, server_side=True) as conexion_tls:
            data = conexion_tls.recv(1024)
            print(f"[Mensaje recibido del cliente]: {data.decode('utf-8')}")
            conexion_tls.sendall(b"Prueba de que el mensaje si llego de forma segura profe")

if __name__ == "__main__":
    iniciar_servidor()