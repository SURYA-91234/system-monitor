import socket
import subprocess
import platform
import time

def dns_lookup(domain):
    try:
        ip_address = socket.gethostbyname(domain)
        print(f"Domain: {domain}")
        print(f"IP Address: {ip_address}")

    except socket.gaierror:
        print("DNS resolution failed.")

def ping_host(host):
    parameter = "-n" if platform.system().lower() == "windows" else "-c"

    result = subprocess.run(
        ["ping", parameter, "4", host],
        capture_output=True,
        text=True
    )

    print(result.stdout)

    if result.returncode == 0:
        print("Host is reachable.")
    else:
        print("Host is unreachable or did not respond to ping.")

def check_tcp_port(host, port):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(3)

    try:
        start_time = time.perf_counter()

        client.connect((host, port))

        end_time = time.perf_counter()

        latency = (end_time - start_time) * 1000

        print(f"Port {port} is OPEN on {host}")
        print(f"Connection time: {latency:.2f} ms")

    except socket.timeout:
        print(f"Port {port} timed out")

    except ConnectionRefusedError:
        print(f"Port {port} is CLOSED on {host}")

    except OSError as error:
        print(f"Connection error: {error}")

    finally:
        client.close()

def run_network_diagnostics():
    while True:
        print("\n===== NETWORK DIAGNOSTICS =====")
        print("1. DNS Lookup")
        print("2. Ping Host")
        print("3. Check TCP Port")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            domain = input("Enter domain: ")
            dns_lookup(domain)

        elif choice == "2":
            host = input("Enter host: ")
            ping_host(host)

        elif choice == "3":
            host = input("Enter hostname: ")

            try:
                port = int(input("Enter port: "))

                if not 1 <= port <= 65535:
                    print("Invalid port. Enter a port between 1 and 65535.")
                else:
                    check_tcp_port(host, port)

            except ValueError:
                print("Invalid input. Port must be a number.")

        elif choice == "4":
            print("Exiting network diagnostics...")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    run_network_diagnostics()