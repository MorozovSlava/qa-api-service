# QA API Service

API-сервис для вопросов и ответов, построенный на Django REST Framework.

## 🚀 Функциональность

### Модели
- **Question** - вопросы с текстом и датой создания
- **Answer** - ответы на вопросы с привязкой к пользователю

### API Endpoints

#### Вопросы
- `GET /api/questions/` - список всех вопросов
- `POST /api/questions/` - создать новый вопрос
- `GET /api/questions/{id}/` - получить вопрос и все ответы на него
- `DELETE /api/questions/{id}/` - удалить вопрос (вместе с ответами)

#### Ответы
- `POST /api/questions/{id}/answers/` - добавить ответ к вопросу
- `GET /api/answers/{id}/` - получить конкретный ответ
- `DELETE /api/answers/{id}/` - удалить ответ

## 🛠 Технологии

- Python 3.11
- Django 4.2
- Django REST Framework
- PostgreSQL
- Docker & Docker Compose
- Pytest

## 📦 Запуск проекта

### Требования
- Docker
- Docker Compose

### Быстрый запуск

1. Клонируйте репозиторий:
git clone 
cd qa_api_service
2. Запустите проект:
docker-compose up --build
3. Приложение будет доступно по адресу: http://localhost:8000