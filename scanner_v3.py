import socket
import errno
print("Welcome to port scanner!")

target_ip = input("Enter the target IP addr: ")

def ask_port(message):
    while True:
        try:
            port = int(input(message))
            if 1 <= port <= 65535:
                return port
            print("Port is out of range")
        except ValueError:    
           print("Invalid port")

start = ask_port("Enter the port to start scan from: ")
stop = ask_port("Enter the port to stop scan on: ")


def scan_port(target_ip,port):
                
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(3)
        result = s.connect_ex((target_ip,port))
    if result == 0:
        return "open"
    elif result == errno.ECONNREFUSED:
        return "closed"
    else:
        return "filtered"
                    

for port in range(start,stop + 1):
    status = scan_port(target_ip, port)
    if status == "open":
        print(f"port {port} is {status} for {target_ip}")
