
# 📚Library_Management_System


## 🎯 Overview
MyApp is a Django-based library management system designed to streamline book and member management. It provides a user-friendly interface for administrators to handle authentication, manage book records, and track student or member details efficiently.

##  🌐 Core features

- Secure admin authentication
- Comprehensive CRUD operations for books
- Efficient student/member record management
- Powerful search and filter capabilities
- Details information of user
- Add, update, delete 

##  ⚙️ Installation
```bash
pip install django
pip install pillow
python -m venv venv
cd myapp
python manage.py migrate
python makemigrations
python management.py runserver

```
## 🛠​​ Technical Requirements
- Backend  using Python and Django Framework
<!-- - Using SQLite for store data -->
- Frontend using HTML, CSS, and JavaScript
- Responsive design implemented using Bootstrap
- CRUD operations for managing books and members
- User-friendly  and clean interface
- Dashboard show information


## 📂 Folder Structure of project
```bash
library_mangement/
├── library_mangement/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── library_app/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
│   |└── migrations/
│   |    └── __init__.py
├   templates/
│   ├── add_book.html
│   ├── add_memeber.html
│   ├── base.html
│   ├── book_list.html
│   ├── bokk_view.html
│   ├── navbar.html
│   ├── dashboard.html
│   ├── delete_book.html
│   ├── delete_member.html
│   ├── edit_book.html
│   ├── login.html
│   ├── navbar.html
│   ├── register.html
│   ├── edit_member.html
│   ├── member_list.html
│   └── member_view.html
├   | static/
│   └── css/
├── __pycache__/
├── manage.py
├── db.sqlite3
└── README.md
```
## 💻 Link of Using 
- Django:  https://docs.djangoproject.com/
- Bootstrap:  https://getbootstrap.com/docs/
## 🖼 Image Show System 

## 🔐 Login Form
![alt text](login.png)

## 🔐 Register form
![alt text](rigester.png)

## 📚 Book List
![alt text](book_list.png)

## 👤 Member List
![alt text](member_list.png)

## ⚙️ Dashboard
![alt text](dashboard.png)
