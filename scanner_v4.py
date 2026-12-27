import socket
import errno
print("Welcome to port scanner!")



def ask_port(message):
    while True:
        try:
            port = int(input(message))
            if 1 <= port <= 65535:
                return port
            print("Port is out of range")
        except ValueError:    
           print("Invalid port")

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

def get_banner(target_ip,port):
    try:    
        with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
            s.settimeout(3)
            result = s.connect_ex((target_ip,port))
            if result == 0:
                request = f"HEAD / HTTP/1.1\r\nHost: {target_ip}\r\nConnection: close\r\n\r\n"
                s.sendall(request.encode())
                reply = s.recv(1024)
                text = reply.decode(errors="ignore")
                for line in text.splitlines():
                    if line.startswith("Server"):
                        return line
          
    except OSError:
        pass
    return "unknown"

target_ip = input("Enter the target IP addr: ")
start = ask_port("Enter the port to start scan from: ")
stop = ask_port("Enter the port to stop scan on: ")

for port in range(start,stop + 1):
    status = scan_port(target_ip, port)
    if status == "open":
        banner = get_banner(target_ip,port)
        print(f"port {port} is {status} | {banner}")
