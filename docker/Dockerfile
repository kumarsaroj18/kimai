FROM php:8.3-fpm-alpine

# Install system dependencies
RUN apk add --no-cache \
    bash \
    git \
    zip \
    unzip \
    libzip-dev \
    libpng-dev \
    libjpeg-turbo-dev \
    freetype-dev \
    icu-dev \
    libxslt-dev \
    oniguruma-dev

# Install PHP extensions
RUN docker-php-ext-configure gd --with-freetype --with-jpeg \
    && docker-php-ext-install -j$(nproc) \
        gd \
        intl \
        pdo \
        pdo_mysql \
        zip \
        xsl \
        opcache

# Configure PHP memory limit
RUN echo "memory_limit = 512M" > /usr/local/etc/php/conf.d/memory-limit.ini

# Install Composer
COPY --from=composer:latest /usr/bin/composer /usr/bin/composer

# Set working directory
WORKDIR /opt/kimai

# Copy composer files first
COPY composer.json composer.lock symfony.lock ./

# Set DATABASE_URL for build (will be overridden at runtime)
ENV DATABASE_URL="mysql://kimai:kimai@db:3306/kimai?charset=utf8mb4&serverVersion=10.11.0-MariaDB"

# Install dependencies
RUN composer install --no-dev --optimize-autoloader --no-interaction --no-scripts

# Copy application files
COPY . .

# Run post-install scripts
RUN composer run-script post-install-cmd || true

# Set permissions
RUN mkdir -p var/cache var/log var/sessions \
    && chown -R www-data:www-data var/ \
    && chmod -R 777 var/

EXPOSE 9000

CMD ["php-fpm"]
