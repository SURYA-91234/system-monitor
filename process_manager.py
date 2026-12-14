import psutil


def inspect_process(pid):
    try:
        process = psutil.Process(pid)

        print("\n--- PROCESS DETAILS ---")
        print("PID:", process.pid)
        print("Name:", process.name())
        print("Status:", process.status())
        print("Created:", process.create_time())
        print("Memory:", process.memory_info().rss / (1024 * 1024), "MB")

    except psutil.NoSuchProcess:
        print("Process does not exist.")

    except psutil.AccessDenied:
        print("Permission denied.")


def terminate_process(pid):
    try:
        process = psutil.Process(pid)

        if not process.is_running():
            print("Process is not running.")
            return

        print("Process:", process.name())

        confirm = input("Are you sure? (y/n): ")

        if confirm.lower() == "y":
            process.terminate()
            process.wait(timeout=5)
            print("Process terminated successfully.")
        else:
            print("Termination cancelled.")

    except psutil.NoSuchProcess:
        print("Process does not exist.")

    except psutil.AccessDenied:
        print("Permission denied.")

    except psutil.TimeoutExpired:
        print("Process did not terminate within 5 seconds.")

def get_pid():
    try:
        pid = int(input("Enter PID: "))

        if pid < 0:
            raise ValueError

        return pid

    except ValueError:
        print("Invalid PID. Please enter a non-negative integer.")
        return None

def run_process_manager():
    while True:
        print("\n========== PROCESS MANAGER ==========")
        print("1. Inspect a process")
        print("2. Terminate a process")
        print("3. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            pid = get_pid()
            if pid is not None:
                inspect_process(pid)

        elif choice == "2":
            pid = get_pid()
            if pid is not None:
                terminate_process(pid)

        elif choice == "3":
            print("Exiting Process Manager...")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    run_process_manager()