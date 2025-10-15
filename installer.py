import os
import winreg

def create_temp_folder():
    temp_dir = os.getenv("TEMP")
    target_dir = os.path.join(temp_dir, "cyberIsGood")

    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
        print(f"Created temp folder at: {target_dir}")
    else:
        print(f"Temp folder already exists: {target_dir}")

def add_to_path():
    path = os.environ.get("PATH", "")
    new_path = r"C:\CyberIsGood"

    if new_path.lower() not in path.lower():
        os.system(f'setx PATH "{path};{new_path}"')
        print("Added C:\\CyberIsGood to PATH environment variable.")
    else:
        print("C:\\CyberIsGood already in PATH.")

def create_registry_keys():
    key_path = r"Software\CyberIsGood\Client"
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_path) as key:
        winreg.SetValueEx(key, "server_ip", 0, winreg.REG_SZ, "")
        winreg.SetValueEx(key, "server_port", 0, winreg.REG_SZ, "")
        winreg.SetValueEx(key, "file_index", 0, winreg.REG_DWORD, 1)
    print("Initialized client registry keys.")

if __name__ == "__main__":
    print("=== CyberIsGood Installer ===")
    create_temp_folder()
    add_to_path()
    create_registry_keys()
    print("Installation completed successfully.")
