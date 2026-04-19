# 📝 Todo List App — Django

A simple, clean Todo List web application built with Django. Supports full CRUD operations — create, view, update, and delete tasks — with a custom stylesheet for styling.

---

## 📁 Project Structure

```
Todo-List-App-Django/
└── TodoListApp/
    └── todolist/
        ├── manage.py
        ├── mysite/              # Project configuration
        │   ├── settings.py
        │   ├── urls.py
        │   ├── asgi.py
        │   └── wsgi.py
        └── todos/               # Main application
            ├── models.py        # Todo data model
            ├── views.py         # Business logic
            ├── urls.py          # App-level URL routing
            ├── admin.py         # Django admin registration
            ├── migrations/      # Database migrations
            ├── templates/todos/ # HTML templates
            │   ├── index.html   # List all todos
            │   ├── add.html     # Add a new todo
            │   ├── update.html  # Edit an existing todo
            │   └── delete.html  # Confirm deletion
            └── static/todos/
                └── style.css    # Custom styles
```

---

## ✨ Features

- View all todos on the home page
- Add new todo items
- Update/edit existing todos
- Delete todos with a confirmation step
- Custom CSS styling
- Django Admin panel support

---

## 🛠️ Tech Stack

| Layer     | Technology        |
|-----------|-------------------|
| Backend   | Python 3.13, Django |
| Frontend  | HTML, CSS         |
| Database  | SQLite (default)  |

---

## ⚙️ Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/Todo-List-App-Django.git
   cd Todo-List-App-Django/TodoListApp/todolist
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate       # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install django
   ```

4. **Apply migrations**
   ```bash
   python manage.py migrate
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

6. **Open in your browser**
   ```
   http://127.0.0.1:8000/
   ```

---

## 🔗 URL Routes

| URL              | View          | Description          |
|------------------|---------------|----------------------|
| `/`              | `index`       | List all todos       |
| `/add/`          | `add`         | Add a new todo       |
| `/update/<id>/`  | `update`      | Edit a todo          |
| `/delete/<id>/`  | `delete`      | Delete a todo        |

---

## 🗄️ Admin Panel

Create a superuser to access the Django admin interface:

```bash
python manage.py createsuperuser
```

Then visit `http://127.0.0.1:8000/admin/` and log in.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
