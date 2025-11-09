#udp client
import socket
port = 1235
ip = '127.0.0.1'
with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as s:
    message = "Hello, UDP Server!"
    s.sendto(message.encode(), (ip, port))
    data, addr = s.recvfrom(1024)
    print(f"Received from server: {data.decode()}")
    