from fastapi import APIRouter, Depends, HTTPException
from typing import List, Any
from sqlalchemy.orm import Session

from app.api import deps
from app.schemas.service import ServiceStateResponse
from app.models.service import ServiceState, ServiceTypeEnum
from app.services import ftp, samba

router = APIRouter()

@router.get("/", response_model=List[ServiceStateResponse])
def get_services(
    db: Session = Depends(deps.get_db),
    current_user = Depends(deps.get_current_active_admin)
) -> Any:
    services = db.query(ServiceState).all()
    # Synchronize realtime status
    for svc in services:
        if svc.service_name == ServiceTypeEnum.VSFTPD:
            svc.is_running = ftp.status()
        elif svc.service_name == ServiceTypeEnum.SMBD:
            svc.is_running = samba.status()
    db.commit()
    return services

@router.post("/{service_name}/install")
def install_service(
    service_name: ServiceTypeEnum,
    db: Session = Depends(deps.get_db),
    current_user = Depends(deps.get_current_active_admin)
):
    success = False
    if service_name == ServiceTypeEnum.VSFTPD:
        success = ftp.install()
    elif service_name == ServiceTypeEnum.SMBD:
        success = samba.install()
    else:
        raise HTTPException(status_code=400, detail="Service not implemented yet.")
    
    if success:
        svc = db.query(ServiceState).filter(ServiceState.service_name == service_name).first()
        if not svc:
            svc = ServiceState(service_name=service_name, is_installed=True, is_running=True)
            db.add(svc)
        else:
            svc.is_installed = True
            svc.is_running = True
        db.commit()
        return {"message": f"{service_name.value} installed successfully"}
    raise HTTPException(status_code=500, detail="Failed to install service")
