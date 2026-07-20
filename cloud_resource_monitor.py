import platform
import socket
import psutil
from datetime import datetime

print("=" * 50)
print("        CLOUD RESOURCE MONITOR")
print("=" * 50)

print(f"Date & Time : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
print(f"Hostname    : {socket.gethostname()}")
print(f"IP Address  : {socket.gethostbyname(socket.gethostname())}")
print(f"OS          : {platform.system()} {platform.release()}")
print(f"Processor   : {platform.processor()}")

print("\n------ CPU ------")
print(f"CPU Usage   : {psutil.cpu_percent(interval=1)} %")

print("\n------ MEMORY ------")
memory = psutil.virtual_memory()
print(f"Total RAM   : {memory.total / (1024**3):.2f} GB")
print(f"Used RAM    : {memory.used / (1024**3):.2f} GB")
print(f"RAM Usage   : {memory.percent} %")

print("\n------ DISK ------")
disk = psutil.disk_usage('/')
print(f"Total Disk  : {disk.total / (1024**3):.2f} GB")
print(f"Used Disk   : {disk.used / (1024**3):.2f} GB")
print(f"Free Disk   : {disk.free / (1024**3):.2f} GB")
print(f"Disk Usage  : {disk.percent} %")

print("=" * 50)

# Save report to a log file
with open("system_report.txt", "w") as file:
    file.write("CLOUD RESOURCE MONITOR REPORT\n")
    file.write("=" * 40 + "\n")
    file.write(f"Date & Time : {datetime.now()}\n")
    file.write(f"Hostname    : {socket.gethostname()}\n")
    file.write(f"IP Address  : {socket.gethostbyname(socket.gethostname())}\n")
    file.write(f"OS          : {platform.system()} {platform.release()}\n")
    file.write(f"Processor   : {platform.processor()}\n")
    file.write(f"CPU Usage   : {psutil.cpu_percent()}%\n")
    file.write(f"RAM Usage   : {memory.percent}%\n")
    file.write(f"Disk Usage  : {disk.percent}%\n")

print("\n✔ System report saved as 'system_report.txt'")