import socket

HOST = "127.0.0.1"  # localhost
PORT = 65432        # non-privileged port


def start_server():
    """Simple TCP server that listens for one client and echoes messages."""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        server.bind((HOST, PORT))
        server.listen()
        print(f"[+] Server listening on {HOST}:{PORT}")

        conn, addr = server.accept()
        print(f"[+] Connected by {addr}")

        while True:
            data = conn.recv(1024)
            if not data:
                print("[+] No more data. Closing connection.")
                break

            message = data.decode()
            print(f"[SERVER] Received: {message}")

            response = f"Server received: {message}"
            conn.sendall(response.encode())

    except Exception as e:
        print(f"[SERVER ERROR] {e}")

    finally:
        try:
            conn.close()
        except Exception:
            pass
        server.close()
        print("[+] Server shut down gracefully")


if __name__ == "__main__":
    start_server()
