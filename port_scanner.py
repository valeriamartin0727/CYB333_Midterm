import socket


def scan_port(target, port, timeout=0.5):
    """Try to connect to a port. Return True if open, False if closed."""
    s = socket.socket()
    s.settimeout(timeout)

    try:
        s.connect((target, port))
        return True  # Port is open

    except (ConnectionRefusedError, TimeoutError, OSError):
        return False  # Port is closed or unreachable

    finally:
        s.close()


def main():
    print("=== Simple Python Port Scanner ===")

    target = input("Enter target (127.0.0.1 or scanme.nmap.org): ").strip()

    # Get user port range
    start_port_str = input("Enter start port: ").strip()
    end_port_str = input("Enter end port: ").strip()

    # Validate user inputs
    try:
        start_port = int(start_port_str)
        end_port = int(end_port_str)

        if not (0 <= start_port <= 65535 and 0 <= end_port <= 65535):
            print("[ERROR] Ports must be between 0 and 65535.")
            return

        if start_port > end_port:
            print("[ERROR] Start port must be less than or equal to end port.")
            return

    except ValueError:
        print("[ERROR] Port numbers must be integers.")
        return

    print(f"\nScanning {target} from port {start_port} to {end_port}...\n")

    # Scan the port range
    for port in range(start_port, end_port + 1):
        if scan_port(target, port):
            print(f"[OPEN]   Port {port}")
        else:
            print(f"[closed] Port {port}")


if __name__ == "__main__":
    main()






