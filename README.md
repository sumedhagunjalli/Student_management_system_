# Create README.md in your project
@'
# Student Management System

A complete Django-based Student Management System.

## Features
- Student CRUD operations
- Course management
- User authentication
- Admin dashboard
- Responsive design

## Setup
1. Clone repository
2. Install requirements
3. Run migrations
4. Create superuser
5. Run server

## Technologies
- Django 4.2+
- SQLite3
- HTML/CSS/JavaScript
'@ | Out-File -FilePath README.md -Encoding UTF8

# Add and push README
git add README.md
git commit -m "Add README documentation"
git push origin main
