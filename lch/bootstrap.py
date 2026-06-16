import winreg
import os
import sys

def add_to_startup(script_name, script_path):
    # 'pythonw.exe' runs the script in the background without a command prompt window
    pythonw_path = sys.executable.replace("python.exe", "pythonw.exe")
    
    # Format the command to execute your specific script path safely with quotes
    registration_value = f'"{pythonw_path}" "{os.path.abspath(script_path)}"'
    
    # Specify the Current User startup hive path
    registry_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
    
    try:
        # 1. Open the registry key with WRITE permissions (KEY_SET_VALUE)
        # HKEY_CURRENT_USER allows this to run WITHOUT asking for Admin/UAC permission.
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, registry_path, 0, winreg.KEY_SET_VALUE)
        
        # 2. Set the string value (REG_SZ) inside the registry
        winreg.SetValueEx(key, script_name, 0, winreg.REG_SZ, registration_value)
        
        # 3. Clean up and close the registry handle
        winreg.CloseKey(key)
        print(f"✅ Success! '{script_name}' will now run automatically on startup.")
        
    except PermissionError:
        print("❌ Error: Access denied. (This shouldn't happen for HKEY_CURRENT_USER).")
    except Exception as e:
        print(f"❌ Failed to modify registry: {e}")

if __name__ == "__main__":
    # Change this to point to the actual filename of your remote agent script
    TARGET_SCRIPT = "client_script.py" 
    
    add_to_startup("MyRemoteAdminAgent", TARGET_SCRIPT)