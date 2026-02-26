from app.utils.shell import run_command
import os
import subprocess

def create_system_user(username: str, password: str, home_dir: str):
    # Ensure parent dir exists safely
    parent_dir = os.path.dirname(home_dir)
    if not os.path.exists(parent_dir):
        run_command(["sudo", "mkdir", "-p", parent_dir])
    
    # useradd -m -d /home_dir -s /bin/bash username
    run_command([
        "sudo", "useradd", "-m", "-d", home_dir, "-s", "/bin/bash", username
    ])
    
    # set password via chpasswd securely without exposing to ps args
    process = subprocess.Popen(['sudo', 'chpasswd'], stdin=subprocess.PIPE, text=True)
    process.communicate(f"{username}:{password}")
    
    if process.returncode != 0:
        raise RuntimeError("Failed to set password for user")
    
    return True

def delete_system_user(username: str):
    run_command(["sudo", "userdel", "-r", username])
    return True
