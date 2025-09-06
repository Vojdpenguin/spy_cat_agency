# Spy Cat Agency

## Огляд

Spy Cat Agency (SCA) — система для управління шпигунськими котами, місіями та їхніми цілями. Мета проєкту: продемонструвати вміння будувати RESTful API, працювати з SQL-базами даних та інтегрувати сторонні сервіси.

Проєкт складається з:

- **Backend (FastAPI)** — API для котів, місій та цілей  
- **Frontend (Next.js)** — дашборд для CRUD котів

---

## Функціонал

### Backend

- CRUD для котів: створення, оновлення зарплати, видалення, перегляд списку та одного кота  
- Створення місій з цілями, призначення котів, оновлення нотаток, завершення цілей  
- Валідація породи кота через [TheCatAPI](https://api.thecatapi.com/v1/breeds)

### Frontend

- Список котів  
- Форма додавання нового кота  
- Редагування зарплати кота  
- Видалення кота  
- Обробка помилок API  

---

## Технології

- **Backend:** FastAPI, SQLAlchemy, PostgreSQL  
- **Frontend:** Next.js, TailwindCSS  
- **API інтеграція:** TheCatAPI  

---

## Запуск

### Backend

```bash
git clone <BE_REPO_URL>
cd spy-cat-agency-backend

poetry install
poetry shell

# Запуск сервера
uvicorn app.main:app --reload
```

- [Link postman collection](
https://web.postman.co/workspace/ff252601-5137-47ce-80ca-b54a1617f87d/collection/38128918-0816a362-2f78-4503-ae59-2c336ae7d9c0?action=share&source=copy-link&creator=38128918
)
