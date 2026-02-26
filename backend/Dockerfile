FROM python:3.11-slim

# Install system dependencies required for system management inside the container
RUN apt-get update && apt-get install -y \
    sudo \
    systemd \
    ufw \
    samba \
    vsftpd \
    fail2ban \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

# Using host networking usually required for ufw/firewall management
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
