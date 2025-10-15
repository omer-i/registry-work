import socket
import winreg
import os
import random
import datetime
import time

key_path = r"Software\CyberIsGood\Client"


def init_registry():
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_path) as key:
        try:
            winreg.QueryValueEx(key, "server_ip")
        except FileNotFoundError:
            winreg.SetValueEx(key, "server_ip", 0, winreg.REG_SZ, "127.0.0.1")
            winreg.SetValueEx(key, "server_port", 0, winreg.REG_SZ, "5555")
        try:
            winreg.QueryValueEx(key, "file_index")
        except FileNotFoundError:
            winreg.SetValueEx(key, "file_index", 0, winreg.REG_DWORD, 1)
        try:
            winreg.QueryValueEx(key, "numbers_log")
        except FileNotFoundError:
            winreg.SetValueEx(key, "numbers_log", 0, winreg.REG_MULTI_SZ, [])


def get_server_info():
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_READ | winreg.KEY_WRITE) as key:
            ip, _ = winreg.QueryValueEx(key, "server_ip")
            port, _ = winreg.QueryValueEx(key, "server_port")

            if not ip or not port:
                raise FileNotFoundError
            return ip, int(port)
    except FileNotFoundError:
        ip = input("Enter server IP: ")
        port = int(input("Enter server PORT: "))
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_path) as key:
            winreg.SetValueEx(key, "server_ip", 0, winreg.REG_SZ, ip)
            winreg.SetValueEx(key, "server_port", 0, winreg.REG_SZ, str(port))
            winreg.SetValueEx(key, "file_index", 0, winreg.REG_DWORD, 1)
        return ip, port



def get_next_index():
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_READ | winreg.KEY_WRITE) as key:
        index, _ = winreg.QueryValueEx(key, "file_index")
        new_index = index + 1
        winreg.SetValueEx(key, "file_index", 0, winreg.REG_DWORD, new_index)
        return index


def log_number_in_registry(number):
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_READ | winreg.KEY_WRITE) as key:
        try:
            log, _ = winreg.QueryValueEx(key, "numbers_log")
        except FileNotFoundError:
            log = []
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"{timestamp} - {number}"
        log.append(entry)
        winreg.SetValueEx(key, "numbers_log", 0, winreg.REG_MULTI_SZ, log)


def clear_registry_log():
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_READ | winreg.KEY_WRITE) as key:
        winreg.SetValueEx(key, "numbers_log", 0, winreg.REG_MULTI_SZ, [])


def save_temp_file(numbers):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    temp_dir = os.path.join(base_dir, "temp")
    os.makedirs(temp_dir, exist_ok=True)

    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_READ | winreg.KEY_WRITE) as key:
        try:
            file_index, _ = winreg.QueryValueEx(key, "file_index")
        except FileNotFoundError:
            file_index = 1

        file_path = os.path.join(temp_dir, f"{file_index}.tmp")

        with open(file_path, "w") as f:
            for num, ts in numbers:
                f.write(f"{ts} - {num}\n")

        print(f"[INFO] Saved file: {file_path}")
        winreg.SetValueEx(key, "file_index", 0, winreg.REG_DWORD, file_index + 1)



if __name__ == "__main__":
    ip, port = get_server_info()
    numbers = []
    start_time = time.time()

    while True:
        num = random.randint(1, 10000)
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        numbers.append((num, timestamp))

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((ip, port))
            s.send(str(num).encode())
            resp = s.recv(1024).decode()
            print(f"Server says: this is your call #{resp}")

        if time.time() - start_time >= 3600:
            save_temp_file(numbers)
            numbers.clear()
            start_time = time.time()

        time.sleep(60)
