# 🚀 Multi-Workspace Project Management System

A **production-ready**, **SaaS-based** project management platform that allows organizations to manage multiple workspaces, projects, tasks, and team collaboration seamlessly.

## ✨ Key Features

### 🏢 Workspace Management
- Create and manage multiple workspaces
- Invite team members with different roles (Owner, Admin, Manager, Member, Viewer)
- Workspace-specific settings and branding
- Subscription plans (Free, Pro, Enterprise)

### 📊 Project Management
- Create unlimited projects within workspaces
- Project status tracking (Planning, Active, On Hold, Completed)
- Priority levels (Low, Medium, High, Urgent)
- Project timeline and deadlines

### ✅ Task Management
- Assign tasks to team members
- Task status workflow (To Do, In Progress, Review, Completed, Blocked)
- Priority-based task organization
- Due date tracking
- Task comments and attachments

### 👥 Team Collaboration
- Role-based access control (RBAC)
- Team member permissions management
- Real-time activity tracking
- Member directory with roles

### 🎨 Modern UI/UX
- Responsive design (Mobile, Tablet, Desktop)
- Dashboard with analytics
- Interactive task boards
- Clean and professional interface

## 🛠 Technology Stack

| Category | Technology |
|----------|------------|
| Backend | Django 5.2 (Python) |
| Database | SQLite (Dev) / PostgreSQL (Production) |
| Frontend | HTML5, CSS3, Bootstrap 5 |
| Icons | Font Awesome 6 |
| Authentication | Django Auth System |
| Templates | Django Template Engine |

## 📦 Installation

### Prerequisites
- Python 3.11+
- pip package manager
- Virtual environment (recommended)

### Setup Instructions

```bash
# Clone the repository
git clone https://github.com/yourusername/workspace-manager.git
cd workspace-manager

# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install django
pip install django-crispy-forms
pip install crispy-bootstrap5
pip install Pillow

# Run migrations
python manage.py makemigrations accounts workspaces projects tasks
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver 1000
