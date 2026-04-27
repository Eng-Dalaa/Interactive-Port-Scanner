import socket

def port_scan(host, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        result = s.connect_ex((host, port))
        
        if result == 0:
            print(f"[+] Port {port:5} : OPEN ✅")
        else:
            print(f"[-] Port {port:5} : CLOSED ❌")
            
        s.close()
    except Exception as e:
        print(f"[!] Error scanning port {port}: {e}")

# Main Program
print("--- Interactive Port Scanner ---")

# Step 1: Get Target IP from User
target_host = input("Enter the Target IP (e.g., 127.0.0.1): ")

# Step 2: Define ports to scan
common_ports = [21, 22, 23, 80, 443, 8080]

print(f"\n--- Scanning Target: {target_host} ---")

for port in common_ports:
    port_scan(target_host, port)

print("\n--- Scan Completed ---")
