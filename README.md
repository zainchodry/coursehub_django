# CourseHub Django

A comprehensive Django-based course management system with role-based access control for students, instructors, and administrators.

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Database](#database)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Project Overview

CourseHub is a full-featured learning management system built with Django. It enables institutions to manage courses, track student enrollments, and provide a seamless educational experience for multiple user roles.

## ✨ Features

### User Management

- User authentication and registration
- Role-based access control (Student, Instructor, Admin)
- User profile management
- Password reset functionality
- Account security features

### Course Management

- Create, update, and delete courses
- Course categorization and organization
- Course descriptions and metadata
- Instructor assignment to courses

### Enrollment System

- Student course enrollment
- Enrollment tracking and management
- Student progress monitoring
- Enrollment history

### Dashboard

- Student dashboard with enrolled courses
- Instructor dashboard with taught courses
- Admin dashboard with system overview
- Personalized user dashboards

### Security

- Password hashing and validation
- CSRF protection
- Session management
- Role-based view access

## 🛠️ Technology Stack

### Backend

- **Django** 3.x - Web framework
- **Python** 3.8+ - Programming language
- **SQLite** - Database (default, easily configurable to PostgreSQL/MySQL)

### Frontend

- **HTML5** - Markup
- **CSS3** - Styling
- **Bootstrap** (optional) - UI framework

### Tools & Libraries

- **Django Admin** - Built-in admin interface
- **Django ORM** - Object-relational mapping
- **Django Forms** - Form handling
- **Django Signals** - Event handling

## 📁 Project Structure

```
coursehub_django/
├── coursehub/              # Main project settings
│   ├── settings.py         # Django settings
│   ├── urls.py             # URL routing
│   ├── wsgi.py             # WSGI configuration
│   └── asgi.py             # ASGI configuration
│
├── accounts/               # User authentication app
│   ├── models.py           # User-related models
│   ├── views.py            # Authentication views
│   ├── forms.py            # User forms
│   ├── urls.py             # Authentication URLs
│   ├── signals.py          # User signals
│   └── decorators.py       # Access control decorators
│
├── courses/                # Course management app
│   ├── models.py           # Course model
│   ├── views.py            # Course views
│   ├── forms.py            # Course forms
│   ├── urls.py             # Course URLs
│   └── decorators.py       # Course-related decorators
│
├── enrollments/            # Enrollment management app
│   ├── models.py           # Enrollment model
│   ├── views.py            # Enrollment views
│   ├── forms.py            # Enrollment forms
│   └── urls.py             # Enrollment URLs
│
├── dashboard/              # Dashboard app
│   ├── models.py           # Dashboard models
│   ├── views.py            # Dashboard views
│   └── urls.py             # Dashboard URLs
│
├── templates/              # HTML templates
│   ├── base.html           # Base template
│   ├── accounts/           # Authentication templates
│   ├── courses/            # Course templates
│   ├── enrollments/        # Enrollment templates
│   └── dashboard/          # Dashboard templates
│
├── static/                 # Static files (CSS, JS, images)
│   └── css/
│       └── style.css       # Custom styles
│
├── staticfiles/            # Collected static files
├── manage.py               # Django management script
├── db.sqlite3              # Development database
├── create_dummy_data.py    # Script for sample data
├── requirements.txt        # Python dependencies
├── .gitignore              # Git ignore file
├── README.md               # This file
└── LICENSE                 # License file
```

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd coursehub_django
```

### Step 2: Create Virtual Environment

```bash
# On Linux/macOS
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### Step 6: Load Sample Data (Optional)

```bash
python manage.py runscript create_dummy_data
```

Or run the Python script directly:

```bash
python create_dummy_data.py
```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Django Settings
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DATABASE_URL=sqlite:///db.sqlite3

# Email Configuration (optional)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-password

# Security
CSRF_TRUSTED_ORIGINS=http://localhost:8000
```

### Settings Configuration

Edit `coursehub/settings.py` to configure:

- Database connection
- Installed apps
- Middleware
- Email settings
- Static files location
- Allowed hosts
- Security settings

## ▶️ Running the Application

### Development Server

```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000/`

### Access Admin Panel

```
URL: http://localhost:8000/admin/
Username: (superuser username created earlier)
Password: (superuser password created earlier)
```

### Collect Static Files (Production)

```bash
python manage.py collectstatic --noinput
```

## 📖 Usage

### User Roles

#### Student

- Register and create account
- Browse and enroll in courses
- View enrolled courses on dashboard
- Track course progress

#### Instructor

- Create and manage courses
- View enrolled students
- Monitor student progress
- Update course content

#### Administrator

- Access admin dashboard
- Manage all users
- Manage courses and enrollments
- View system statistics
- System configuration

### Common Tasks

#### Create a New Course (as Instructor)

1. Login with instructor account
2. Navigate to "Create Course"
3. Fill in course details
4. Submit form

#### Enroll in a Course (as Student)

1. Login with student account
2. Navigate to "Browse Courses"
3. Click "Enroll" on desired course
4. Confirm enrollment

#### Reset Password

1. Click "Forgot Password" on login page
2. Enter email address
3. Check email for reset link
4. Create new password

## 🔌 API Endpoints

### Accounts

- `GET /accounts/profile/` - View user profile
- `POST /accounts/login/` - User login
- `POST /accounts/register/` - User registration
- `POST /accounts/logout/` - User logout
- `POST /accounts/password-reset/` - Password reset request

### Courses

- `GET /courses/` - List all courses
- `GET /courses/<id>/` - View course details
- `POST /courses/create/` - Create new course (Instructor)
- `POST /courses/<id>/update/` - Update course (Instructor)
- `POST /courses/<id>/delete/` - Delete course (Instructor)

### Enrollments

- `GET /enrollments/` - View user enrollments
- `POST /enrollments/enroll/` - Enroll in course
- `POST /enrollments/<id>/cancel/` - Cancel enrollment

### Dashboard

- `GET /dashboard/` - User dashboard
- `GET /dashboard/admin/` - Admin dashboard (Admin)
- `GET /dashboard/instructor/` - Instructor dashboard (Instructor)
- `GET /dashboard/student/` - Student dashboard (Student)

## 🗄️ Database

### Models

#### User Model

- Extended Django User model
- Additional profile fields
- Role assignment

#### Course Model

- Course title, description
- Instructor assignment
- Enrollment tracking
- Timestamps

#### Enrollment Model

- Student-Course relationship
- Enrollment date
- Status tracking
- Progress monitoring

### Migrations

View migration status:

```bash
python manage.py showmigrations
```

Create new migrations:

```bash
python manage.py makemigrations
```

Apply migrations:

```bash
python manage.py migrate
```

## 🧪 Testing

Run all tests:

```bash
python manage.py test
```

Run specific app tests:

```bash
python manage.py test accounts
python manage.py test courses
python manage.py test enrollments
```

## 🔒 Security Considerations

- Always set `DEBUG=False` in production
- Use strong `SECRET_KEY` in production
- Configure `ALLOWED_HOSTS` properly
- Use HTTPS in production
- Implement rate limiting
- Regular security updates
- Keep dependencies updated

## 🤝 Contributing

1. Create a feature branch
2. Make your changes
3. Write/update tests
4. Submit a pull request

## 📝 License

This project is licensed under the MIT License. See LICENSE file for details.

## 📞 Support

For issues and questions:

1. Check existing documentation
2. Review project issues
3. Contact project maintainers

---

**Last Updated:** March 18, 2026
**Version:** 1.0.0
