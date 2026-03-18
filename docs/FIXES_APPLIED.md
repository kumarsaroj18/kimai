# Fixes Applied to Docker Setup

## Issues Fixed

### 1. MariaDB Version Format Error
**Error**: `Invalid platform version "10.11-MariaDB" specified`

**Fix**: Changed MariaDB version format from `10.11-MariaDB` to `10.11.0-MariaDB` in:
- `docker/Dockerfile`
- `docker-compose.yml`
- `setup-docker.sh`
- `build.sh`

The correct format is: `<major>.<minor>.<patch>-MariaDB`

### 2. PHP Memory Exhaustion
**Error**: `Fatal error: Allowed memory size of 134217728 bytes exhausted`

**Fix**: Increased PHP memory limit from default 128M to 512M by adding to `docker/Dockerfile`:
```dockerfile
RUN echo "memory_limit = 512M" > /usr/local/etc/php/conf.d/memory-limit.ini
```

### 3. Docker Compose Version Warning
**Warning**: `the attribute 'version' is obsolete`

**Fix**: Removed `version: '3.8'` from `docker-compose.yml` as it's no longer needed in modern Docker Compose.

### 4. Password Length Validation
**Error**: `plainPassword: This value is too short. It should have 8 characters or more`

**Fix**: Changed default admin password from `admin` to `admin123` in:
- `setup-docker.sh`
- `Makefile`
- All documentation files

## Current Configuration

### Default Credentials
- **Username**: `admin`
- **Password**: `admin123`
- **Email**: `admin@example.com`

### Service Ports
- **Web**: http://localhost:8080
- **Database**: localhost:3306

### PHP Configuration
- **Memory Limit**: 512M
- **Environment**: Production (prod)

### Database Configuration
- **Version**: MariaDB 10.11.0
- **Database**: kimai
- **User**: kimai
- **Password**: kimai

## Verification

All services are running successfully:
```bash
docker-compose ps
```

Access the application at: http://localhost:8080
