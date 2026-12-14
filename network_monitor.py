
import psutil
import socket
import time
import os


def monitor_network():

    previous_stats = psutil.net_io_counters()
    previous_time = time.perf_counter()

    while True:
        time.sleep(2)

        current_stats = psutil.net_io_counters()
        current_time = time.perf_counter()

        elapsed = current_time - previous_time

        upload_speed = (
            current_stats.bytes_sent - previous_stats.bytes_sent
        ) / (1024 ** 2) / elapsed

        download_speed = (
            current_stats.bytes_recv - previous_stats.bytes_recv
        ) / (1024 ** 2) / elapsed

        os.system("cls")

        print("=" * 65)
        print("                 LIVE NETWORK MONITOR")
        print("=" * 65)

        # Network interfaces
        print("\n--- NETWORK INTERFACES ---")

        interfaces = psutil.net_if_addrs()

        for interface, addresses in interfaces.items():
            print(f"\nInterface: {interface}")

            for address in addresses:
                if address.family == socket.AF_INET:
                    print(f"IPv4: {address.address}")

                elif address.family == psutil.AF_LINK:
                    print(f"MAC: {address.address}")

        # Cumulative traffic
        print("\n--- NETWORK TRAFFIC ---")

        print(f"Data Sent: {current_stats.bytes_sent / (1024 ** 2):.2f} MB")
        print(f"Data Received: {current_stats.bytes_recv / (1024 ** 2):.2f} MB")

        print(f"Packets Sent: {current_stats.packets_sent}")
        print(f"Packets Received: {current_stats.packets_recv}")

        # Live speeds
        print("\n--- NETWORK SPEED ---")

        print(f"Upload: {upload_speed:.3f} MiB/s")
        print(f"Download: {download_speed:.3f} MiB/s")

        # Connection statistics
        print("\n--- CONNECTION STATISTICS ---")

        connections = psutil.net_connections(kind="inet")

        tcp_count = sum(1 for c in connections if c.type == socket.SOCK_STREAM)
        udp_count = sum(1 for c in connections if c.type == socket.SOCK_DGRAM)

        established = sum(
            1 for c in connections if c.status == psutil.CONN_ESTABLISHED
        )

        listening = sum(
            1 for c in connections if c.status == psutil.CONN_LISTEN
        )

        print(f"TCP Connections: {tcp_count}")
        print(f"UDP Sockets: {udp_count}")
        print(f"Established: {established}")
        print(f"Listening: {listening}")

        print("\n" + "=" * 65)
        print("Refreshing every 2 seconds | CTRL + C to stop")

        previous_stats = current_stats
        previous_time = current_time


if __name__ == "__main__":
    try:
        monitor_network()
    except KeyboardInterrupt:
        print("\nNetwork monitoring stopped.")
    except psutil.AccessDenied:
        print("\nAccess denied. Try running the terminal as administrator.")
