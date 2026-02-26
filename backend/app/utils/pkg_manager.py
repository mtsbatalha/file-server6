import os
import shutil
from app.utils.shell import run_command

def detect_package_manager() -> str:
    if shutil.which("apt-get"):
        return "apt"
    elif shutil.which("dnf"):
        return "dnf"
    elif shutil.which("yum"):
        return "yum"
    else:
        raise RuntimeError("No supported package manager found (apt, dnf, yum)")

def install_package(package_name: str) -> bool:
    pm = detect_package_manager()
    env = os.environ.copy()
    
    if pm == "apt":
        env["DEBIAN_FRONTEND"] = "noninteractive"
        cmd = ["sudo", "apt-get", "install", "-y", package_name]
    elif pm in ["dnf", "yum"]:
        cmd = ["sudo", pm, "install", "-y", package_name]
    
    try:
        run_command(cmd) # Might need custom env passing in real production, skipping for prototype
        return True
    except Exception as e:
        return False

def remove_package(package_name: str) -> bool:
    pm = detect_package_manager()
    if pm == "apt":
        cmd = ["sudo", "apt-get", "remove", "-y", package_name]
    elif pm in ["dnf", "yum"]:
        cmd = ["sudo", pm, "remove", "-y", package_name]
    
    try:
        run_command(cmd)
        return True
    except Exception as e:
        return False
