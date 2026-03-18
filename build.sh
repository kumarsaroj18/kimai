#!/bin/bash
set -e

echo "🚀 Building Kimai Application..."

# Check prerequisites
command -v composer >/dev/null 2>&1 || { echo "❌ Composer not found"; exit 1; }
command -v yarn >/dev/null 2>&1 || { echo "❌ Yarn not found"; exit 1; }

# Create .env if not exists
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cp .env.dist .env
    sed -i.bak 's|DATABASE_URL=.*|DATABASE_URL=mysql://kimai:kimai@db:3306/kimai?charset=utf8mb4\&serverVersion=10.11.0-MariaDB|g' .env
    sed -i.bak 's|APP_SECRET=.*|APP_SECRET='$(openssl rand -base64 32)'|g' .env
    rm .env.bak
fi

# Install PHP dependencies
echo "📦 Installing PHP dependencies..."
composer install --no-dev --optimize-autoloader

# Install Node dependencies
echo "📦 Installing Node dependencies..."
yarn install

# Build frontend assets
echo "🎨 Building frontend assets..."
yarn build

# Set permissions
echo "🔐 Setting permissions..."
chmod -R 777 var/

echo "✅ Build complete!"
echo ""
echo "Next steps:"
echo "  1. docker-compose up -d"
echo "  2. docker-compose exec kimai php bin/console kimai:install"
echo "  3. docker-compose exec kimai php bin/console kimai:user:create admin admin@example.com ROLE_SUPER_ADMIN"
