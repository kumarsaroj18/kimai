.PHONY: help build up down restart logs shell db-shell install clean

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

setup: ## Complete setup (build, start, install, create admin)
	./setup-docker.sh

build: ## Build Docker images
	docker-compose build

up: ## Start all services
	docker-compose up -d

down: ## Stop all services
	docker-compose down

restart: ## Restart all services
	docker-compose restart

logs: ## View logs (all services)
	docker-compose logs -f

shell: ## Access Kimai container shell
	docker-compose exec kimai sh

db-shell: ## Access database shell
	docker-compose exec db mysql -u kimai -pkimai kimai

install: ## Install/update Kimai
	docker-compose exec kimai php bin/console kimai:install

user: ## Create admin user (username: admin, password: admin123)
	docker-compose exec kimai php bin/console kimai:user:create admin admin@example.com ROLE_SUPER_ADMIN admin123

cache-clear: ## Clear application cache
	docker-compose exec kimai php bin/console cache:clear

clean: ## Remove all containers and volumes
	docker-compose down -v

backup: ## Backup database
	docker-compose exec db mysqldump -u kimai -pkimai kimai > backup-$$(date +%Y%m%d-%H%M%S).sql

status: ## Show container status
	docker-compose ps
