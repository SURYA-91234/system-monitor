# System Monitor and Network Diagnostic Tool

A Python-based system monitoring and network diagnostics application built to explore operating-system concepts, process management, resource utilization, network communication, and concurrent programming.

## Features

### 1. Process Monitoring
- Displays running processes.
- Shows PID, process name, CPU usage, and memory consumption.
- Sorts processes by CPU utilization.
- Live monitoring dashboard.

### 2. Process Management
- Inspect process details.
- View process status, creation time, and memory usage.
- Terminate processes with user confirmation.
- Handles missing processes and permission errors.

### 3. CPU and RAM Monitoring
- Tracks overall CPU utilization.
- Displays RAM usage and availability.
- Monitors individual CPU core utilization.
- Provides resource usage alerts.

### 4. Disk Monitoring
- Displays mounted disk partitions.
- Tracks total, used, and free disk space.
- Provides low-storage alerts.
- Measures disk read/write throughput.

### 5. Network Monitoring
- Displays network interfaces and IP/MAC addresses.
- Tracks sent and received traffic.
- Measures upload and download speeds.
- Displays TCP and UDP connection statistics.

### 6. Network Diagnostics
- DNS lookup.
- Host reachability using ping.
- TCP port availability checks.
- TCP connection latency measurement.

### 7. Concurrent Network Monitoring
- Checks multiple servers using TCP sockets.
- Compares sequential and concurrent execution.
- Uses multithreading for concurrent network checks.
- Uses thread-safe result collection with `queue.Queue`.

### 8. TCP Client-Server Communication
- Implements a TCP server using Python sockets.
- Implements a TCP client.
- Supports bidirectional message exchange.
- Handles multiple simultaneous client connections using threads.

## Technologies Used

- Python
- psutil
- Socket Programming
- Multithreading
- Queue
- Subprocess
- Git

## Project Structure

```text
system-monitor/
├── main.py
├── process_monitor.py
├── process_manager.py
├── system_metrics.py
├── disk_monitor.py
├── network_monitor.py
├── network_diagnostics.py
├── concurrent_monitor.py
├── server.py
├── client.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd system-monitor
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\Activate