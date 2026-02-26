from app.utils.shell import run_command

def start_service(service_name: str) -> bool:
    try:
        run_command(["sudo", "systemctl", "start", service_name])
        return True
    except Exception:
        return False

def stop_service(service_name: str) -> bool:
    try:
        run_command(["sudo", "systemctl", "stop", service_name])
        return True
    except Exception:
        return False

def restart_service(service_name: str) -> bool:
    try:
        run_command(["sudo", "systemctl", "restart", service_name])
        return True
    except Exception:
        return False

def enable_service(service_name: str) -> bool:
    try:
        run_command(["sudo", "systemctl", "enable", service_name])
        return True
    except Exception:
        return False

def disable_service(service_name: str) -> bool:
    try:
        run_command(["sudo", "systemctl", "disable", service_name])
        return True
    except Exception:
        return False

def is_active(service_name: str) -> bool:
    try:
        code, stdout, stderr = run_command(["systemctl", "is-active", service_name], check=False)
        return stdout.strip() == "active"
    except Exception:
        return False
