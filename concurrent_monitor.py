
import socket
import threading
import time
import queue


servers = [
    ("google.com", 443),
    ("github.com", 443),
    ("youtube.com", 443),
    ("cloudflare.com", 443),
    ("localhost", 5432)
]


def check_server(host, port, result_queue):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(3)

    start = time.perf_counter()

    try:
        client.connect((host, port))
        latency = (time.perf_counter() - start) * 1000

        result_queue.put((host, port, "ONLINE", latency))

    except (socket.timeout, ConnectionError, OSError):
        result_queue.put((host, port, "OFFLINE", None))
    except Exception as error:
        result_queue.put((host, port, "ERROR", str(error)))
    finally:
        client.close()


def sequential_monitor():
    result_queue = queue.Queue()

    start_time = time.perf_counter()

    for host, port in servers:
        check_server(host, port, result_queue)

    end_time = time.perf_counter()

    print("\nSequential Results:")

    while not result_queue.empty():
        host, port, status, latency = result_queue.get()

        if status == "ONLINE":
            print(f"{host}:{port} - {status} ({latency:.2f} ms)")
        elif status == "OFFLINE":
            print(f"{host}:{port} - OFFLINE")
        else:
            print(f"{host}:{port} - ERROR: {latency}")

    print(f"Sequential time: {end_time - start_time:.2f} seconds")


def concurrent_monitor():
    result_queue = queue.Queue()
    threads = []

    start_time = time.perf_counter()

    for host, port in servers:
        thread = threading.Thread(
            target=check_server,
            args=(host, port, result_queue)
        )

        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    end_time = time.perf_counter()

    print("\nConcurrent Results:")

    while not result_queue.empty():
        host, port, status, latency = result_queue.get()

        if status == "ONLINE":
            print(f"{host}:{port} - {status} ({latency:.2f} ms)")
        elif status == "OFFLINE":
            print(f"{host}:{port} - OFFLINE")
        else:
            print(f"{host}:{port} - ERROR: {latency}")

    print(f"Concurrent time: {end_time - start_time:.2f} seconds")

def run_concurrent_monitor():
    print("\n--- SEQUENTIAL MONITORING ---")
    sequential_monitor()

    print("\n--- CONCURRENT MONITORING ---")
    concurrent_monitor()

if __name__ == "__main__":
    run_concurrent_monitor()