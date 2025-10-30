#1. import socket module
import socket

#2. create a socket (TCP)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#3. Bind the socket to a specific address and port
server_address = (socket.gethostname(),12345) #gets socket IP address, and port number i.e port =12345
server_socket.bind(server_address)

#4. listen for incoming connections
server_socket.listen(5)
print("Waiting for a connection...")
client_socket, client_address = server_socket.accept()
print(f"Connection established with {client_address}")

#5. Receive
data = client_socket.recv(1024) #(buffer size) 1024 bytes to be sent
print(f"Received: {data.decode('utf-8')}")

#6. send response back to the client
response = "Hello, Client. This is the Server"
client_socket.send(response.encode('utf-8'))

#7. Close conn
client_socket.close()
server_socket.close()