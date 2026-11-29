# Expense Tracker API

Лабораторна робота №2: RESTful API для обліку витрат (User, Category, Record) із збереженням даних у пам'яті та колекція запитів Bruno.

Дані зберігаються лише в пам'яті процесу, тому після перезапуску сервера вони зникають.

## Запуск через Docker Compose

Потрібні Git, Docker і Docker Compose.

1. Клонувати репозиторій:

   ```bash
   git clone https://github.com/bedrovkyrylo/TRSK-LAB2
   cd TRSK-LAB2
   ```

2. Запустити:

   ```bash
   docker compose up --build
   ```

3. Перевірити (в іншому терміналі або в браузері):

   ```bash
   curl http://localhost:8080/healthz/live
   curl http://localhost:8080/users
   ```

4. Зупинити:

   ```bash
   docker compose down
   ```

## Ендпоінти

| Метод | Адреса | Опис |
|---|---|---|
| GET | `/users` | список користувачів |
| GET | `/user/<user_id>` | користувач за id |
| POST | `/user` | створити користувача |
| DELETE | `/user/<user_id>` | видалити користувача |
| GET | `/category` | список категорій |
| POST | `/category` | створити категорію |
| DELETE | `/category/<category_id>` | видалити категорію |
| POST | `/record` | створити запис |
| GET | `/record/<record_id>` | запис за id |
| DELETE | `/record/<record_id>` | видалити запис |
| GET | `/record?user_id=X&category_id=Y` | фільтрація записів |

`GET /record` без жодного query-параметра повертає `400 Bad Request`.

## Bruno

Колекція запитів лежить у папці `bruno_collection/`. Щоб користуватися нею:

1. Відкрити Bruno → **Open Collection** → вибрати папку `bruno_collection/`.
2. Вибрати середовище `local`. Адреса сервера задається змінною `baseUrl` (за замовчуванням `http://localhost:8080`).
3. Запустити застосунок (див. вище) і надсилати запити.
