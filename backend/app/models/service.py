from sqlalchemy import Column, Integer, String, Boolean, Enum
import enum
from app.database import Base

class ServiceTypeEnum(str, enum.Enum):
    VSFTPD = "vsftpd"
    SSHD = "sshd"
    SMBD = "smbd"
    NFS_SERVER = "nfs-server"
    NGINX = "nginx"

class ServiceState(Base):
    __tablename__ = "services_state"

    id = Column(Integer, primary_key=True, index=True)
    service_name = Column(Enum(ServiceTypeEnum), unique=True, nullable=False)
    is_installed = Column(Boolean, default=False)
    is_running = Column(Boolean, default=False)
