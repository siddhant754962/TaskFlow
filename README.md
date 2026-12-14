 
# 🚀 TaskFlow – Smart Task Management Application

**Organize Your Work. Manage Your Time. Stay Productive.**

TaskFlow is a modern, responsive task management web application built with Django. It helps users organize daily tasks, track productivity, manage priorities, and stay on top of deadlines through a clean and intuitive dashboard.

The application supports user authentication, personal task management, task filtering, search, pagination, and a responsive interface designed for mobile, tablet, and desktop devices.

🔗 **Live Demo:** https://taskflow-fdzy.onrender.com/

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Screenshots](#-screenshots)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [Environment Configuration](#-environment-configuration)
- [Database Configuration](#-database-configuration)
- [Running the Application](#-running-the-application)
- [Deployment](#-deployment)
- [Security](#-security)
- [Future Improvements](#-future-improvements)
- [Author](#-author)

---

## 📖 Overview

TaskFlow is designed to make everyday task management simple and efficient.

Users can create their own accounts, add personal tasks, assign priorities, set due dates, update task information, and monitor their progress from a centralized dashboard.

Each user's tasks are managed independently, ensuring that users can only access their own task data.

The project demonstrates practical implementation of Django fundamentals, including authentication, database relationships, CRUD operations, template inheritance, form handling, and deployment.

---

## ✨ Features

### 🔐 User Authentication
- User registration.
- Secure login and logout.
- Protected pages using authentication.
- User-specific dashboard.
- Profile management.
- Password change functionality.

### 📝 Task Management
- Create new tasks.
- View all personal tasks.
- Edit existing tasks.
- Delete tasks.
- Mark tasks as completed or pending.
- Add task descriptions.
- Assign task priorities.
- Set task due dates.

### 📊 Productivity Dashboard
- Overview of personal tasks.
- Total task statistics.
- Completed and pending task tracking.
- Task progress overview.
- Organized dashboard interface.

### 🔎 Search, Filter and Sorting
- Search tasks.
- Filter tasks by status.
- Organize tasks based on available filters.
- Sort task records.

### 📄 Pagination
- Paginated task listings.
- Improved navigation through large task collections.

### 📱 Responsive UI
- Mobile-friendly interface.
- Tablet and desktop layouts.
- Responsive navigation.
- Adaptive spacing and layouts.
- Dark-themed interface.

### 🔒 User Data Isolation
- Each task is associated with its owner.
- Users cannot access other users' tasks through normal application views.
- Login protection for task operations.

---

## 🖥️ Screenshots

Add your application screenshots in a `screenshots` folder.

Suggested screenshots:

| Page | Screenshot |
|---|---|
| Dashboard | `screenshots/dashboard.png` |
| All Tasks | `screenshots/all-tasks.png` |
| Add Task | `screenshots/add-task.png` |
| Login | `screenshots/login.png` |
| Register | `screenshots/register.png` |
| Profile | `screenshots/profile.png` |
| Mobile View | `screenshots/mobile-view.png` |

Example:

```markdown
![TaskFlow Dashboard](screenshots/dashboard.png)
```

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Page structure |
| Tailwind CSS | UI styling |
| JavaScript | Client-side interactions |
| SQLite | Local development database |
| PostgreSQL | Production database |
| Gunicorn | Production WSGI server |
| WhiteNoise | Static file serving |
| Render | Application hosting |
| Git & GitHub | Version control |

---

## 📂 Project Structure

```text
TaskFlow/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── tasks/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── accounts/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── templates/
│   ├── accounts/
│   ├── base.html
│   ├── dashboard.html
│   ├── add_task.html
│   ├── all_tasks.html
│   ├── edit_task.html
│   └── delete_task.html
│
├── static/
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

Follow these steps to run TaskFlow locally.

### 1. Clone the Repository

```bash
git clone https://github.com/siddhant754962/TaskFlow.git
```

### 2. Navigate to the Project Directory

```bash
cd TaskFlow
```

### 3. Create a Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv venv
```

### 4. Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file only if your local configuration loads environment variables from it. Otherwise, configure the variables in your terminal or Django settings.

See the Environment Configuration section below.

### 7. Apply Database Migrations

```powershell
python manage.py migrate
```

### 8. Create an Admin Account

```powershell
python manage.py createsuperuser
```

### 9. Start the Development Server

```powershell
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

---

## 🔧 Environment Configuration

The production application uses environment variables for sensitive settings.

Configure the following variables in your hosting environment:

| Variable | Description |
|---|---|
| `DJANGO_SECRET_KEY` | Django secret key |
| `DEBUG` | Debug mode (`False` in production) |
| `ALLOWED_HOSTS` | Allowed application hostnames |
| `CSRF_TRUSTED_ORIGINS` | Trusted HTTPS origins |
| `DATABASE_URL` | Database connection URL |

Example configuration:

```text
DEBUG=False
ALLOWED_HOSTS=your-domain.com
CSRF_TRUSTED_ORIGINS=https://your-domain.com
DJANGO_SECRET_KEY=your-secret-key
DATABASE_URL=your-database-url
```

**Important:** Never commit real passwords, secret keys, or database credentials to GitHub.

---

## 🗄️ Database Configuration

TaskFlow supports different databases for different environments.

**Local Development**
- SQLite can be used for local development.
- Database migrations are managed through Django.

**Production**
- PostgreSQL is configured for production hosting.
- `DATABASE_URL` provides the database connection.
- Django migrations manage database schema changes.

---

## ▶️ Running the Application

After completing installation:

```powershell
python manage.py runserver
```

Useful Django commands:

```powershell
# Apply migrations
python manage.py migrate

# Create migrations
python manage.py makemigrations

# Create admin user
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic --noinput

# Run Django checks
python manage.py check
```

---

## ☁️ Deployment

TaskFlow is deployed using Render.

**Live Application:** https://taskflow-fdzy.onrender.com/

### Deployment Configuration

**Build Command**

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
```

**Start Command**

```bash
gunicorn config.wsgi:application
```

### Deployment Workflow

1. Push the latest changes to GitHub.
2. Render detects the new commit.
3. Render builds the application.
4. Static files are collected.
5. Database migrations are applied.
6. Gunicorn starts the Django application.

---

## 🔐 Security

Security considerations implemented in the application include:

- Django authentication.
- Password hashing through Django's authentication system.
- Login-protected views.
- User-specific task queries.
- CSRF
