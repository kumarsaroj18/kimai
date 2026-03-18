# 🚀 Kimai Docker Setup - Complete Guide

## ⚡ Quick Start (One Command)

```bash
./setup-docker.sh
```

**That's it!** Open http://localhost:8080 and login with:
- Username: `admin`
- Password: `admin`

---

## 📦 What Gets Installed

The setup includes:
- ✅ MariaDB 10.11 database
- ✅ PHP 8.3 FPM with all required extensions
- ✅ Nginx web server
- ✅ Kimai application fully configured
- ✅ Admin user created
- ✅ Database initialized

---

## 🎯 Three Ways to Setup

### Method 1: Automated Script (Easiest)
```bash
./setup-docker.sh
```

### Method 2: Using Makefile
```bash
make setup
```

### Method 3: Manual Steps
```bash
docker-compose build
docker-compose up -d
docker-compose exec kimai php bin/console kimai:install
docker-compose exec kimai php bin/console kimai:user:create admin admin@example.com ROLE_SUPER_ADMIN
```

---

## 🛠️ Common Commands

### Using Makefile (Recommended)
```bash
make help           # Show all available commands
make up             # Start all services
make down           # Stop all services
make logs           # View logs
make shell          # Access container shell
make cache-clear    # Clear application cache
make backup         # Backup database
```

### Using Docker Compose
```bash
docker-compose up -d              # Start services
docker-compose down               # Stop services
docker-compose logs -f            # View logs
docker-compose ps                 # Show status
docker-compose restart            # Restart services
```

---

## 📊 Service Ports

| Service | Port | Access |
|---------|------|--------|
| Web Application | 8080 | http://localhost:8080 |
| Database | 3306 | localhost:3306 |

**Database Credentials:**
- Host: `localhost` (or `db` from within containers)
- Port: `3306`
- Database: `kimai`
- Username: `kimai`
- Password: `kimai`

---

## 📁 Project Structure

```
kimai/
├── build.sh              # Local build script
├── setup-docker.sh       # Automated Docker setup
├── docker-compose.yml    # Docker services configuration
├── Makefile             # Command shortcuts
├── docker/
│   ├── Dockerfile       # PHP-FPM image
│   └── nginx.conf       # Nginx configuration
└── docs/
    ├── LOCAL_SETUP.md   # Local development guide
    └── DOCKER_SETUP.md  # Docker deployment guide
```

---

## 🔧 Management

### View Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f kimai
docker-compose logs -f db
docker-compose logs -f nginx
```

### Access Container Shell
```bash
# Application container
docker-compose exec kimai sh

# Database container
docker-compose exec db sh
```

### Database Operations
```bash
# Access MySQL shell
docker-compose exec db mysql -u kimai -pkimai kimai

# Backup database
docker-compose exec db mysqldump -u kimai -pkimai kimai > backup.sql

# Restore database
docker-compose exec -T db mysql -u kimai -pkimai kimai < backup.sql
```

### User Management
```bash
# Create user
docker-compose exec kimai php bin/console kimai:user:create <username> <email> <role>

# List users
docker-compose exec kimai php bin/console kimai:user:list

# Change password
docker-compose exec kimai php bin/console kimai:user:password <username>
```

---

## 🔄 Updates

### Update Kimai
```bash
# Pull latest code
git pull

# Rebuild and restart
docker-compose down
docker-compose build
docker-compose up -d

# Run migrations
docker-compose exec kimai php bin/console kimai:install
```

---

## 🧹 Cleanup

### Stop and Remove Containers
```bash
docker-compose down
```

### Remove Everything (including data)
```bash
docker-compose down -v
```

### Remove Images
```bash
docker-compose down --rmi all
```

---

## 🐛 Troubleshooting

### Container Won't Start
```bash
# Check logs
docker-compose logs

# Rebuild from scratch
docker-compose down -v
docker-compose build --no-cache
docker-compose up -d
```

### Database Connection Error
```bash
# Check database is running
docker-compose ps

# Restart database
docker-compose restart db

# Wait for database to be ready
sleep 10
```

### Permission Issues
```bash
docker-compose exec kimai chmod -R 777 var/
```

### Clear Cache
```bash
docker-compose exec kimai php bin/console cache:clear
```

### Port Already in Use
Edit `docker-compose.yml` and change ports:
```yaml
nginx:
  ports:
    - "8081:80"  # Change 8080 to 8081
```

---

## 📚 Documentation

- **[Local Setup Guide](docs/LOCAL_SETUP.md)** - Complete local development setup
- **[Docker Setup Guide](docs/DOCKER_SETUP.md)** - Detailed Docker documentation
- **[Quick Start](QUICKSTART.md)** - Quick reference guide
- **[Official Docs](https://www.kimai.org/documentation/)** - Kimai documentation

---

## 🎓 Next Steps

After setup:
1. Login at http://localhost:8080
2. Configure system settings
3. Create customers and projects
4. Add team members
5. Start tracking time!

---

## 💡 Tips

- Use `make help` to see all available commands
- Check logs with `make logs` if something goes wrong
- Backup regularly with `make backup`
- Use development mode for testing: set `APP_ENV=dev` in `.env`

---

## 🆘 Support

- GitHub Issues: https://github.com/kimai/kimai/issues
- Documentation: https://www.kimai.org/documentation/
- Community: https://github.com/kimai/kimai/discussions

---

**Happy Time Tracking! ⏱️**
