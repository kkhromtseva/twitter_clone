# Описание сервиса
Бэкенд для сервиса микроблогов.  
Этот проект состоит из нескольких сервисов, включая FastAPI приложение, 
сервер Nginx и базы данных Postgres, работающих внутри контейнеров Docker.

## Пример визуала проекта
![img.jpg](app.jpg)


## Структура проекта

- `app`: FastAPI приложение.
- `nginx_server`: Сервер Nginx для маршрутизации и сервировки статических файлов.
- `production_db`: Основная база данных Postgres.
- `test_db`: Тестовая база данных Postgres.


## Используемые технологии

- Docker
- Docker Compose
- FastAPI
- Nginx
- Postgres

## Файловая структура


project_root/  
│  
├── src/  
├── static/  
├── tests/  
├── pyproject.toml  
├── docker-compose.yaml  
├── requirements.txt  
├── Dockerfile  
├── docker-compose.yml  
├── README.md

## Запуск проекта

1. Клонируйте репозиторий:  
`git clone https://gitlab.skillbox.ru/kseniia_khromtseva/python_advanced_diploma.git`
2. Постройте и запустите контейнеры:  
`docker-compose up --build`
3. Приложение будет доступно по адресу [http://localhost](http://localhost).

## Результаты выполнения тестов
![img.jpg](test_passed.jpg)

## Остановка проекта

Для остановки контейнеров выполните:

`docker-compose stop`

## Документация
После сборки и запуска приложения ознакомиться с документацией API можно по адресу: [http://localhost:8000/docs](http://localhost:8000)
![img.jpg](documentation.jpg)