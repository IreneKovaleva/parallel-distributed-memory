import socket
import sys

def main():
    port = int(sys.argv[1])
    log_file = "ipc_log.txt"

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind(('localhost', port))
        server_socket.listen(1)
        
        while True:
            conn, addr = server_socket.accept()
            with conn:
                data = conn.recv(1024).decode().strip()
                if not data or data == "STOP":
                    return

                with open(log_file, "a") as f:
                    f.write(f"PythonHelper: {data}\n")

                conn.sendall((data + "\n").encode())

if __name__ == "__main__":
    main()
