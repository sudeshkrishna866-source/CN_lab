import socket

# Create a TCP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# Server IP address and port number
HOST = "127.0.0.1"
PORT = 5000

# Bind socket to address
server_socket.bind((HOST, PORT))

# Listen for client connections
server_socket.listen(5)

print("DNS Server is running...")
print("Waiting for client connection...")

while True:
    # Accept client connection
    client_socket, address = server_socket.accept()
    print("Connected to:", address)

    try:
        # Receive domain name from client
        domain = client_socket.recv(1024).decode().strip()
        print("Received domain:", domain)

        # Resolve domain name into IPv4 addresses
        ip_addresses = socket.gethostbyname_ex(domain)[2]
        if ip_addresses:
            response = "IP Address(es): " + ", ".join(ip_addresses)
        else:
            response = "No IP address found."

    except socket.gaierror:
        response = "Error: Domain name could not be resolved."
    except UnicodeDecodeError:
        response = "Error: Invalid query received."

    # Send result to client
    client_socket.sendall(response.encode())
    print("Response sent:", response)

    # Close this client connection
    client_socket.close()




# Output:

# DNS Server is running...
# Waiting for client connection...
# Connected to: ('127.0.0.1', 65088)
# Received domain: www.google.com
# Response sent: IP Address(es): 142.251.151.119, 142.251.152.119, 142.251.154.119, 142.251.157.119, 142.251.156.119, 142.251.155.119, 142.251.150.119, 142.251.153.119
