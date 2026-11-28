# Dockerfile Multi-Stage para Sistema Bancario Modular de Alta Seguridad
# PHP 8.2 FPM + Nginx + Node.js para Vite
FROM php:8.2-fpm-alpine AS base

# Instalar dependencias del sistema y extensiones de PHP necesarias
RUN apk add --no-cache \
    curl \
    git \
    libpng-dev \
    libxml2-dev \
    zip \
    unzip \
    postgresql-dev \
    libzip-dev \
    oniguruma-dev \
    nginx \
    supervisor

# Instalar extensiones de PHP para transacciones bancarias de alta precisión
RUN docker-php-ext-install pdo pdo_pgsql pgsql bcmath gd zip opcache

# Instalar Composer
COPY --from=composer:2 /usr/bin/composer /usr/bin/composer

WORKDIR /var/www/html

# Copiar archivos de dependencias de Composer
COPY composer.json composer.lock ./
RUN composer install --no-dev --no-scripts --no-autoloader --prefer-dist

# Copiar el código fuente completo
COPY . .

# Generar autoloader optimizado
RUN composer dump-autoload --optimize --no-dev

# Permisos para storage y bootstrap/cache
RUN chown -R www-data:www-data /var/www/html/storage /var/www/html/bootstrap/cache \
    && chmod -R 775 /var/www/html/storage /var/www/html/bootstrap/cache

EXPOSE 80 9000

CMD ["php-fpm"]
