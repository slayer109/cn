#tcp client
import socket
port = 1234
ip = '127.0.0.1'
with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.connect((ip,port))
    message = "Hello, Server!"
    s.sendall(message.encode())
    data = s.recv(1024)
    print(f"Received from server: {data.decode()}")
    