FROM python:3.12-alpine

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app1.py .

# Запускаем приложение от непривилегированного пользователя.
RUN adduser -D -H www
USER www

EXPOSE 8080

CMD ["python", "app1.py"]