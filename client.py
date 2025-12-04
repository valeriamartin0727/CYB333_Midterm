import socket

HOST = "127.0.0.1"  # Must match the server
PORT = 65432        # Must match the server


def run_client():
    """Simple TCP client that connects to the server, sends a message, and prints the response."""
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))
        print("[+] Connected to server")

        message = "Hello from client"
        client.sendall(message.encode())
        print(f"[CLIENT] Sent: {message}")

        response = client.recv(1024).decode()
        print(f"[CLIENT] Server responded: {response}")

    except ConnectionRefusedError:
        print("[CLIENT ERROR] Could not connect (is the server running?)")

    except Exception as e:
        print(f"[CLIENT ERROR] {e}")

    finally:
        client.close()
        print("[+] Client disconnected")


if __name__ == "__main__":
    run_client()
