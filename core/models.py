from django.db import models

# Create your models here.
class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    thumbnail = models.ImageField(upload_to='course_thumbs/', null=True, blank=True)

    def __str__(self):
        return self.name

class Student(models.Model):
        full_name=models.CharField(max_length=50)
        email=models.EmailField(unique=True)
        age=models.PositiveIntegerField()
        course=models.ForeignKey(Course,on_delete=models.CASCADE)

        def __str__(self):
            return self.full_name
