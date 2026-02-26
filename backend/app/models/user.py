from sqlalchemy import Column, Integer, String, Boolean, Enum
import enum
from app.database import Base

class RoleEnum(str, enum.Enum):
    ADMIN = "Admin"
    OPERADOR = "Operador"
    AUDITOR = "Auditor"

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(Enum(RoleEnum), default=RoleEnum.OPERADOR, nullable=False)
    is_active = Column(Boolean, default=True)

class SystemAccount(Base):
    __tablename__ = "system_accounts"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    home_dir = Column(String, nullable=False)
    has_ftp = Column(Boolean, default=False)
    has_smb = Column(Boolean, default=False)
    quota_limit_mb = Column(Integer, default=0)
