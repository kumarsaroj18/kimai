# Kimai Docker Setup

Complete Docker setup for running Kimai with all dependencies.

## Quick Start

### One-Command Setup

```bash
./setup-docker.sh
```

This script will:
- Create `.env` file with secure credentials
- Build Docker images
- Start all services (MariaDB, PHP-FPM, Nginx)
- Initialize the database
- Create an admin user (username: `admin`, password: `admin`)

### Access the Application

Open your browser and navigate to:
```
http://localhost:8080
```

**Default Login:**
- Username: `admin`
- Password: `admin`

## Services

The Docker Compose setup includes:

- **MariaDB 10.11** - Database server (port 3306)
- **PHP 8.3 FPM** - Application server
- **Nginx** - Web server (port 8080)

## Manual Setup

If you prefer manual control:

### 1. Build Images

```bash
docker-compose build
```

### 2. Start Services

```bash
docker-compose up -d
```

### 3. Initialize Database

```bash
docker-compose exec kimai php bin/console kimai:install
```

### 4. Create Admin User

```bash
docker-compose exec kimai php bin/console kimai:user:create admin admin@example.com ROLE_SUPER_ADMIN
```

## Management Commands

### View Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f kimai
docker-compose logs -f db
docker-compose logs -f nginx
```

### Stop Services

```bash
docker-compose stop
```

### Start Services

```bash
docker-compose start
```

### Restart Services

```bash
docker-compose restart
```

### Stop and Remove Containers

```bash
docker-compose down
```

### Stop and Remove Everything (including volumes)

```bash
docker-compose down -v
```

### Execute Commands in Container

```bash
# Access shell
docker-compose exec kimai sh

# Run Symfony commands
docker-compose exec kimai php bin/console <command>

# Create user
docker-compose exec kimai php bin/console kimai:user:create <username> <email> <role>

# List users
docker-compose exec kimai php bin/console kimai:user:list
```

## Database Access

### From Host Machine

```bash
mysql -h 127.0.0.1 -P 3306 -u kimai -p
# Password: kimai
```

### From Container

```bash
docker-compose exec db mysql -u kimai -p kimai
# Password: kimai
```

## Volumes

Persistent data is stored in Docker volumes:

- `db_data` - Database files
- `kimai_var` - Application cache and logs

### Backup Database

```bash
docker-compose exec db mysqldump -u kimai -pkimai kimai > backup.sql
```

### Restore Database

```bash
docker-compose exec -T db mysql -u kimai -pkimai kimai < backup.sql
```

## Environment Variables

Edit `.env` file to customize:

```env
DATABASE_URL=mysql://kimai:kimai@db:3306/kimai?charset=utf8mb4&serverVersion=10.11-MariaDB
APP_ENV=prod
APP_SECRET=your_secret_key
MAILER_FROM=kimai@example.com
MAILER_URL=null://null
```

## Troubleshooting

### Container won't start

```bash
# Check logs
docker-compose logs

# Rebuild images
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Database connection issues

```bash
# Check database is running
docker-compose ps

# Check database logs
docker-compose logs db

# Restart database
docker-compose restart db
```

### Permission issues

```bash
docker-compose exec kimai chmod -R 777 var/
```

### Clear cache

```bash
docker-compose exec kimai php bin/console cache:clear
```

## Development Mode

To run in development mode:

1. Edit `.env`:
   ```env
   APP_ENV=dev
   ```

2. Rebuild and restart:
   ```bash
   docker-compose down
   docker-compose up -d
   ```

## Production Considerations

For production deployment:

1. Change default passwords
2. Use proper SSL/TLS certificates
3. Configure proper backup strategy
4. Set `APP_ENV=prod`
5. Use strong `APP_SECRET`
6. Configure proper email settings
7. Set up monitoring and logging

## File Structure

```
.
├── docker/
│   ├── Dockerfile          # PHP-FPM image
│   └── nginx.conf          # Nginx configuration
├── docker-compose.yml      # Docker Compose configuration
├── setup-docker.sh         # Automated setup script
└── .env                    # Environment variables
```

## Support

For issues and questions:
- GitHub: https://github.com/kimai/kimai
- Documentation: https://www.kimai.org/documentation/
