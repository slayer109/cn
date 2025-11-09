import socket

port = 1234
ip = '127.0.0.1'

with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.bind((ip,port))
    s.listen()
    print(f"Server listening on {ip}:{port}")
    conn, addr = s.accept()
    with conn:
        data = conn.recv(1024)
        print(f"Received data: {data.decode()}")
        conn.sendall(data)
        