from pydantic import BaseModel
from typing import Optional
from app.models.service import ServiceTypeEnum

class ServiceStateBase(BaseModel):
    service_name: ServiceTypeEnum
    is_installed: bool
    is_running: bool

class ServiceStateResponse(ServiceStateBase):
    id: int

    class Config:
        from_attributes = True
