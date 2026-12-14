
import os

from process_monitor import run_process_monitor
from process_manager import run_process_manager
from system_metrics import run_system_metrics
from disk_monitor import monitor_disks
from network_monitor import monitor_network
from network_diagnostics import run_network_diagnostics
from concurrent_monitor import run_concurrent_monitor


def main():
    while True:
        os.system("cls")

        print("=" * 45)
        print("       SYSTEM MONITORING TOOL")
        print("=" * 45)

        print("1. Process Monitor")
        print("2. Process Manager")
        print("3. CPU/RAM Monitor")
        print("4. Disk Monitor")
        print("5. Network Monitor")
        print("6. Network Diagnostics")
        print("7. Concurrent Network Monitor")
        print("8. Exit")

        choice = input("\nEnter your choice: ")

        try:
            if choice == "1":
                run_process_monitor()

            elif choice == "2":
                run_process_manager()

            elif choice == "3":
                run_system_metrics()

            elif choice == "4":
                monitor_disks()

            elif choice == "5":
                monitor_network()

            elif choice == "6":
                run_network_diagnostics()

            elif choice == "7":
                run_concurrent_monitor()

            elif choice == "8":
                print("Shutting down System Monitoring Tool...")
                break

            else:
                print("Invalid choice.")

        except KeyboardInterrupt:
            print("\nMonitoring stopped. Returning to main menu.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
