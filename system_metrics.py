import psutil
import time
import os

def run_system_metrics():
    while True:
        os.system("cls")
        cpu_usage = psutil.cpu_percent(interval=1)

        if cpu_usage >= 80:
            print("WARNING: High CPU usage!")
        elif cpu_usage >= 60:
            print("NOTICE: CPU usage is increasing.")
        else:
            print("CPU status: Normal")

        memory = psutil.virtual_memory()

        if memory.percent >= 80:
            print("WARNING: High RAM usage!")
        elif memory.percent >= 60:
            print("NOTICE: RAM usage is increasing.")
        else:
            print("RAM status: Normal")

        print("\n====== SYSTEM RESOURCE MONITOR ======")
        print(f"CPU Usage: {cpu_usage}%")

        print(f"RAM Total: {memory.total / (1024**3):.2f} GB")
        print(f"RAM Used: {memory.used / (1024**3):.2f} GB")
        print(f"RAM Available: {memory.available / (1024**3):.2f} GB")
        print(f"RAM Percentage: {memory.percent}%")

        core_usage = psutil.cpu_percent(interval=None, percpu=True)
        max_usage = max(core_usage)
        max_core = core_usage.index(max_usage)

        print(f"\nHighest Usage: Core {max_core} ({max_usage}%)")

        print("\n--- INDIVIDUAL CPU CORE USAGE ---")
        for index, usage in enumerate(core_usage):
            print(f"Core {index}: {usage}%")

        time.sleep(2)


if __name__ == "__main__":
    run_system_metrics()