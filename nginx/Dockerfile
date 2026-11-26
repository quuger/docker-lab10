FROM nginx:alpine

# Удаляем стандартную конфигурацию Nginx.
RUN rm -f /etc/nginx/conf.d/default.conf

# Копируем конфигурацию балансировщика.
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Копируем SSL-сертификат и соответствующий приватный ключ.
COPY www.example.com.crt /etc/nginx/certs/server.crt
COPY www.example.com.key /etc/nginx/certs/server.key