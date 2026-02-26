from fastapi import APIRouter, Depends, HTTPException
from typing import List, Any
from sqlalchemy.orm import Session

from app.api import deps
from app.schemas.user import SystemAccountCreate, SystemAccountResponse
from app.models.user import SystemAccount
from app.services import user_manager

router = APIRouter()

@router.post("/system-accounts", response_model=SystemAccountResponse)
def create_system_account(
    account_in: SystemAccountCreate,
    db: Session = Depends(deps.get_db),
    current_user = Depends(deps.get_current_active_admin)
):
    exists = db.query(SystemAccount).filter(SystemAccount.username == account_in.username).first()
    if exists:
        raise HTTPException(status_code=400, detail="Account already exists")
    
    # Create on system level
    try:
        user_manager.create_system_user(
            username=account_in.username,
            password=account_in.password,
            home_dir=account_in.home_dir
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    # Save to db
    account = SystemAccount(
        username=account_in.username,
        home_dir=account_in.home_dir,
        has_ftp=account_in.has_ftp,
        has_smb=account_in.has_smb,
        quota_limit_mb=account_in.quota_limit_mb
    )
    db.add(account)
    db.commit()
    db.refresh(account)
    return account

@router.get("/system-accounts", response_model=List[SystemAccountResponse])
def get_system_accounts(
    db: Session = Depends(deps.get_db),
    current_user = Depends(deps.get_current_active_admin)
):
    return db.query(SystemAccount).all()
