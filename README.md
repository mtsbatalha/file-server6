# Secure File Server Manager

A professional, modular, and secure File Server Management system acting as a DevOps orchestration layer with a Web Dashboard.

## Features
- **Modular Services**: Install and manage vsftpd, Samba, OpenSSH, and NFS independently.
- **Web Dashboard**: Modern React + Tailwind UI to manage services, users, and monitoring.
- **Automated Hardening**: Automatic configurations for firewall (UFW), fail2ban, and secure permissions.
- **RBAC Ready**: Built-in Admin, Operator, and Auditor roles.

## Architecture
- **Backend**: FastAPI + SQLite/PostgreSQL
- **Frontend**: React 18 + Vite + TailwindCSS
- **Communication**: REST API + JWT Authentication

## Installation (Native)
*Requires Debian/Ubuntu or RHEL/AlmaLinux*

1. **Backend**:
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m app.create_admin # Creates default admin:admin123
# Run via root/sudo to allow the subprocess manager to control specific things
sudo uvicorn app.main:app --host 0.0.0.0 --port 8000
```

2. **Frontend**:
```bash
cd frontend
npm install
npm run dev
```

## Docker Deployment
```bash
docker-compose up -d --build
```
> **Warning**: The backend container runs in `privileged` mode with `network_mode: host` to manage host services (Systemd, UFW, Users).

## API Documentation
Once running, visit `http://localhost:8000/docs` to view the comprehensive Swagger OpenAPI documentation.
