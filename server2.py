#udp server
import socket
port = 1235
ip = '127.0.0.1'
with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as s:
    s.bind((ip,port))
    print(f"UDP Server listening on {ip}:{port}")
    data, addr = s.recvfrom(1024)
    print(f"Received data: {data.decode()} from {addr}")
    s.sendto(data, addr)
    