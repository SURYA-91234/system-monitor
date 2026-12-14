
import psutil
import time
import os

def monitor_disks():
    previous_io = psutil.disk_io_counters()
    previous_time = time.perf_counter()

    while True:
        time.sleep(2)

        current_io = psutil.disk_io_counters()
        current_time = time.perf_counter()

        elapsed = current_time - previous_time

        read_speed = (
            current_io.read_bytes - previous_io.read_bytes
        ) / (1024 ** 2) / elapsed

        write_speed = (
            current_io.write_bytes - previous_io.write_bytes
        ) / (1024 ** 2) / elapsed

        os.system("cls")

        print("=" * 65)
        print("                 LIVE DISK MONITOR")
        print("=" * 65)

        for partition in psutil.disk_partitions():
            try:
                usage = psutil.disk_usage(partition.mountpoint)

                total = usage.total / (1024 ** 3)
                used = usage.used / (1024 ** 3)
                free = usage.free / (1024 ** 3)

                print(f"\nDrive: {partition.mountpoint}")
                print(f"Filesystem: {partition.fstype}")
                print(f"Total: {total:.2f} GB")
                print(f"Used: {used:.2f} GB")
                print(f"Free: {free:.2f} GB")
                print(f"Usage: {usage.percent:.1f}%")

                if usage.percent >= 90:
                    print("Status: CRITICAL")
                elif usage.percent >= 80:
                    print("Status: LOW SPACE")
                else:
                    print("Status: NORMAL")

            except (PermissionError, OSError):
                print(f"\nDrive: {partition.mountpoint} - Unavailable")

        print("\n" + "=" * 65)
        print("                 DISK I/O PERFORMANCE")
        print("=" * 65)
        print(f"Read Speed:  {read_speed:.2f} MiB/s")
        print(f"Write Speed: {write_speed:.2f} MiB/s")
        print("\nRefreshing every 2 seconds...")
        print("Press CTRL + C to stop.")

        previous_io = current_io
        previous_time = current_time


if __name__ == "__main__":
    try:
        monitor_disks()
    except KeyboardInterrupt:
        print("\nDisk monitoring stopped.")
