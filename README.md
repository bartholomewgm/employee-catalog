# Employee Management System (Flask + SQLAlchemy)

Веб-приложение для управления сотрудниками с возможностью поиска, сортировки и изменения иерархии (начальник–подчинённый).

---

## Функциональность

* Отображение списка сотрудников
* Поиск по ФИО (частичное совпадение)
* Сортировка по полям через GET-параметры
* Изменение начальника сотрудника
* Проверка циклических связей
* Обработка ошибок

---

## Стек технологий

* Python 3.7+
* Flask
* Flask-SQLAlchemy
* PostgreSQL / MySQL

---

## Структура проекта

```id="final_readme_1"
employee_catalog/
│
├── employees.html
├── models.py
├── routes.py
├── utils.py
├── config.py
├── run.py
├── requirements.txt
```

---

## Модель данных

Employee:

* id — первичный ключ
* full_name — ФИО
* position — должность
* hire_date — дата приема
* salary — зарплата
* manager_id — внешний ключ на самого себя

Связи:

* один начальник → много подчинённых
* доступ к начальнику через `manager`
* доступ к подчинённым через `subordinates`

---

## Конфигурация

По умолчанию:

```id="final_readme_2"
postgresql://user:password@localhost/employees_db
```

Переменная окружения:

```id="final_readme_3"
DATABASE_URL
```

---

## Запуск

```id="final_readme_4"
git clone <repo_url>
cd employee_catalog

python -m venv venv
source venv/bin/activate       # Linux / Mac
venv\Scripts\activate          # Windows

pip install -r requirements.txt

flask shell
```

```id="final_readme_5"
from models import db
from run import app
db.init_app(app)
db.create_all()
```

```id="final_readme_6"
python run.py
```

Приложение доступно по адресу:

```id="final_readme_7"
http://127.0.0.1:5000/
```

---

## Использование

Поиск:

```id="final_readme_8"
/?search=Иван
```

Сортировка:

```id="final_readme_9"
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

* несуществующие записи
* некорректный manager_id
* циклические связи
* ошибки базы данных

---

## Проверка

* список сотрудников отображается
* поиск работает
* сортировка работает
* изменение начальника работает
* защита от циклов работает
