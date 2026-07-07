# UMT-pythonweb-hw-08

REST API для зберігання та управління контактами на FastAPI, SQLAlchemy та PostgreSQL.

## Що реалізовано

- Створення контакту
- Отримання всіх контактів
- Отримання одного контакту за ID
- Оновлення контакту
- Видалення контакту
- Пошук за ім'ям, прізвищем або email через query-параметр
- Контакти з днями народження на найближчі 7 днів
- Swagger-документація
- Pydantic-схеми для валідації даних
- SQLAlchemy ORM
- PostgreSQL

## Запуск PostgreSQL через Docker

```bash
docker run --name contacts-postgres -p 5432:5432 -e POSTGRES_DB=contacts_db -e POSTGRES_PASSWORD=mysecretpassword -d postgres
```

Якщо контейнер уже існує, запустіть його:

```bash
docker start contacts-postgres
```

## Встановлення залежностей

```bash
pip install -r requirements.txt
```

## Налаштування `.env`

Створіть файл `.env` на основі `.env.example`:

```env
POSTGRES_DB=contacts_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=mysecretpassword
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
DATABASE_URL=postgresql://postgres:mysecretpassword@localhost:5432/contacts_db
```

## Запуск API

```bash
uvicorn main:app --reload
```

API буде доступне за адресою:

```text
http://127.0.0.1:8000
```

Swagger-документація:

```text
http://127.0.0.1:8000/docs
```

## Основні ендпоінти

```text
POST    /api/contacts/
GET     /api/contacts/
GET     /api/contacts/{contact_id}
PUT     /api/contacts/{contact_id}
DELETE  /api/contacts/{contact_id}
GET     /api/contacts/?query=value
GET     /api/contacts/birthdays
```

## Приклад створення контакту

```json
{
  "first_name": "Ivan",
  "last_name": "Petrenko",
  "email": "ivan.petrenko@example.com",
  "phone": "+380501112233",
  "birthday": "2000-07-15",
  "additional_data": "Friend from university"
}
```
