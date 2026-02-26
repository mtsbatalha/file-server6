from pydantic import BaseModel
from typing import Optional
from app.models.user import RoleEnum

class UserBase(BaseModel):
    username: str
    role: Optional[RoleEnum] = RoleEnum.OPERADOR
    is_active: Optional[bool] = True

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    password: Optional[str] = None
    role: Optional[RoleEnum] = None
    is_active: Optional[bool] = None

class UserResponse(UserBase):
    id: int
    
    class Config:
        from_attributes = True

class SystemAccountBase(BaseModel):
    username: str
    home_dir: str
    has_ftp: Optional[bool] = False
    has_smb: Optional[bool] = False
    quota_limit_mb: Optional[int] = 0

class SystemAccountCreate(SystemAccountBase):
    password: str # Required for system creation

class SystemAccountResponse(SystemAccountBase):
    id: int

    class Config:
        from_attributes = True
