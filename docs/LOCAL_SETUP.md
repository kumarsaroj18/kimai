# Kimai Local Development Setup Guide

This guide provides complete step-by-step instructions for setting up and running Kimai locally on your development machine.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Installation Steps](#installation-steps)
3. [Database Setup](#database-setup)
4. [Environment Configuration](#environment-configuration)
5. [Installing Dependencies](#installing-dependencies)
6. [Building Frontend Assets](#building-frontend-assets)
7. [Database Initialization](#database-initialization)
8. [Creating Admin User](#creating-admin-user)
9. [Running the Application](#running-the-application)
10. [Troubleshooting](#troubleshooting)
11. [Development Commands](#development-commands)

---

## Prerequisites

Before you begin, ensure you have the following installed on your system:

### Required Software

- **PHP 8.1.3 or higher** (supports 8.1, 8.2, 8.3, 8.4, 8.5)
- **Composer** (latest version)
- **Node.js** (v16 or higher)
- **Yarn** (v4.5.3 or higher)
- **Git**
- **Database Server**: MariaDB 10.6+ or MySQL 8.4+

### Required PHP Extensions

Ensure the following PHP extensions are installed and enabled:

- `gd`
- `intl`
- `json`
- `mbstring`
- `pdo`
- `pdo_mysql`
- `tokenizer`
- `xml`
- `xsl`
- `zip`

### Verify PHP Extensions

```bash
php -m | grep -E 'gd|intl|json|mbstring|pdo|tokenizer|xml|xsl|zip'
```

---

## Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/kimai/kimai.git
cd kimai
```

Or if you've already cloned it:

```bash
cd /path/to/kimai
```

---

## Database Setup

### Option 1: Using MariaDB

```bash
# Install MariaDB (macOS)
brew install mariadb
brew services start mariadb

# Create database
mysql -u root -e "CREATE DATABASE kimai CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
mysql -u root -e "CREATE USER 'kimai'@'localhost' IDENTIFIED BY 'kimai_password';"
mysql -u root -e "GRANT ALL PRIVILEGES ON kimai.* TO 'kimai'@'localhost';"
mysql -u root -e "FLUSH PRIVILEGES;"
```

### Option 2: Using MySQL

```bash
# Install MySQL (macOS)
brew install mysql
brew services start mysql

# Create database
mysql -u root -e "CREATE DATABASE kimai CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
mysql -u root -e "CREATE USER 'kimai'@'localhost' IDENTIFIED BY 'kimai_password';"
mysql -u root -e "GRANT ALL PRIVILEGES ON kimai.* TO 'kimai'@'localhost';"
mysql -u root -e "FLUSH PRIVILEGES;"
```

### Option 3: Using Docker

```bash
docker run -d \
  --name kimai-db \
  -e MYSQL_ROOT_PASSWORD=root \
  -e MYSQL_DATABASE=kimai \
  -e MYSQL_USER=kimai \
  -e MYSQL_PASSWORD=kimai_password \
  -p 3306:3306 \
  mariadb:10.11
```

---

## Environment Configuration

### 1. Create Environment File

Copy the distribution environment file:

```bash
cp .env.dist .env
```

### 2. Configure Database Connection

Edit the `.env` file and update the `DATABASE_URL`:

**For MariaDB:**
```env
DATABASE_URL=mysql://kimai:kimai_password@127.0.0.1:3306/kimai?charset=utf8mb4&serverVersion=10.11-MariaDB
```

**For MySQL:**
```env
DATABASE_URL=mysql://kimai:kimai_password@127.0.0.1:3306/kimai?charset=utf8mb4&serverVersion=8.4
```

### 3. Set Application Secret

Generate a unique secret key:

```bash
# Generate a random secret
openssl rand -base64 32
```

Update in `.env`:
```env
APP_SECRET=your_generated_secret_here
```

### 4. Configure Email (Optional)

For local development, you can use a null mailer:

```env
MAILER_FROM=kimai@localhost
MAILER_URL=null://null
```

Or configure SMTP for testing:

```env
MAILER_FROM=kimai@example.com
MAILER_URL=smtp://localhost:1025
```

### 5. Set Environment Mode

For development:
```env
APP_ENV=dev
```

For production:
```env
APP_ENV=prod
```

---

## Installing Dependencies

### 1. Install PHP Dependencies

```bash
composer install
```

This will install all required PHP packages including Symfony, Doctrine, and other dependencies.

### 2. Install Node.js Dependencies

```bash
yarn install
```

This installs all frontend dependencies including Bootstrap, Chart.js, FullCalendar, and build tools.

---

## Building Frontend Assets

### Development Build (with source maps)

```bash
yarn dev
```

### Development Build with Watch Mode

For automatic rebuilding when files change:

```bash
yarn watch
```

### Production Build (optimized)

```bash
yarn build
```

### Development Server with Hot Reload

```bash
yarn dev-server
```

This starts a webpack dev server at `http://localhost:8080` with hot module replacement.

---

## Database Initialization

### 1. Run Installation Command

This command will create the database schema and run all migrations:

```bash
php bin/console kimai:install
```

This command performs:
- Database creation (if not exists)
- Running all Doctrine migrations
- Cache warming

### Alternative: Manual Migration

If you prefer to run migrations manually:

```bash
# Create database (if not exists)
php bin/console doctrine:database:create --if-not-exists

# Run migrations
php bin/console doctrine:migrations:migrate --no-interaction

# Clear and warm cache
php bin/console cache:clear
php bin/console cache:warmup
```

---

## Creating Admin User

### Create Your First Admin User

```bash
php bin/console kimai:user:create admin admin@example.com ROLE_SUPER_ADMIN
```

You'll be prompted to enter a password.

**Parameters:**
- `admin` - username
- `admin@example.com` - email address
- `ROLE_SUPER_ADMIN` - role (gives full admin access)

### Create Regular User

```bash
php bin/console kimai:user:create username user@example.com ROLE_USER
```

### List All Users

```bash
php bin/console kimai:user:list
```

---

## Running the Application

### Option 1: Symfony Local Server (Recommended for Development)

Install Symfony CLI if you haven't:

```bash
# macOS
brew install symfony-cli/tap/symfony-cli

# Or download from https://symfony.com/download
```

Start the server:

```bash
symfony server:start
```

Or run in background:

```bash
symfony server:start -d
```

Access the application at: **http://localhost:8000**

Stop the server:

```bash
symfony server:stop
```

### Option 2: PHP Built-in Server

```bash
php -S localhost:8000 -t public
```

Access the application at: **http://localhost:8000**

### Option 3: Using Docker Compose

If you prefer Docker for the entire stack:

```bash
docker-compose up -d
```

---

## Troubleshooting

### Permission Issues

If you encounter permission errors:

```bash
# Fix permissions for var directory
chmod -R 777 var/

# Or use the built-in script
./kimai.sh permission
```

### Cache Issues

Clear all caches:

```bash
php bin/console cache:clear
rm -rf var/cache/*
```

### Database Connection Issues

Test database connection:

```bash
php bin/console doctrine:query:sql "SELECT 1"
```

### Asset Build Issues

Clean and rebuild:

```bash
rm -rf node_modules
rm -rf public/build
yarn install
yarn build
```

### Check System Requirements

```bash
php bin/console about
```

### View Logs

```bash
tail -f var/log/dev.log
# or
tail -f var/log/prod.log
```

---

## Development Commands

### Useful Symfony Commands

```bash
# List all available commands
php bin/console list

# Check Kimai version
php bin/console kimai:version

# Validate database schema
php bin/console doctrine:schema:validate

# View routes
php bin/console debug:router

# Clear cache
php bin/console cache:clear

# Run tests
composer tests

# Run unit tests only
composer tests-unit

# Run integration tests
composer tests-integration

# Code style check
composer codestyle

# Fix code style
composer codestyle-fix

# Run PHPStan analysis
composer phpstan

# Lint YAML files
php bin/console lint:yaml config

# Lint Twig templates
php bin/console lint:twig templates

# Lint container
php bin/console lint:container
```

### User Management Commands

```bash
# Create user
php bin/console kimai:user:create <username> <email> <role>

# List users
php bin/console kimai:user:list

# Change password
php bin/console kimai:user:password <username>

# Promote user (add role)
php bin/console kimai:user:promote <username> <role>

# Demote user (remove role)
php bin/console kimai:user:demote <username> <role>

# Activate user
php bin/console kimai:user:activate <username>

# Deactivate user
php bin/console kimai:user:deactivate <username>

# Generate login link
php bin/console kimai:user:login-link <username>
```

### Development Reset Commands

```bash
# Reset development environment (WARNING: deletes all data)
php bin/console kimai:reset:dev

# Reset test environment
php bin/console kimai:reset:test
```

### Plugin Commands

```bash
# List installed plugins
php bin/console kimai:plugin

# Install plugins
php bin/console kimai:plugins --install
```

### Frontend Development

```bash
# Lint JavaScript
yarn lint

# Development build
yarn dev

# Watch for changes
yarn watch

# Production build
yarn build

# Dev server with hot reload
yarn dev-server
```

---

## Quick Start Summary

For a quick setup, run these commands in sequence:

```bash
# 1. Clone and navigate
git clone https://github.com/kimai/kimai.git
cd kimai

# 2. Setup environment
cp .env.dist .env
# Edit .env with your database credentials

# 3. Install dependencies
composer install
yarn install

# 4. Build assets
yarn build

# 5. Setup database
php bin/console kimai:install

# 6. Create admin user
php bin/console kimai:user:create admin admin@example.com ROLE_SUPER_ADMIN

# 7. Start server
symfony server:start
# or
php -S localhost:8000 -t public
```

Then open **http://localhost:8000** in your browser and login with your admin credentials.

---

## Additional Resources

- **Official Documentation**: https://www.kimai.org/documentation/
- **Developer Guide**: https://www.kimai.org/documentation/developers.html
- **API Documentation**: https://www.kimai.org/documentation/rest-api.html
- **Plugin Development**: https://www.kimai.org/documentation/plugins.html
- **GitHub Repository**: https://github.com/kimai/kimai
- **Community Forum**: https://github.com/kimai/kimai/discussions

---

## Development Tips

1. **Use Symfony CLI** for the best development experience with automatic PHP version detection and HTTPS support.

2. **Enable Debug Mode** by setting `APP_ENV=dev` in `.env` for detailed error messages and the Symfony profiler.

3. **Watch Mode** - Use `yarn watch` during frontend development to automatically rebuild assets on file changes.

4. **Database Fixtures** - Load test data for development:
   ```bash
   php bin/console doctrine:fixtures:load
   ```

5. **Xdebug** - Configure Xdebug for step debugging in your IDE.

6. **Code Quality** - Run `composer code-check` before committing to ensure code quality.

---

## Next Steps

After successfully running Kimai locally:

1. Explore the admin interface at `/admin`
2. Create customers, projects, and activities
3. Start tracking time
4. Configure system settings
5. Test API endpoints at `/api/doc`
6. Review the codebase structure
7. Check out the plugin system

Happy coding! 🎉
