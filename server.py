import socket
import winreg

HOST = "0.0.0.0"
PORT = 5555

def update_registry(ip):
    key_path = r"Software\CyberIsGood\Server\Ips"
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_path) as key:
        try:
            val, _ = winreg.QueryValueEx(key, ip)
            val += 1
        except FileNotFoundError:
            val = 1
        winreg.SetValueEx(key, ip, 0, winreg.REG_DWORD, val)
        return val

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Server listening on {HOST}:{PORT}")

    while True:
        conn, addr = s.accept()
        with conn:
            data = conn.recv(1024).decode()
            print(f"Received from {addr[0]}: {data}")
            count = update_registry(addr[0])
            conn.send(str(count).encode())
