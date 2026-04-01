# Employee Management System (Flask + SQLAlchemy)

Веб-приложение для управления сотрудниками компании с поддержкой иерархии (начальник–подчинённый), поиска и сортировки данных.

---

## Функциональность

* Отображение списка сотрудников (ФИО, должность, дата найма, зарплата, начальник)
* Поиск по ФИО (частичное совпадение, без учета регистра)
* Сортировка по полям через GET-параметры
* Изменение начальника сотрудника
* Поддержка древовидной структуры (self-relation)
* Защита от циклических зависимостей
* Обработка ошибок базы данных и пользовательских ошибок

---

## Стек технологий

* Python 3.7+
* Flask
* Flask-SQLAlchemy
* PostgreSQL / MySQL
* Jinja2

---

## Структура проекта

```id="d09zti"
employee_catalog/
│
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   ├── utils.py
│   └── templates/
│       └── employees.html
│
├── config.py
├── run.py
├── requirements.txt
```

---

## Модель данных

Employee:

* id — первичный ключ
* full_name — ФИО сотрудника
* position — должность
* hire_date — дата приема
* salary — заработная плата
* manager_id — внешний ключ на самого себя

Связи:

* один начальник → много подчинённых
* доступ к подчинённым через `subordinates`
* доступ к начальнику через `manager`

---

## Конфигурация

По умолчанию:

```id="4k7oy1"
postgresql://user:password@localhost/employees_db
```

Можно переопределить через переменную окружения:

```id="rgwqvl"
DATABASE_URL
```

---

## Запуск

1. Клонирование:

```id="dpu34d"
git clone <repo_url>
cd employee_catalog
```

1. Виртуальное окружение:

```id="3oljsy"
python -m venv venv
source venv/bin/activate       # Linux / Mac
venv\Scripts\activate          # Windows
```

1. Установка зависимостей:

```id="ow7f85"
pip install -r requirements.txt
```

1. Инициализация базы данных:

```id="z1pdhi"
flask shell
```

```id="7gxpxj"
from app import db
db.create_all()
```

1. Запуск:

```id="bpgiqt"
python run.py
```

Адрес:

```id="6o1p7r"
http://127.0.0.1:5000/
```

---

## Использование

Поиск:

```id="vy3u6p"
/?search=Иван
```

Сортировка:

```id="khqnf6"
/?sort=salary
```

Поддерживаемые поля:

* id
* full_name
* position
* hire_date
* salary

Изменение начальника:

* POST `/update_manager/<id>`
* параметр `manager_id`

---

## Обработка ошибок

* несуществующие записи (404)
* некорректный manager_id
* циклические связи
* ошибки базы данных

---

## Проверка

* отображение сотрудников
* поиск
* сортировка
* изменение начальника
* защита от циклов
* обработка ошибок
