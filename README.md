# Resume Builder

A dynamic Resume Builder web application built using **Django** that allows users to create and manage professional resumes through an intuitive interface.

This project was developed primarily to gain hands-on experience with the Django framework and understand how different components of a full-stack backend application work together, including Models, Views, Templates, Forms, URL Routing, ORM, Migrations, and the Django Admin Panel.

---

## Features

- Create and manage multiple resumes
- Add multiple Education entries
- Add multiple Work Experience entries
- Add multiple Projects
- Add Certifications
- Add Achievements
- Organize Skills into categories
- Dynamic form handling using Django ModelForms
- Resume preview page
- Django Admin integration for database management

---

## Tech Stack

### Backend
- Python 3
- Django 6

### Database
- SQLite3

### Frontend
- HTML
- CSS
- JavaScript

---

## Django Concepts Practiced

This project was built to gain practical experience with core Django concepts:

- Django Project & Apps
- MVT (Model–View–Template) Architecture
- URL Routing
- Views
- Models
- Django ORM
- ModelForms
- Templates
- Context Rendering
- Database Migrations
- Foreign Keys & Relationships
- Django Admin
- Static Files
- Request / Response Lifecycle

---

## Project Structure

```text
ResumeBuilder/
│
├── config/                 # Django project configuration
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── resume/                 # Resume application
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   ├── templates/
│   └── migrations/
│
├── manage.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone git@github.com:sarvieka2407/Resume-Builder.git
```

Navigate to the project

```bash
cd Resume-Builder
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

### macOS / Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run database migrations

```bash
python manage.py migrate
```

Start the development server

```bash
python manage.py runserver
```

Open your browser and visit

```
http://127.0.0.1:8000/
```

---

## Screenshots

You can add screenshots of:

- Home Dashboard
- Resume Builder
- Resume Preview
- Django Admin Panel

---

## Future Improvements

Some planned enhancements include:

- Multiple professional resume templates
- Industry-specific resume formats (Tech, Marketing, Law, Business, etc.)
- Live resume preview while editing
- User authentication
- PDF export
- AI-powered resume suggestions
- Resume scoring and ATS analysis
- Profile picture upload
- Drag-and-drop section reordering

---

## Learning Outcomes

Through this project, I gained practical experience with:

- Building a complete Django application from scratch
- Designing relational database models
- Understanding request-response flow in Django
- Creating reusable ModelForms
- Working with Django's ORM instead of raw SQL
- Managing data using the Django Admin interface
- Implementing CRUD functionality
- Structuring applications using Django's MVT architecture

---

## Author

**Sarvika Sharma**

GitHub: https://github.com/sarvieka2407
