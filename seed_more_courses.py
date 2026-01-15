import os
import django
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'crud.settings')
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))

django.setup()
from core.models import Course

more = [
    {'name':'Chemistry','description':'Organic and inorganic chemistry'},
    {'name':'Biology','description':'Cell biology and genetics'},
    {'name':'History','description':'World and modern history'},
    {'name':'Art','description':'Visual arts and design'},
    {'name':'Economics','description':'Micro and macro economics'},
]

for c in more:
    obj, created = Course.objects.get_or_create(name=c['name'], defaults={'description':c['description']})
    print('Course', obj.name, 'created' if created else 'exists')
print('Done')
