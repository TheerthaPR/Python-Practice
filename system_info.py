import platform
import socket
import os

print("=" * 40)
print("      SYSTEM INFORMATION")
print("=" * 40)

print(f"Operating System : {platform.system()} {platform.release()}")
print(f"Machine          : {platform.machine()}")
print(f"Processor        : {platform.processor()}")
print(f"Hostname         : {socket.gethostname()}")
print(f"IP Address       : {socket.gethostbyname(socket.gethostname())}")
print(f"Python Version   : {platform.python_version()}")

print("=" * 40)