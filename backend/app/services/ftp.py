from app.utils.pkg_manager import install_package, remove_package
from app.utils.systemd import start_service, stop_service, restart_service, enable_service, disable_service, is_active

SERVICE_NAME = "vsftpd"
PACKAGE_NAME = "vsftpd"

def install():
    if install_package(PACKAGE_NAME):
        enable_service(SERVICE_NAME)
        start_service(SERVICE_NAME)
        return True
    return False

def uninstall():
    stop_service(SERVICE_NAME)
    disable_service(SERVICE_NAME)
    return remove_package(PACKAGE_NAME)

def status():
    return is_active(SERVICE_NAME)
