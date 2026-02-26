from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.user import User, RoleEnum
from app.security.auth import get_password_hash

def init_admin():
    db: Session = SessionLocal()
    try:
        user = db.query(User).filter(User.username == "admin").first()
        if not user:
            print("Creating default admin user...")
            admin_user = User(
                username="admin",
                password_hash=get_password_hash("admin123"), # Default password
                role=RoleEnum.ADMIN,
                is_active=True,
            )
            db.add(admin_user)
            db.commit()
            print("Admin user created successfully: admin / admin123")
        else:
            print("Admin user already exists.")
    finally:
        db.close()

if __name__ == "__main__":
    init_admin()
