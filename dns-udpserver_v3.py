cat > ~/dns-python3/dns-udpserver_v3.py << 'EOF'
##
# python udpserver.py
# usage: python3 dns-udpserver_v3.py <7684>
# Name: Dipesh Neupane
# Student ID: 50900684
##

import socket
import sys
import time

cache = []
MAX_CACHE = 4

def get_time():
    """Returns current formatted time string."""
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())

def print_cache():
    """Print cache table in required format."""
    print("#: host name: ip address: current time : time in seconds")
    for i, entry in enumerate(cache):
        hostname, ip, t = entry
        readable_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(t))
        print(f"{i+1}: {hostname} : {ip} : {readable_time} : {int(t)}")
    for i in range(len(cache), 4):
        print(f"{i+1}: - : - : - : -")

def process_message(hostname):
    """
    Convert hostname to IP address using cache or DNS lookup (proxy).
    """
    ##### Start Edit code #####
    global cache, MAX_CACHE
    current_time = time.time()

    for entry in cache:
        if entry[0] == hostname:
            stored_time = entry[2]
            if current_time - stored_time <= 10:
                print(f"[Time: {get_time()}] Server has {hostname} in cache, valid")
                print_cache()
                return entry[1]
            else:
                print(f"[Time: {get_time()}] Server has {hostname} in cache, but invalid")
                print_cache()
                cache.remove(entry)
                break

    print(f"[Time: {get_time()}] Server has no {hostname} in a cache")
    print_cache()
    print(f"[Time: {get_time()}] Server requests to the DNS server")

    try:
        ip = socket.gethostbyname(hostname)
    except Exception:
        print(f"[Time: {get_time()}] DNS lookup failed for: {hostname}")
        return "0.0.0.0"

    print(f"[Time: {get_time()}] Server gets IP address ({ip})")

    if len(cache) >= MAX_CACHE:
        cache.pop(0)
    cache.append((hostname, ip, time.time()))

    print(f"[Time: {get_time()}] Server saves {hostname} {ip} in cache")
    print_cache()
    ##### End Edit Code #####

    return ip

if len(sys.argv) < 2:
    print('usage: python3 dns-udpserver_v3.py <Port number>')
    sys.exit()

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = ('0.0.0.0', int(sys.argv[1]))
sock.bind(server_address)

temp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
temp_sock.connect(("8.8.8.8", 80))
server_ip = temp_sock.getsockname()[0]
temp_sock.close()

print('Running Local DNS server...')
print('Server IP address:', server_ip)
print('Server port number:', server_address[1])

while True:
    print(f"\n[Time: {get_time()}] waiting to receive message")
    data, address = sock.recvfrom(4096)
    client_ip = address[0]
    client_port = address[1]
    print(f"[Time: {get_time()}] server received datagram from {client_ip}")
    print(f"[Time: {get_time()}] Server received {len(data)}/{len(data)} bytes: {data.decode().strip()}")
    print(f"[Time: {get_time()}] client port number: {client_port}")
    hostname = data.decode().strip()

    ##### Start Edit code #####
    result = process_message(hostname)
    data = result.encode()
    ##### End Edit Code #####

    if data:
        sent = sock.sendto(data, address)
        print(f"[Time: {get_time()}] Server sends {result} to the client")
        print(f"[Time: {get_time()}] sent {sent} bytes back to {address}")
EOF
