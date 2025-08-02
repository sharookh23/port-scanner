import socket
import threading

target = input("Enter target IP or domain: ").strip()
ports_to_scan = range(1, 1025)
open_ports = []

def scan_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        result = s.connect_ex((target, port))
        if result == 0:
            print(f"[+] Port {port} is open")
            open_ports.append(port)
        s.close()
    except Exception:
        pass

print(f"\n🔍 Scanning {target}...\n")

threads = []
for port in ports_to_scan:
    t = threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("\n✅ Scan complete.")
if open_ports:
    print(f"Open ports: {open_ports}")
else:
    print("No open ports found.")
