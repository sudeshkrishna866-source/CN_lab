import socket

# Server IP address and port number
HOST = "127.0.0.1"
PORT = 5000

# Create a TCP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

try:
    # Connect to DNS server
    client_socket.connect((HOST, PORT))

    # Accept domain name from user
    domain = input("Enter domain name: ").strip()

    # Send domain name to server
    client_socket.sendall(domain.encode())

    # Receive IP address from server
    response = client_socket.recv(4096).decode()

    # Display result
    print("\nDNS Resolution Result:")
    print(response)

except ConnectionRefusedError:
    print("Error: DNS server is not running.")
except OSError as error:
    print("Network error:", error)
finally:
# Close connection
    client_socket.close()




# Output:
# Enter domain name: www.google.com

# DNS Resolution Result:
# IP Address(es): 142.251.151.119, 142.251.152.119, 142.251.154.119, 142.251.157.119, 142.251.156.119, 142.251.155.119, 142.251.150.119, 142.251.153.119
