import socket

host = input("Enter IP Address: ")

ports = [20, 21, 22, 23, 25, 53, 80, 110, 143, 443]

print("\nScanning...\n")

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((host, port))

    if result == 0:
        print(f"Port {port} : OPEN")
    else:
        print(f"Port {port} : CLOSED")

    s.close()