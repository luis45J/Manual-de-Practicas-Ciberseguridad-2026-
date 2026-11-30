import socket
import ssl

def iniciar_cliente():
    contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    contexto.check_hostname = False
    contexto.verify_mode = ssl.CERT_NONE

    ip_servidor = '192.168.10.23'
    puerto = 8443

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0)
    
    with contexto.wrap_socket(s, server_hostname="seguridad.com") as conexion_tls:
        conexion_tls.connect((ip_servidor, puerto))
        print("[+] Conectado de forma segura al servidor TLS.")
        
        mensaje = "Prueba de que si llega el mmensaje al servidor"
        conexion_tls.sendall(mensaje.encode('utf-8'))
        
        respuesta = conexion_tls.recv(1024)
        print(f"[Respuesta del servidor]: {respuesta.decode('utf-8')}")

if __name__ == "__main__":
    iniciar_cliente()