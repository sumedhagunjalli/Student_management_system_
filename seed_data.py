import os
import django
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'crud.settings')
# add project root to path if needed
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))

django.setup()

from core.models import Course, Student

courses = [
    {'name': 'Mathematics', 'description': 'Pure and applied math'},
    {'name': 'Computer Science', 'description': 'Programming and systems'},
    {'name': 'Physics', 'description': 'Mechanics and waves'},
]

students = [
    {'full_name': 'Alice Johnson', 'email': 'alice@example.com', 'age': 20, 'course': 'Computer Science'},
    {'full_name': 'Bob Smith', 'email': 'bob@example.com', 'age': 22, 'course': 'Mathematics'},
    {'full_name': 'Charlie Lee', 'email': 'charlie@example.com', 'age': 21, 'course': 'Physics'},
]

created_courses = {}
for c in courses:
    obj, created = Course.objects.get_or_create(name=c['name'], defaults={'description': c['description']})
    created_courses[c['name']] = obj
    print('Course', obj.name, 'created' if created else 'exists')

for s in students:
    course_obj = created_courses.get(s['course'])
    if not course_obj:
        course_obj = Course.objects.create(name=s['course'], description='')
    student_obj, created = Student.objects.get_or_create(email=s['email'], defaults={
        'full_name': s['full_name'],
        'age': s['age'],
        'course': course_obj,
    })
    print('Student', student_obj.email, 'created' if created else 'exists')

print('Seeding complete')
