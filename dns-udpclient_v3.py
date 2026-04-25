import socket
import sys

if len(sys.argv) < 3:
    print('usage: python udpclient.py <IP address> <Port number>')
    sys.exit()

# Create a UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_address = (sys.argv[1], int(sys.argv[2]))
userinput = input("Please enter host: ")
message = userinput.encode()

try:
    # Send data
    sent = sock.sendto(message, server_address)

    # Print client port number assigned by OS
    local_ip, local_port = sock.getsockname()
    print('Client port number:', local_port)

    # Receive response
    data, server = sock.recvfrom(4096)
    print('IP (from server): %s' % data.decode())

finally:
    print('closing socket')
    sock.close()
