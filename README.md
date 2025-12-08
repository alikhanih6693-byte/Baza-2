# Online Learning Platform - Backend (FastAPI)

## Быстрый старт (Docker)
1. Скопируйте `.env.example` → `.env` и отредактируйте при необходимости.
2. Соберите и запустите все сервисы:
   ```bash
   docker-compose up --build -d
   ```
3. Перейдите в `http://localhost:8000/docs` для просмотра OpenAPI/Swagger.

## Миграции
Приложение создаёт таблицы автоматически при старте (`create_db_and_tables` в `app/db.py`). Для alembic дополнительно настройте `alembic.ini` и `sqlalchemy.url` при необходимости.

## Seed
Заполнение тестовыми данными рекомендуется через `/auth/register` или выполнить `seed.sql` внутри контейнера БД.

## Тесты
```bash
docker-compose exec backend pytest -q
```

## Примеры curl
Регистрация:
```bash
curl -X POST "http://localhost:8000/auth/register" -H "Content-Type: application/json" -d '{"email":"a@b.com","password":"pass","name":"A"}'
```

Логин:
```bash
curl -X POST "http://localhost:8000/auth/login" -d "username=a@b.com&password=pass"
```

Создание курса (требует авторизации):
```bash
curl -X POST "http://localhost:8000/courses/" -H "Authorization: Bearer <TOKEN>" -H "Content-Type: application/json" -d '{"title":"Course 1","description":"Desc","price":10}'
```

Создать платёж (mock):
```bash
curl -X POST "http://localhost:8000/payments/create" -H "Authorization: Bearer <TOKEN>" -H "Content-Type: application/json" -d '{"course_id":1,"amount":10}'
```
