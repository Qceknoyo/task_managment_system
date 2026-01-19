# Task Management System (Flask)

A web-based task management system developed as a coursework project.
The application allows users to manage projects, tasks, roles, and track all actions through an audit logging system implemented at the database level.

---

## Features

* User registration and authentication
* Project management with role-based access control
  (creator, master, submaster, worker)
* Task lifecycle management with status confirmation
* Comments on tasks
* Full audit log of all user actions (implemented via SQL triggers)
* Task and audit log filtering

---

## Technologies Used

* **Python 3**
* **Flask**
* **MySQL**
* **Jinja2**
* **HTML / CSS**

---

## Project Structure

```
task_managment_system/
│
├── static/
│   ├── scripts/
│   ├── uploads/        # ignored by git
│   ├── login.css
│   └── mainstyle.css
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── view_project.html
│   └── ...
│
├── views.py
├── runserver.py
├── requirements.txt
├── config.example.py
├── .gitignore
└── README.md
```

---

## Installation & Setup

1. Create a MySQL database.
2. Copy the example configuration file:

   ```bash
   cp config.example.py config.py
   ```
3. Update database credentials in `config.py`.
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```
5. Run the application:

   ```bash
   python runserver.py
   ```

---

## Security Notes

* Sensitive data such as database credentials are excluded from version control.
* Configuration files containing secrets are ignored via `.gitignore`.
* A `config.example.py` file is provided for setup reference.

---

## Purpose

This project was created as a **coursework assignment** to demonstrate:

* Backend web development with Flask
* Role-based access control
* Database interaction with MySQL
* Use of SQL triggers for auditing user actions
* Clean project structure and basic security practices

---

## Author

**Artem Sokolov**
Coursework Project, 2025
