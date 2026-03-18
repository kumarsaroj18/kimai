#!/bin/bash
set -e

echo "🚀 Kimai Docker Setup Script"
echo "=============================="
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Docker
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker not found. Please install Docker first.${NC}"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo -e "${RED}❌ Docker Compose not found. Please install Docker Compose first.${NC}"
    exit 1
fi

# Generate APP_SECRET if not exists
if [ ! -f .env ]; then
    echo -e "${YELLOW}📝 Creating .env file...${NC}"
    APP_SECRET=$(openssl rand -base64 32 | tr -d '\n')
    cat > .env << EOF
DATABASE_URL=mysql://kimai:kimai@db:3306/kimai?charset=utf8mb4&serverVersion=10.11.0-MariaDB
APP_ENV=prod
APP_SECRET=${APP_SECRET}
MAILER_FROM=kimai@example.com
MAILER_URL=null://null
TRUSTED_HOSTS=localhost|nginx
EOF
    echo -e "${GREEN}✅ .env file created${NC}"
else
    echo -e "${GREEN}✅ .env file already exists${NC}"
fi

# Build and start containers
echo ""
echo -e "${YELLOW}🐳 Building Docker images...${NC}"
docker-compose build

echo ""
echo -e "${YELLOW}🚀 Starting containers...${NC}"
docker-compose up -d

echo ""
echo -e "${YELLOW}⏳ Waiting for database to be ready...${NC}"
sleep 10

# Install Kimai
echo ""
echo -e "${YELLOW}📦 Installing Kimai...${NC}"
docker-compose exec -T kimai php bin/console kimai:install --no-interaction

# Create admin user
echo ""
echo -e "${YELLOW}👤 Creating admin user...${NC}"
echo -e "${GREEN}Username: admin${NC}"
echo -e "${GREEN}Email: admin@example.com${NC}"
echo -e "${GREEN}Password: admin123${NC}"
docker-compose exec -T kimai php bin/console kimai:user:create admin admin@example.com ROLE_SUPER_ADMIN admin123

echo ""
echo -e "${GREEN}✅ Setup complete!${NC}"
echo ""
echo "=============================="
echo -e "${GREEN}🎉 Kimai is now running!${NC}"
echo "=============================="
echo ""
echo "Access the application at: http://localhost:8080"
echo ""
echo "Login credentials:"
echo "  Username: admin"
echo "  Password: admin123"
echo ""
echo "Documentation:"
echo "  docs/README_DOCKER.md    # Complete Docker guide"
echo "  docs/QUICKSTART.md       # Quick reference"
echo "  docs/LOCAL_SETUP.md      # Local development setup"
echo ""
echo "Useful commands:"
echo "  docker-compose logs -f        # View logs"
echo "  docker-compose stop           # Stop containers"
echo "  docker-compose start          # Start containers"
echo "  docker-compose down           # Stop and remove containers"
echo "  docker-compose down -v        # Stop and remove containers + volumes"
echo ""
