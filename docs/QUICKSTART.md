# Kimai - Quick Start Guide

## 🚀 One-Command Setup

```bash
./setup-docker.sh
```

Then open: **http://localhost:8080**

Login: `admin` / `admin`

---

## 📋 Using Makefile (Recommended)

```bash
make setup          # Complete setup
make up             # Start services
make down           # Stop services
make logs           # View logs
make shell          # Access container
make help           # Show all commands
```

---

## 🐳 Using Docker Compose

```bash
# Start
docker-compose up -d

# Initialize
docker-compose exec kimai php bin/console kimai:install

# Create admin
docker-compose exec kimai php bin/console kimai:user:create admin admin@example.com ROLE_SUPER_ADMIN

# Stop
docker-compose down
```

---

## 📚 Documentation

- [Local Setup Guide](docs/LOCAL_SETUP.md) - Complete local development setup
- [Docker Setup Guide](docs/DOCKER_SETUP.md) - Docker deployment guide

---

## 🛠️ Common Commands

```bash
# View logs
docker-compose logs -f

# Access shell
docker-compose exec kimai sh

# Clear cache
docker-compose exec kimai php bin/console cache:clear

# Create user
docker-compose exec kimai php bin/console kimai:user:create <user> <email> <role>

# Backup database
docker-compose exec db mysqldump -u kimai -pkimai kimai > backup.sql
```

---

## 🔧 Services

- **Web**: http://localhost:8080
- **Database**: localhost:3306 (user: `kimai`, pass: `kimai`)

---

## 📦 What's Included

- MariaDB 10.11
- PHP 8.3 FPM
- Nginx
- All PHP extensions
- Composer dependencies
- Built frontend assets
