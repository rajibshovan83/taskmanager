# ✅ Task Management System (Django)

A fully functional **Task Management System** built with Django, featuring:

- **User Authentication** (Signup, Login, Logout)
- **User-specific Tasks** (Each user sees only their tasks)
- **Task CRUD Operations** (Create, Read, Update, Delete)
- **Filtering & Search** (Status, Priority, Due Date, Sort, Search)
- **Bootstrap UI** for responsive design

---

## 📌 Features
1. **Authentication**
   - User registration using `UserCreationForm`
   - Login & Logout using Django’s built-in views
   - Only authenticated users can access tasks

2. **Task Management**
   - Task model with fields:
     - `title`, `description`, `status`, `priority`, `due_date`, `created_at`, `updated_at`, `owner`
   - CRUD operations with ownership checks

3. **Filtering & Search**
   - Filter by status, priority, due date
   - Sort by newest or oldest
   - Search by title or description

4. **Bootstrap Templates**
   - Signup, Login, Task List, Task Detail, Task Form, Delete Confirmation

---

## 🛠 Tech Stack
- **Backend:** Django 4.x
- **Frontend:** HTML, Bootstrap 5
- **Database:** SQLite (default)

---

## 🚀 Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/taskmanager.git
cd taskmanager
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate    # On Linux/Mac
venv\Scripts\activate       # On Windows
```

### 3. Install Dependencies
```bash
pip install django
```

### 4. Apply Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 6. Run Development Server
```bash
python manage.py runserver
```

Access the app at:  
`http://127.0.0.1:8000/tasks/`

---

## 📂 Project Structure
```
taskmanager/
│
├── taskmanager/        # Project settings
│   ├── settings.py
│   ├── urls.py
│
├── tasks/              # App for task management
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── templates/
│       ├── registration/
│       │   ├── signup.html
│       │   ├── login.html
│       ├── tasks/
│           ├── task_list.html
│           ├── task_detail.html
│           ├── task_form.html
│           ├── task_confirm_delete.html
│
└── manage.py
```

---

## 🔍 Filtering & Search Example
```
/tasks/?status=Pending&priority=High&due=week&sort=newest&search=meeting
```

---

## ✅ Screenshots
(Add screenshots of your pages here: Signup, Login, Task List, Task Detail)

---

## 📜 License
MIT License
