import psutil
import time
import os

def run_process_monitor():
    while True:
        processes = []

        for process in psutil.process_iter(['pid', 'name', 'memory_info']):
            try:
                cpu = process.cpu_percent(interval=None)
                memory = process.info['memory_info']

                memory_mb = memory.rss / (1024 * 1024) if memory else 0

                processes.append({
                    "pid": process.info['pid'],
                    "name": process.info['name'],
                    "cpu": cpu,
                    "memory": memory_mb
                })

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        processes.sort(key=lambda p: p['cpu'], reverse=True)

        os.system("cls")
        cpu_usage = psutil.cpu_percent(interval=None)

        ram = psutil.virtual_memory()
        ram_used = ram.used / (1024 ** 3)
        ram_total = ram.total / (1024 ** 3)

        disk = psutil.disk_usage("C:\\")
        disk_used = disk.used / (1024 ** 3)
        disk_total = disk.total / (1024 ** 3)

        print(f"CPU Usage : {cpu_usage}%")
        print(f"RAM Usage : {ram_used:.2f} / {ram_total:.2f} GB ({ram.percent}%)")
        print(f"Disk Usage: {disk_used:.2f} / {disk_total:.2f} GB ({disk.percent}%)")

        for process in processes[:10]:
            print(
                f"PID: {process['pid']} | "
                f"Name: {process['name']} | "
                f"CPU: {process['cpu']:.1f}% | "
                f"Memory: {process['memory']:.2f} MB"
            )

        time.sleep(2)


if __name__ == "__main__":
    run_process_monitor()