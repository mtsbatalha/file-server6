# Security Guidelines & Automated Hardening

This project heavily implements automated security configurations. This document highlights what the system enforces across modules.

## 1. Network & Firewall
Whenever a service is installed (e.g. `vsftpd`), the backend utilizes `ufw` or `firewalld` to strictly open only the necessary ports.
- **FTP**: Port 21 (and passive range)
- **Samba**: Port 445
- **SSH/SFTP**: Port 22
A `fail2ban` jail is automatically created and reloaded to monitor authentication logs against brute-force attacks.

## 2. Service-Specific Hardening
- **OpenSSH**: Root login is disabled, and password authentication might be optionally disabled in favor of key-based auth via the dashboard.
- **vsftpd**: Anonymous access is explicitly disabled. Chroot is forced for all virtual users. TLS/SSL configuration is recommended and enabled if certificates are present.
- **Samba**: Enforces SMB3 minimum protocol and restricts guest mapping.

## 3. Account Sandboxing
Users created via the System Users dashboard are `useradd` generated without standard shell access (`-s /bin/false` or clamped `/sbin/nologin`). Permissions on their configured `home_dir` strictly enforce standard Linux capabilities (`700` or `750`).

## 4. API Security
- Every request targeting service management passes through `JWT` validation.
- Subprocesses executed by the FastAPI server utilize secure `subprocess.run` list-commands (mitigating shell injections).
