import socket
HOST = '192.168.10.22'
PORT = 4000

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.bind((HOST, PORT))
        servidor.listen()
        print(f'Servidor escuchando en {HOST}:{PORT}')
        conexion, direccion = servidor.accept()
        with conexion:
            conexion.settimeout(10)  # Establece un tiempo de espera de 10 segundos
            print(f'Conexión establecida con {direccion}')
            with conexion.makefile('rb') as ingreso:
                linea = ingreso.readline().decode('utf-8').strip()
                print(f'Recibido: {linea}')
            
if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f'Error: {e}')