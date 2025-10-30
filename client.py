import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client_address = (socket.gethostname(),12345)

client_socket.connect(client_address)

message = "Hello, Server. This is the Client"
client_socket.send(message.encode('utf-8'))

data = client_socket.recv(1024) #1024 bytes
print(f"Receieved: {data.decode('utf-8')}")

client_socket.close()